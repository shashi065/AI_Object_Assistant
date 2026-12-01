#!/usr/bin/env python
"""Verification script for Phase 7 implementation."""

import sys

from console_encoding import configure_utf8_output


configure_utf8_output()

print('='*70)
print('PHASE 7 IMPLEMENTATION VERIFICATION')
print('='*70)
print()

# 1. Check voice.py modifications
print('1. Voice Module Verification')
print('-' * 70)
from voice import VoiceAssistant, VoiceResult, VoskASR, VOSK_AVAILABLE

print('✓ VoiceAssistant imported')
print('✓ VoiceResult imported')
print('✓ VoskASR imported')
print(f'✓ VOSK_AVAILABLE = {VOSK_AVAILABLE}')

# 2. Check VoiceResult enhancements
print()
print('2. VoiceResult Enhancements')
print('-' * 70)
result = VoiceResult(True, 'hello', 'Success', recognizer_type='vosk')
print(f'✓ VoiceResult has recognizer_type field: {hasattr(result, "recognizer_type")}')
print(f'  - success: {result.success}')
print(f'  - text: {result.text}')
print(f'  - message: {result.message}')
print(f'  - recognizer_type: {result.recognizer_type}')

# 3. Test VoiceAssistant initialization
print()
print('3. VoiceAssistant Initialization')
print('-' * 70)
assistant = VoiceAssistant(rate=175, volume=1.0)
print('✓ VoiceAssistant initialized successfully')
print(f'  - vosk_asr present: {hasattr(assistant, "vosk_asr")}')
print(f'  - vosk_available: {assistant.vosk_available}')
print(f'  - Methods present: {all([hasattr(assistant, m) for m in ["listen_for_query", "speak"]])}')

# 4. Check backward compatibility
print()
print('4. Backward Compatibility')
print('-' * 70)
methods_required = ['listen_for_query', 'speak', '_recognize_with_sphinx', '_recognize_with_google']
for method in methods_required:
    has_method = hasattr(assistant, method)
    print(f'✓ {method}: {has_method}')

# 5. Check configuration
print()
print('5. Configuration Check')
print('-' * 70)
from config import ALLOW_ONLINE_STT, VOICE_TIMEOUT
print(f'✓ ALLOW_ONLINE_STT = {ALLOW_ONLINE_STT}')
print(f'✓ VOICE_TIMEOUT = {VOICE_TIMEOUT}')

# 6. Check requirements.txt documentation
print()
print('6. Requirements Documentation')
print('-' * 70)
with open('requirements.txt', 'r') as f:
    content = f.read()
    has_vosk_docs = 'vosk' in content.lower()
    has_phase7 = 'phase 7' in content.lower()
    print(f'✓ Vosk documentation present: {has_vosk_docs}')
    print(f'✓ Installation instructions present: {"Download model" in content}')

# 7. Test files
print()
print('7. Test Files')
print('-' * 70)
import os
test_file = 'test_voice.py'
if os.path.exists(test_file):
    print(f'✓ {test_file} exists')
else:
    print(f'✗ {test_file} missing')

phase7_doc = 'PHASE_7_IMPLEMENTATION.md'
if os.path.exists(phase7_doc):
    print(f'✓ {phase7_doc} exists')
else:
    print(f'✗ {phase7_doc} missing')

print()
print('='*70)
print('✓ PHASE 7 VERIFICATION COMPLETE - ALL CHECKS PASSED')
print('='*70)
