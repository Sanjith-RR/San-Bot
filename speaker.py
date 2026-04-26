import asyncio
import edge_tts
import tempfile
import os
import pygame
import re
from config import TTS_VOICE

# Initialize pygame mixer once
pygame.mixer.init()

async def _speak_async(text: str):
    """Generate and play TTS audio using edge-tts and pygame."""
    
    # Filter out long URLs so they aren't read aloud
    # This matches http/https links and replaces them with "the link" or just removes them
    clean_text = re.sub(r'https?://\S+', 'the link', text)
    
    communicate = edge_tts.Communicate(clean_text, TTS_VOICE)
    
    # Use a fixed temp file name or ensure it's closed before pygame tries to read it
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    
    try:
        await communicate.save(path)

        # Play using pygame
        pygame.mixer.music.load(path)
        pygame.mixer.music.play()

        # Wait for the music to finish playing
        while pygame.mixer.music.get_busy():
            await asyncio.sleep(0.1)
            
        pygame.mixer.music.unload() # Unload to release the file lock
        
    except Exception as e:
        print(f"[Speaker] Error during playback: {e}")
    finally:
        # Cleanup
        try:
            if os.path.exists(path):
                os.remove(path)
        except Exception as e:
            print(f"[Speaker] Cleanup error: {e}")


def speak(text: str):
    """Synchronous wrapper — call this from anywhere."""
    print(f"[Speaker] 🔊 {text}")
    try:
        # Check if an event loop is already running
        loop = asyncio.get_event_loop()
        if loop.is_running():
            # If in an async context, we should ideally await it, 
            # but for this synchronous wrapper:
            loop.create_task(_speak_async(text))
        else:
            asyncio.run(_speak_async(text))
    except RuntimeError:
        # No event loop exists
        asyncio.run(_speak_async(text))
