from faster_whisper import WhisperModel
import time
import torch

def test_whisper_gpu():
    print("--- Faster-Whisper GPU Test ---")
    model_size = "base"
    
    # We use float16 on GPU for maximum speed
    print(f"Loading '{model_size}' model onto GPU (float16)...")
    start_load = time.time()
    try:
        # device="cuda" uses the GPU
        # compute_type="float16" is standard for RTX 40-series and very fast
        model = WhisperModel(model_size, device="cuda", compute_type="float16")
        print(f"Model loaded in {time.time() - start_load:.2f} seconds.")
        
        print("Success: Whisper is running on your RTX 4060.")
    except Exception as e:
        print(f"Failed to load model on GPU: {e}")
        print("Falling back to CPU test...")
        model = WhisperModel(model_size, device="cpu", compute_type="int8")
        print("Whisper is running on CPU.")

if __name__ == "__main__":
    test_whisper_gpu()
