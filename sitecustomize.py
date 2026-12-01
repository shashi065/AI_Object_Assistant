"""Project-wide Python startup tweaks for Windows consoles."""

from __future__ import annotations

try:
    from console_encoding import configure_utf8_output
except ImportError:
    configure_utf8_output = None

if configure_utf8_output is not None:
    configure_utf8_output()
