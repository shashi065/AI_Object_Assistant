#!/usr/bin/env python3
"""
Fix PyTorch import hanging issue on Windows.

This script addresses the PyTorch CUDA initialization hanging problem
by switching to CPU-only version of PyTorch.

Run this ONCE to fix the issue:
    python fix_pytorch.py
"""

import subprocess
import sys
import os

from console_encoding import configure_utf8_output


configure_utf8_output()

def main():
    print("=" * 70)
    print("PyTorch Import Fix - CPU-Only Version")
    print("=" * 70)
    print()
    print("Issue: PyTorch hanging during import due to CUDA initialization")
    print("Solution: Install CPU-only PyTorch version")
    print()
    
    # Step 1: Uninstall current PyTorch
    print("[STEP 1] Uninstalling current PyTorch...")
    result = subprocess.run(
        [sys.executable, "-m", "pip", "uninstall", "-y", "torch", "torchvision", "torchaudio"],
        capture_output=False
    )
    if result.returncode != 0:
        print("Warning: Could not uninstall all PyTorch packages (may not be installed)")
    print()
    
    # Step 2: Install CPU-only PyTorch
    print("[STEP 2] Installing PyTorch CPU-only version...")
    print("This may take 2-3 minutes...")
    print()
    
    result = subprocess.run(
        [sys.executable, "-m", "pip", "install", "torch", "torchvision", "torchaudio", "--index-url", "https://download.pytorch.org/whl/cpu"],
        capture_output=False
    )
    
    if result.returncode != 0:
        print()
        print("ERROR: Installation failed. Try manual installation:")
        print()
        print("  python -m pip install --upgrade pip")
        print("  python -m pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu")
        return 1
    
    print()
    print("=" * 70)
    print("[SUCCESS] PyTorch CPU version installed successfully!")
    print("=" * 70)
    print()
    print("Testing import...")
    
    try:
        import torch
        print(f"✅ PyTorch version: {torch.__version__}")
        print(f"✅ CUDA available: {torch.cuda.is_available()}")
        print(f"✅ CPU available: True")
        print()
        print("You can now run: python main.py")
        return 0
    except ImportError as e:
        print(f"❌ Error importing PyTorch: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
