import pyaudio
import wave
import tempfile
import os
import numpy as np
from faster_whisper import WhisperModel
from config import WHISPER_MODEL, WHISPER_DEVICE, WHISPER_COMPUTE_TYPE, SAMPLE_RATE, RECORD_SECONDS, WAKE_WORD, THRESHOLD, SILENCE_SECONDS

# Global model holder for singleton pattern
_whisper_instance = None

def get_whisper():
    """Lazy-load Whisper only when needed."""
    global _whisper_instance
    if _whisper_instance is None:
        print("[System] Initializing Whisper on GPU...")
        _whisper_instance = WhisperModel(WHISPER_MODEL, device=WHISPER_DEVICE, compute_type=WHISPER_COMPUTE_TYPE)
    return _whisper_instance

CHUNK     = 1024
FORMAT    = pyaudio.paInt16
CHANNELS  = 1

def _transcribe(wav_path: str) -> str:
    """Run Whisper on a wav file, return transcript string."""
    model = get_whisper()
    try:
        segments, _ = model.transcribe(wav_path, beam_size=5, language="en")
        text = " ".join(s.text for s in segments).strip()
        return text
    except Exception:
        return ""
    finally:
        if os.path.exists(wav_path):
            os.unlink(wav_path)

def capture_command() -> str:
    """Records user command with a live volume meter."""
    pa = pyaudio.PyAudio()
    stream = pa.open(
        format=FORMAT, 
        channels=CHANNELS, 
        rate=SAMPLE_RATE, 
        input=True, 
        frames_per_buffer=CHUNK
    )
    
    frames = []
    started = False
    silent_chunks = 0
    max_chunks = int(SAMPLE_RATE / CHUNK * RECORD_SECONDS)
    
    while len(frames) < max_chunks:
        try:
            data = stream.read(CHUNK, exception_on_overflow=False)
            audio_data = np.frombuffer(data, dtype=np.int16).astype(np.float32)
            rms = np.sqrt(np.mean(audio_data**2))
            
            meter = "#" * int(rms / 100)
            status = "RECORDING" if started else "LISTENING"
            print(f"[{status}] Vol: {int(rms):<5} | {meter[:30]}", end="\r")

            if not started:
                if rms > THRESHOLD:
                    started = True
                    frames.append(data)
            else:
                frames.append(data)
                if rms < THRESHOLD:
                    silent_chunks += 1
                else:
                    silent_chunks = 0
                
                if silent_chunks > (SAMPLE_RATE / CHUNK * SILENCE_SECONDS):
                    break
        except KeyboardInterrupt:
            break
            
    print("\n") 
    stream.stop_stream()
    stream.close()
    pa.terminate()
    
    if not frames: return ""

    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
    tmp.close()
    with wave.open(tmp.name, "wb") as wf:
        wf.setnchannels(CHANNELS)
        wf.setsampwidth(pa.get_sample_size(FORMAT))
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(b"".join(frames))
        
    command = _transcribe(tmp.name)
    
    # Filter common Whisper hallucinations in silence
    ghost_words = ["you", "thank you", "up", "the", "a", "i", "bye", "you."]
    if command.strip().lower() in ghost_words and len(frames) < (SAMPLE_RATE / CHUNK * 1.5):
        return ""

    if command.strip():
        print(f"User: {command}")
    return command

def listen_for_wake_word() -> bool:
    cmd = capture_command()
    return WAKE_WORD.lower() in cmd.lower()
