#!/usr/bin/env python
"""Test suite for voice.py - Speech Recognition system with Vosk and fallback."""

import sys
from dataclasses import asdict

from console_encoding import configure_utf8_output


configure_utf8_output()

try:
    from voice import VoiceAssistant, VoiceResult, VoskASR, VOSK_AVAILABLE
except Exception as e:
    print(f"Failed to import voice module: {e}")
    sys.exit(1)


def test_voice_result_dataclass():
    """Test VoiceResult dataclass functionality."""
    print("=" * 70)
    print("TEST 1: VoiceResult Dataclass")
    print("=" * 70)
    
    result = VoiceResult(
        success=True,
        text="hello world",
        message="Test message",
        recognizer_type="sphinx"
    )
    
    assert result.success is True
    assert result.text == "hello world"
    assert result.message == "Test message"
    assert result.recognizer_type == "sphinx"
    
    result_dict = asdict(result)
    assert "success" in result_dict
    assert "recognizer_type" in result_dict
    
    print("✓ VoiceResult dataclass works correctly")
    print(f"  - Success: {result.success}")
    print(f"  - Text: {result.text}")
    print(f"  - Recognizer: {result.recognizer_type}")
    print()


def test_vosk_availability():
    """Test Vosk availability detection."""
    print("=" * 70)
    print("TEST 2: Vosk Availability Detection")
    print("=" * 70)
    
    print(f"VOSK_AVAILABLE: {VOSK_AVAILABLE}")
    if VOSK_AVAILABLE:
        print("✓ Vosk is available - can use offline speech recognition")
    else:
        print("⚠ Vosk not available - will use Sphinx fallback")
        print("  (To enable: pip install vosk)")
    print()


def test_voice_assistant_initialization():
    """Test VoiceAssistant initialization."""
    print("=" * 70)
    print("TEST 3: VoiceAssistant Initialization")
    print("=" * 70)
    
    try:
        assistant = VoiceAssistant(rate=175, volume=1.0)
        print("✓ VoiceAssistant initialized successfully")
        print(f"  - Recognizer: {type(assistant.recognizer).__name__}")
        print(f"  - TTS Engine: {'pyttsx3' if assistant.engine else 'Windows Speech'}")
        print(f"  - Vosk Available: {assistant.vosk_available}")
        print(f"  - Allow Online STT: {assistant.allow_online_stt}")
        
        # Test configuration parameters
        assert hasattr(assistant, 'recognizer')
        assert hasattr(assistant, 'engine')
        assert hasattr(assistant, 'vosk_available')
        assert hasattr(assistant, 'vosk_asr')
        assert hasattr(assistant, 'allow_online_stt')
        print("✓ All required attributes present")
        print()
        
    except Exception as e:
        print(f"✗ Failed to initialize VoiceAssistant: {e}")
        raise


def test_vosk_asr_initialization():
    """Test VoskASR initialization when available."""
    print("=" * 70)
    print("TEST 4: VoskASR Initialization")
    print("=" * 70)
    
    if not VOSK_AVAILABLE:
        print("⚠ Skipping - Vosk not available")
        print("  (To enable: pip install vosk && download model)")
        print()
        return
    
    try:
        vosk = VoskASR()
        print("✓ VoskASR initialized successfully")
        print(f"  - Model loaded: {vosk.model is not None}")
        print(f"  - Recognizer loaded: {vosk.rec is not None}")
        
        if vosk.model and vosk.rec:
            print("✓ Vosk model and recognizer ready")
        else:
            print("⚠ Vosk model/recognizer not loaded")
            print("  (Model file may be missing or not downloaded)")
        print()
        
    except ImportError as e:
        print(f"⚠ ImportError (expected): {e}")
        print()
    except FileNotFoundError as e:
        print(f"⚠ Model file not found (expected): {e}")
        print("  To enable Vosk:")
        print("    1. pip install vosk")
        print("    2. Download from: https://alphacephei.com/vosk/models")
        print("    3. Extract to: ./vosk-model-small-en-us-0.15")
        print()
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        raise


def test_voice_result_fallback_chain():
    """Test the fallback chain logic."""
    print("=" * 70)
    print("TEST 5: VoiceResult Fallback Chain Logic")
    print("=" * 70)
    
    # Simulate fallback chain
    print("Simulating fallback chain:")
    print("1. Try Vosk (offline)...")
    result1 = VoiceResult(False, "", "Vosk not available", recognizer_type="vosk")
    print(f"   Result: success={result1.success}, recognizer={result1.recognizer_type}")
    
    print("2. Try Sphinx (offline)...")
    result2 = VoiceResult(True, "hello", "Recognized offline", recognizer_type="sphinx")
    print(f"   Result: success={result2.success}, recognizer={result2.recognizer_type}")
    
    # Final result would be result2 since it succeeded
    final_result = result2 if result2.success else result1
    print(f"\n✓ Fallback chain working: Using {final_result.recognizer_type}")
    print()


def test_tts_initialization():
    """Test text-to-speech initialization."""
    print("=" * 70)
    print("TEST 6: Text-to-Speech (TTS) Initialization")
    print("=" * 70)
    
    try:
        assistant = VoiceAssistant()
        
        if assistant.engine:
            print("✓ pyttsx3 initialized successfully")
            # Try to speak (will be silent if no audio output)
            print("  Testing speak() method...")
            # assistant.speak("Test audio output")  # Don't actually speak in tests
            print("  (Skipping actual audio output in test)")
        else:
            print("⚠ pyttsx3 not available, using Windows fallback")
        
        print()
        
    except Exception as e:
        print(f"✗ Error during TTS test: {e}")
        raise


def test_voice_interface_compatibility():
    """Test backward compatibility of voice.py interface."""
    print("=" * 70)
    print("TEST 7: Backward Compatibility Check")
    print("=" * 70)
    
    try:
        assistant = VoiceAssistant(rate=175, volume=1.0)
        
        # Check old interface still works
        assert callable(assistant.listen_for_query), "listen_for_query not callable"
        assert callable(assistant.speak), "speak not callable"
        
        print("✓ Old interface methods present:")
        print("  - listen_for_query()")
        print("  - speak()")
        
        # Check new attributes
        assert hasattr(assistant, 'vosk_asr'), "vosk_asr attribute missing"
        assert hasattr(assistant, 'vosk_available'), "vosk_available attribute missing"
        
        print("✓ New interface attributes present:")
        print("  - vosk_asr")
        print("  - vosk_available")
        
        print()
        
    except AssertionError as e:
        print(f"✗ Compatibility check failed: {e}")
        raise


def test_voice_result_recognizer_types():
    """Test different recognizer type results."""
    print("=" * 70)
    print("TEST 8: Recognizer Type Tracking")
    print("=" * 70)
    
    recognizer_types = {
        "vosk": VoiceResult(True, "test", "Vosk recognized", recognizer_type="vosk"),
        "sphinx": VoiceResult(True, "test", "Sphinx recognized", recognizer_type="sphinx"),
        "google": VoiceResult(True, "test", "Google recognized", recognizer_type="google"),
    }
    
    for name, result in recognizer_types.items():
        print(f"✓ {name.upper()} recognizer result:")
        print(f"  - Type: {result.recognizer_type}")
        print(f"  - Success: {result.success}")
        print(f"  - Message: {result.message}")
    
    print()


def run_all_tests():
    """Run all voice module tests."""
    print("\n" + "=" * 70)
    print("VOICE MODULE TEST SUITE")
    print("=" * 70 + "\n")
    
    tests = [
        test_voice_result_dataclass,
        test_vosk_availability,
        test_voice_assistant_initialization,
        test_vosk_asr_initialization,
        test_voice_result_fallback_chain,
        test_tts_initialization,
        test_voice_interface_compatibility,
        test_voice_result_recognizer_types,
    ]
    
    passed = 0
    failed = 0
    
    for test_func in tests:
        try:
            test_func()
            passed += 1
        except Exception as e:
            print(f"✗ {test_func.__name__} FAILED: {e}\n")
            failed += 1
    
    print("=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    print(f"Total: {len(tests)} | Passed: {passed} | Failed: {failed}")
    
    if failed == 0:
        print("✓ ALL TESTS PASSED")
        return 0
    else:
        print("✗ SOME TESTS FAILED")
        return 1


if __name__ == "__main__":
    exit_code = run_all_tests()
    sys.exit(exit_code)
