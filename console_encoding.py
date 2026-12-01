"""Console compatibility helpers for Windows PowerShell/cmd."""

from __future__ import annotations

import sys


def configure_utf8_output() -> None:
    """Allow status symbols to print in legacy Windows code pages."""
    for stream_name in ("stdout", "stderr"):
        stream = getattr(sys, stream_name, None)
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is None:
            continue

        try:
            reconfigure(encoding="utf-8", errors="replace")
        except (OSError, ValueError):
            pass
