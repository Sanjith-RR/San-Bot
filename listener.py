import pyaudio
import wave
import tempfile
import os
import numpy as np
from faster_whisper import WhisperModel
from config import WHISPER_MODEL, WHISPER_DEVICE, SAMPLE_RATE, RECORD_SECONDS, WAKE_WORD

# Load Whisper once at startup
print(f"[STT] Loading Whisper model '{WHISPER_MODEL}'...")
_whisper = WhisperModel(WHISPER_MODEL, device=WHISPER_DEVICE, compute_type="int8")
print("[STT] Whisper ready.")

CHUNK     = 1024
FORMAT    = pyaudio.paInt16
CHANNELS  = 1


def _record_audio(seconds: float) -> str:
    """Record `seconds` of audio, return path to a temp .wav file."""
    pa = pyaudio.PyAudio()
    stream = pa.open(
        format=FORMAT,
        channels=CHANNELS,
        rate=SAMPLE_RATE,
        input=True,
        frames_per_buffer=CHUNK,
    )
    frames = []
    for _ in range(int(SAMPLE_RATE / CHUNK * seconds)):
        frames.append(stream.read(CHUNK, exception_on_overflow=False))
    stream.stop_stream()
    stream.close()
    pa.terminate()

    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
    with wave.open(tmp.name, "wb") as wf:
        wf.setnchannels(CHANNELS)
        wf.setsampwidth(pa.get_sample_size(FORMAT))
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(b"".join(frames))
    return tmp.name


def _transcribe(wav_path: str) -> str:
    """Run Whisper on a wav file, return transcript string."""
    segments, _ = _whisper.transcribe(wav_path, beam_size=5, language="en")
    text = " ".join(s.text for s in segments).strip()
    os.unlink(wav_path)
    return text


def _audio_energy(wav_path: str) -> float:
    """Return RMS energy of audio — used to filter silence."""
    import wave as wv
    with wv.open(wav_path, "rb") as wf:
        raw = wf.readframes(wf.getnframes())
    samples = np.frombuffer(raw, dtype=np.int16).astype(np.float32)
    return float(np.sqrt(np.mean(samples**2)))


def listen_for_wake_word() -> bool:
    """
    Continuously listen in short 2-second chunks.
    Returns True when wake word is detected.
    Simple energy + keyword approach — no external SDK needed.
    """
    print(f"[Listener] Waiting for wake word: '{WAKE_WORD}'...")
    pa = pyaudio.PyAudio()
    stream = pa.open(
        format=FORMAT,
        channels=CHANNELS,
        rate=SAMPLE_RATE,
        input=True,
        frames_per_buffer=CHUNK,
    )

    while True:
        # Collect 2 seconds of audio
        frames = [stream.read(CHUNK, exception_on_overflow=False)
                  for _ in range(int(SAMPLE_RATE / CHUNK * 2))]

        # Quick energy check — skip silence
        samples = np.frombuffer(b"".join(frames), dtype=np.int16).astype(np.float32)
        rms = float(np.sqrt(np.mean(samples**2)))
        if rms < 200:
            continue

        # Write to temp file and transcribe
        tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
        with wave.open(tmp.name, "wb") as wf:
            wf.setnchannels(CHANNELS)
            wf.setsampwidth(pa.get_sample_size(FORMAT))
            wf.setframerate(SAMPLE_RATE)
            wf.writeframes(b"".join(frames))

        text = _transcribe(tmp.name).lower()
        print(f"[Listener] Heard: '{text}'")

        if WAKE_WORD.lower() in text:
            stream.stop_stream()
            stream.close()
            pa.terminate()
            return True


def capture_command() -> str:
    """After wake word — record and transcribe the user's actual command."""
    print(f"[Listener] 🎙 Listening for command ({RECORD_SECONDS}s)...")
    wav = _record_audio(RECORD_SECONDS)
    command = _transcribe(wav)
    print(f"[Listener] Command: '{command}'")
    return command
