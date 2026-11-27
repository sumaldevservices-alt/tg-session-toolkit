"""
Telegram Session Toolkit
Safely decode, validate, and inspect Telethon and Pyrogram StringSessions.
"""

from tg_session_toolkit.models import SessionInfo, DC_LOCATIONS
from tg_session_toolkit.decoder import (
    decode_telethon_session,
    decode_pyrogram_session,
    identify_and_decode,
)

__version__ = "1.0.0"
__all__ = [
    "SessionInfo",
    "DC_LOCATIONS",
    "decode_telethon_session",
    "decode_pyrogram_session",
    "identify_and_decode",
]
