import asyncio
import edge_tts
import tempfile
import os
import pygame
import re
import threading
import time
from config import TTS_VOICE

# Global flag to allow interruption
_playback_active = False
_mixer_initialized = False

def _init_mixer():
    """Ensure pygame mixer is only initialized once."""
    global _mixer_initialized
    if not _mixer_initialized:
        pygame.mixer.init()
        _mixer_initialized = True

def stop_speech():
    """Stop any currently playing audio immediately."""
    global _playback_active
    if not _mixer_initialized: return
    _playback_active = False
    try:
        if pygame.mixer.music.get_busy():
            pygame.mixer.music.stop()
            pygame.mixer.music.unload()
    except:
        pass

def _play_worker(path):
    """Worker thread to play audio and allow interruption."""
    global _playback_active
    _init_mixer()
    try:
        pygame.mixer.music.load(path)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy() and _playback_active:
            pygame.time.Clock().tick(10)
        
        if not _playback_active:
            pygame.mixer.music.stop()
            
        pygame.mixer.music.unload()
    except Exception as e:
        print(f"[Speaker] Playback error: {e}")
    finally:
        _playback_active = False
        try:
            if os.path.exists(path):
                os.remove(path)
        except:
            pass

async def _say_async(text: str):
    """Internal async function for TTS generation."""
    global _playback_active
    clean_text = re.sub(r'https?://\S+', 'the link', text)
    communicate = edge_tts.Communicate(clean_text, TTS_VOICE)
    
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    
    try:
        await communicate.save(path)
        _playback_active = True
        threading.Thread(target=_play_worker, args=(path,), daemon=True).start()
    except Exception as e:
        print(f"[Speaker] Error: {e}")

def speak(text: str, wait=True):
    global _playback_active
    print(f"Neko: {text}")
    
    try:
        asyncio.run(_say_async(text))
    except Exception:
        loop = asyncio.new_event_loop()
        loop.run_until_complete(_say_async(text))
        loop.close()
    
    if wait:
        while _playback_active:
            time.sleep(0.1)

def is_speaking():
    return _playback_active
