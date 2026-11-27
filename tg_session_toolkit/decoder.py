import base64
import ipaddress
import struct
from typing import Optional

from tg_session_toolkit.models import SessionInfo, DC_LOCATIONS


def decode_telethon_session(session_string: str) -> SessionInfo:
    """
    Decodes and validates a Telethon StringSession.
    Telethon string session format:
      1 character version ('1') + base64url-encoded data
      Data: >B (DC ID), 4 bytes (IPv4) or 16 bytes (IPv6), >H (Port), 256 bytes (Auth Key)
    """
    cleaned = session_string.strip()
    if not cleaned:
        raise ValueError("Session string cannot be empty")

    version = cleaned[0]
    if version != "1":
        raise ValueError(f"Unsupported Telethon session version: {version}")

    raw_b64 = cleaned[1:]
    # Fix padding
    missing_padding = len(raw_b64) % 4
    if missing_padding:
        raw_b64 += "=" * (4 - missing_padding)

    try:
        data = base64.urlsafe_b64decode(raw_b64)
    except Exception as e:
        raise ValueError(f"Invalid base64 payload: {e}")

    # Total length:
    # IPv4: 1 (dc) + 4 (ip) + 2 (port) + 256 (key) = 263 bytes
    # IPv6: 1 (dc) + 16 (ip) + 2 (port) + 256 (key) = 275 bytes
    if len(data) == 263:
        dc_id = data[0]
        ip = str(ipaddress.IPv4Address(data[1:5]))
        port = struct.unpack(">H", data[5:7])[0]
        auth_key = data[7:]
    elif len(data) == 275:
        dc_id = data[0]
        ip = str(ipaddress.IPv6Address(data[1:17]))
        port = struct.unpack(">H", data[17:19])[0]
        auth_key = data[19:]
    else:
        raise ValueError(f"Invalid Telethon session byte length: {len(data)} (expected 263 or 275 bytes)")

    location = DC_LOCATIONS.get(dc_id, {}).get("name", f"Unknown DC ({dc_id})")

    return SessionInfo(
        framework="telethon",
        dc_id=dc_id,
        dc_location=location,
        ip=ip,
        port=port,
        auth_key_valid=len(auth_key) == 256,
        auth_key_length=len(auth_key),
    )


def decode_pyrogram_session(session_string: str) -> SessionInfo:
    """
    Decodes and validates a Pyrogram StringSession (v2).
    Format typically packed with struct:
      dc_id (1 byte), test_mode (1 byte), auth_key (256 bytes), user_id (8 or 4 bytes), is_bot (1 byte)
    """
    cleaned = session_string.strip()
    if not cleaned:
        raise ValueError("Session string cannot be empty")

    raw_b64 = cleaned
    missing_padding = len(raw_b64) % 4
    if missing_padding:
        raw_b64 += "=" * (4 - missing_padding)

    try:
        data = base64.urlsafe_b64decode(raw_b64)
    except Exception as e:
        raise ValueError(f"Invalid base64 payload: {e}")

    # Pyrogram storage size checks
    # Standard format: >B?256sQ? (267 bytes for 64-bit user_id) or >B?256sI? (263 bytes for 32-bit user_id)
    if len(data) == 267:
        dc_id, test_mode, auth_key, user_id, is_bot = struct.unpack(">B?256sQ?", data)
    elif len(data) == 263:
        dc_id, test_mode, auth_key, user_id, is_bot = struct.unpack(">B?256sI?", data)
    elif len(data) == 271:
        # 356 bytes or variant
        dc_id = data[0]
        test_mode = bool(data[1])
        auth_key = data[2:258]
        user_id = struct.unpack(">Q", data[258:266])[0]
        is_bot = bool(data[266])
    else:
        raise ValueError(f"Unrecognized Pyrogram session byte length: {len(data)}")

    location = DC_LOCATIONS.get(dc_id, {}).get("name", f"Unknown DC ({dc_id})")

    return SessionInfo(
        framework="pyrogram",
        dc_id=dc_id,
        dc_location=location,
        ip=DC_LOCATIONS.get(dc_id, {}).get("ip"),
        port=443,
        auth_key_valid=len(auth_key) == 256,
        auth_key_length=len(auth_key),
        user_id=user_id,
        is_bot=is_bot,
        test_mode=test_mode,
    )


def identify_and_decode(session_string: str) -> SessionInfo:
    """
    Automatically detects whether the session string is Telethon or Pyrogram,
    and returns parsed SessionInfo metadata.
    """
    cleaned = session_string.strip()
    if not cleaned:
        raise ValueError("Session string cannot be empty")

    # Telethon sessions start with '1' and are around ~352 characters
    if cleaned.startswith("1") and len(cleaned) in range(340, 380):
        try:
            return decode_telethon_session(cleaned)
        except Exception:
            pass

    # Try Pyrogram
    try:
        return decode_pyrogram_session(cleaned)
    except Exception:
        pass

    # Fallback retry telethon
    try:
        return decode_telethon_session(cleaned)
    except Exception as e:
        raise ValueError(f"Could not identify or decode session string format: {e}")
