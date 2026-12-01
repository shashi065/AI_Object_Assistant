from __future__ import annotations

import json
import os
import subprocess
import threading
from dataclasses import dataclass
from pathlib import Path

import pyttsx3
import speech_recognition as sr

# Try to import optional dependencies
try:
    import vosk
    vosk.SetLogLevel(-1)
    VOSK_AVAILABLE = True
except ImportError:
    VOSK_AVAILABLE = False


@dataclass(frozen=True)
class VoiceResult:
    success: bool
    text: str
    message: str
    recognizer_type: str = "unknown"


class VoskASR:
    """Offline speech recognition using Vosk."""

    def __init__(self, model_path: str | None = None) -> None:
        """Initialize Vosk recognizer with optional custom model path."""
        if not VOSK_AVAILABLE:
            raise ImportError("Vosk is not installed. Install with: pip install vosk")

        self.model = None
        self.rec = None
        self._init_model(model_path)

    def _init_model(self, model_path: str | None = None) -> None:
        """Load Vosk model from path or default location."""
        try:
            if model_path is None:
                model_path = self._find_default_model()

            if not Path(model_path).exists():
                raise FileNotFoundError(
                    f"Vosk model not found at {model_path}. "
                    "Download from https://alphacephei.com/vosk/models"
                )

            self.model = vosk.Model(model_path)
            self.rec = vosk.KaldiRecognizer(self.model, 16000)
        except Exception as e:
            print(f"Vosk initialization error: {e}")
            self.model = None
            self.rec = None

    def _find_default_model(self) -> str:
        """Search for Vosk model in common locations."""
        possible_paths = [
            "vosk-model-small-en-us-0.15",
            Path.home() / "vosk-model-small-en-us-0.15",
            Path.home() / ".vosk" / "vosk-model-small-en-us-0.15",
            "/usr/share/vosk/models/vosk-model-small-en-us-0.15",
        ]

        for path in possible_paths:
            if Path(path).exists():
                return str(path)

        # Return default path (will fail gracefully if not present)
        return "vosk-model-small-en-us-0.15"

    def recognize(self, audio_data: sr.AudioData) -> VoiceResult:
        """Recognize speech from AudioData object."""
        if self.rec is None or self.model is None:
            return VoiceResult(
                False, "", "Vosk model not loaded", recognizer_type="vosk"
            )

        try:
            pcm_data = audio_data.get_raw_data(convert_rate=16000, convert_width=2)
            self.rec.AcceptWaveform(pcm_data)
            result = json.loads(self.rec.Result())

            text = result.get("text", "").strip()
            if text:
                return VoiceResult(
                    True,
                    text,
                    "Speech recognized offline (Vosk)",
                    recognizer_type="vosk",
                )

            if "partial" in result and result["partial"]:
                partial = result["partial"]
                if partial:
                    return VoiceResult(
                        True,
                        partial,
                        "Partial recognition (Vosk)",
                        recognizer_type="vosk",
                    )

            return VoiceResult(False, "", "No speech detected (Vosk)", recognizer_type="vosk")

        except json.JSONDecodeError:
            return VoiceResult(
                False, "", "Failed to parse Vosk response", recognizer_type="vosk"
            )
        except Exception as e:
            return VoiceResult(False, "", f"Vosk error: {e}", recognizer_type="vosk")


class VoiceAssistant:
    """Offline speech recognition wrapper with Vosk primary + SpeechRecognition fallback."""

    def __init__(self, rate: int = 175, volume: float = 1.0) -> None:
        self.recognizer = sr.Recognizer()
        self.recognizer.dynamic_energy_threshold = True
        self.engine = self._init_tts_engine(rate, volume)
        self._speech_lock = threading.Lock()
        self.allow_online_stt = os.getenv("ALLOW_ONLINE_STT", "1") == "1"

        # Initialize Vosk if available
        self.vosk_asr = None
        self.vosk_available = False
        if VOSK_AVAILABLE:
            try:
                self.vosk_asr = VoskASR()
                self.vosk_available = True
                print("[OK] Vosk initialized successfully for offline speech recognition")
            except Exception as e:
                print(f"[WARN] Vosk initialization failed: {e}")
                self.vosk_available = False

    @staticmethod
    def _init_tts_engine(rate: int, volume: float):
        """Initialize pyttsx3, but keep the app usable if Windows SAPI is broken."""
        try:
            engine = pyttsx3.init()
            engine.setProperty("rate", rate)
            engine.setProperty("volume", volume)
            return engine
        except Exception as exc:
            print(f"pyttsx3 warning: {exc}")
            print("Falling back to Windows System.Speech for spoken responses.")
            return None

    def listen_for_query(self, timeout: int = 5, phrase_time_limit: int = 5) -> VoiceResult:
        """Capture a short voice query from the default microphone.
        
        Tries Vosk first (fully offline), then falls back to SpeechRecognition
        (Sphinx for offline, Google for online if enabled).
        """
        try:
            with sr.Microphone() as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.6)
                audio = self.recognizer.listen(
                    source,
                    timeout=timeout,
                    phrase_time_limit=phrase_time_limit,
                )
        except sr.WaitTimeoutError:
            return VoiceResult(False, "", "No speech detected. Please try again.")
        except OSError as exc:
            return VoiceResult(False, "", f"Microphone error: {exc}")

        # Try Vosk first (fully offline)
        if self.vosk_available:
            vosk_result = self.vosk_asr.recognize(audio)
            if vosk_result.success:
                return vosk_result

        # Fallback to Sphinx (offline, SpeechRecognition)
        sphinx_result = self._recognize_with_sphinx(audio)
        if sphinx_result.success:
            return sphinx_result

        # Last resort: Google online if allowed
        if not self.allow_online_stt:
            return sphinx_result

        return self._recognize_with_google(audio)

    def _recognize_with_sphinx(self, audio: sr.AudioData) -> VoiceResult:
        """Use SpeechRecognition's offline Sphinx backend when installed."""
        try:
            text = self.recognizer.recognize_sphinx(audio)
            return VoiceResult(
                True, text, "Speech recognized offline (Sphinx)", recognizer_type="sphinx"
            )
        except sr.UnknownValueError:
            return VoiceResult(False, "", "Sorry, I could not understand the query.", recognizer_type="sphinx")
        except (sr.RequestError, ModuleNotFoundError):
            return VoiceResult(False, "", "Offline speech recognition is not available.", recognizer_type="sphinx")

    def _recognize_with_google(self, audio: sr.AudioData) -> VoiceResult:
        """Optional demo fallback using SpeechRecognition's Google recognizer."""
        try:
            text = self.recognizer.recognize_google(audio)
            return VoiceResult(True, text, "Speech recognized online (Google)", recognizer_type="google")
        except sr.UnknownValueError:
            return VoiceResult(False, "", "Sorry, I could not understand the query.", recognizer_type="google")
        except sr.RequestError:
            return VoiceResult(
                False,
                "",
                "Speech recognition unavailable. Install Vosk for offline voice or check internet for Google STT.",
                recognizer_type="google",
            )

    def speak(self, text: str) -> None:
        """Speak text without crashing the main app if audio output fails."""
        if not text:
            return

        with self._speech_lock:
            if self.engine is not None:
                try:
                    self.engine.say(text)
                    self.engine.runAndWait()
                    return
                except RuntimeError:
                    self.engine.stop()
                except Exception as exc:
                    print(f"pyttsx3 speech error: {exc}")

            self._speak_with_windows_speech(text)

    @staticmethod
    def _speak_with_windows_speech(text: str) -> None:
        """Fallback for Windows systems where pyttsx3 SAPI init fails."""
        safe_text = text.replace("'", "''")
        command = (
            "Add-Type -AssemblyName System.Speech; "
            "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
            f"$s.Speak('{safe_text}')"
        )
        try:
            subprocess.run(
                ["powershell", "-NoProfile", "-Command", command],
                check=False,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
        except Exception as exc:
            print(f"Text-to-speech fallback error: {exc}")
