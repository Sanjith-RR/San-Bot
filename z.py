import pyaudio
import wave
import tempfile
import os
import numpy as np
from faster_whisper import WhisperModel
import asyncio
import edge_tts
import pygame

# --- SETTINGS ---
THRESHOLD = 600        # Increase this if it hears "ghosts", decrease if it's deaf
SILENCE_SECONDS = 1.3  # Seconds of silence before it stops recording
RATE = 16000
CHUNK = 1024
INPUT_DEVICE_INDEX = None # Change this if it picks the wrong mic!

print("--- NEKO PROTOTYPE Z (STABILITY & CALIBRATION) ---")

pa = pyaudio.PyAudio()
print("\n[Detected Microphones]:")
for i in range(pa.get_device_count()):
    info = pa.get_device_info_by_index(i)
    if info['maxInputChannels'] > 0:
        print(f"  Device {i}: {info['name']}")

print(f"\n[System] Loading Whisper Model...")
model = WhisperModel("base", device="cpu", compute_type="int8")
pygame.mixer.init()

def speak(text):
    print(f"\nNeko: {text}")
    async def _say():
        communicate = edge_tts.Communicate(text, "en-GB-MaisieNeural")
        fd, path = tempfile.mkstemp(suffix=".mp3")
        os.close(fd)
        await communicate.save(path)
        pygame.mixer.music.load(path)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
        pygame.mixer.music.unload()
        try: os.remove(path)
        except: pass
    asyncio.run(_say())

def listen():
    stream = pa.open(
        format=pyaudio.paInt16, 
        channels=1, 
        rate=RATE, 
        input=True, 
        input_device_index=INPUT_DEVICE_INDEX,
        frames_per_buffer=CHUNK
    )
    
    print(f"\n[READY] Watching Mic. Speak to trigger recording.")
    frames = []
    started = False
    silent_chunks = 0
    
    while True:
        try:
            data = stream.read(CHUNK, exception_on_overflow=False)
            audio_data = np.frombuffer(data, dtype=np.int16).astype(np.float32)
            rms = np.sqrt(np.mean(audio_data**2))
            
            # Live Volume Meter
            meter = "#" * int(rms / 100)
            status = "RECORDING" if started else "WAITING  "
            print(f"[{status}] Vol: {int(rms):<5} | {meter[:30]}", end="\r")

            if not started:
                if rms > THRESHOLD:
                    print(f"\n>>> Voice detected! (Vol: {int(rms)})")
                    started = True
                    frames.append(data)
            else:
                frames.append(data)
                if rms < THRESHOLD:
                    silent_chunks += 1
                else:
                    silent_chunks = 0
                
                if silent_chunks > (RATE / CHUNK * SILENCE_SECONDS):
                    print("\n>>> Silence detected. Processing...")
                    break
        except KeyboardInterrupt:
            return None
            
    stream.stop_stream()
    stream.close()
    
    if not frames: return ""

    fd, path = tempfile.mkstemp(suffix=".wav")
    os.close(fd)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(pa.get_sample_size(pyaudio.paInt16))
        wf.setframerate(RATE)
        wf.writeframes(b"".join(frames))
        
    segments, _ = model.transcribe(path, beam_size=5)
    text = " ".join(s.text for s in segments).strip()
    try: os.remove(path)
    except: pass
    return text

if __name__ == "__main__":
    speak("Prototype Z online. Talk to me, Boss.")
    while True:
        try:
            text = listen()
            if text is None: break
            if text:
                print(f"I heard: {text}")
                speak(f"You said: {text}")
            else:
                print("\n(No speech captured)")
        except KeyboardInterrupt:
            break
    pa.terminate()
    print("\nShutting down.")
