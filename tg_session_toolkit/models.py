from dataclasses import dataclass
from typing import Optional


DC_LOCATIONS = {
    1: {"name": "DC1 - Miami, USA", "region": "Americas", "ip": "149.154.175.50"},
    2: {"name": "DC2 - Amsterdam, Netherlands", "region": "Europe", "ip": "149.154.167.51"},
    3: {"name": "DC3 - Miami, USA", "region": "Americas", "ip": "149.154.175.100"},
    4: {"name": "DC4 - Amsterdam, Netherlands", "region": "Europe", "ip": "149.154.167.91"},
    5: {"name": "DC5 - Singapore", "region": "Asia", "ip": "91.108.56.130"},
}


@dataclass
class SessionInfo:
    framework: str  # "telethon" or "pyrogram"
    dc_id: int
    dc_location: str
    ip: Optional[str]
    port: Optional[int]
    auth_key_valid: bool
    auth_key_length: int
    user_id: Optional[int] = None
    is_bot: Optional[bool] = None
    test_mode: bool = False

    def to_dict(self) -> dict:
        return {
            "framework": self.framework,
            "dc_id": self.dc_id,
            "dc_location": self.dc_location,
            "ip": self.ip,
            "port": self.port,
            "auth_key_valid": self.auth_key_valid,
            "auth_key_length": self.auth_key_length,
            "user_id": self.user_id,
            "is_bot": self.is_bot,
            "test_mode": self.test_mode,
        }
