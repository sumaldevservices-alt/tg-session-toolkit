import pytest
import base64
import struct
import ipaddress

from tg_session_toolkit.models import DC_LOCATIONS
from tg_session_toolkit.decoder import (
    decode_telethon_session,
    decode_pyrogram_session,
    identify_and_decode,
)


def create_mock_telethon_session(dc_id: int = 2, ip_str: str = "149.154.167.51", port: int = 443):
    ip_bytes = ipaddress.IPv4Address(ip_str).packed
    auth_key = b"A" * 256
    payload = struct.pack(">B", dc_id) + ip_bytes + struct.pack(">H", port) + auth_key
    b64 = base64.urlsafe_b64encode(payload).decode("ascii")
    return f"1{b64}"


def create_mock_pyrogram_session(dc_id: int = 4, test_mode: bool = False, user_id: int = 123456789, is_bot: bool = False):
    auth_key = b"B" * 256
    payload = struct.pack(">B?256sQ?", dc_id, test_mode, auth_key, user_id, is_bot)
    return base64.urlsafe_b64encode(payload).decode("ascii")


def test_decode_telethon_session():
    session = create_mock_telethon_session(dc_id=2, ip_str="149.154.167.51", port=443)
    info = decode_telethon_session(session)

    assert info.framework == "telethon"
    assert info.dc_id == 2
    assert "Amsterdam" in info.dc_location
    assert info.ip == "149.154.167.51"
    assert info.port == 443
    assert info.auth_key_valid is True
    assert info.auth_key_length == 256


def test_decode_pyrogram_session():
    session = create_mock_pyrogram_session(dc_id=5, user_id=987654321, is_bot=False)
    info = decode_pyrogram_session(session)

    assert info.framework == "pyrogram"
    assert info.dc_id == 5
    assert "Singapore" in info.dc_location
    assert info.user_id == 987654321
    assert info.is_bot is False
    assert info.auth_key_valid is True


def test_identify_and_decode():
    telethon_session = create_mock_telethon_session(dc_id=1)
    pyro_session = create_mock_pyrogram_session(dc_id=3)

    t_info = identify_and_decode(telethon_session)
    assert t_info.framework == "telethon"
    assert t_info.dc_id == 1

    p_info = identify_and_decode(pyro_session)
    assert p_info.framework == "pyrogram"
    assert p_info.dc_id == 3


def test_invalid_sessions():
    with pytest.raises(ValueError):
        decode_telethon_session("")

    with pytest.raises(ValueError):
        decode_telethon_session("invalid_string_format")

    with pytest.raises(ValueError):
        decode_pyrogram_session("12345")


def test_dc_locations():
    assert 1 in DC_LOCATIONS
    assert 2 in DC_LOCATIONS
    assert 5 in DC_LOCATIONS
    assert "Singapore" in DC_LOCATIONS[5]["name"]
