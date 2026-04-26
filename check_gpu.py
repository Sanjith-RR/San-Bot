import torch
import sys

def check_gpu():
    print("--- GPU Diagnostic Tool ---")
    print(f"Python Version: {sys.version}")
    print(f"PyTorch Version: {torch.__version__}")
    
    cuda_available = torch.cuda.is_available()
    print(f"CUDA Available: {cuda_available}")
    
    if cuda_available:
        print(f"CUDA Version: {torch.version.cuda}")
        print(f"GPU Device: {torch.cuda.get_device_name(0)}")
        print(f"Total Memory: {torch.cuda.get_device_properties(0).total_memory / 1e9:.2f} GB")
        
        # Test a small tensor operation
        try:
            x = torch.rand(5, 3).cuda()
            print("Successfully offloaded tensor to GPU.")
        except Exception as e:
            print(f"Failed to use GPU: {e}")
    else:
        print("CUDA is NOT detected by PyTorch.")
        print("To use GPU, ensure you have an NVIDIA GPU and have installed the correct CUDA toolkit and cuDNN.")

if __name__ == "__main__":
    check_gpu()
