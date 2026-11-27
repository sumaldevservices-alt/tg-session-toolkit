<div align="center">

# 🔐 Telegram Session Toolkit

### **High-Performance MTProto StringSession Decoder, Inspector & Validator**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Telethon](https://img.shields.io/badge/Telethon-Compatible-0088cc?style=for-the-badge&logo=telegram&logoColor=white)](https://github.com/LonamiWebs/Telethon)
[![Pyrogram](https://img.shields.io/badge/Pyrogram-V2%20Compatible-2496ED?style=for-the-badge&logo=telegram&logoColor=white)](https://github.com/pyrogram/pyrogram)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

<p align="center">
  <b>A zero-dependency, local-first Python library and CLI tool to safely decode, validate, and inspect Telegram StringSessions across both Telethon and Pyrogram frameworks.</b>
</p>

[⚡ Features](#-features) • [🔒 Privacy & Security](#-privacy--security-first) • [🚀 Installation](#-installation) • [💻 CLI Usage](#-cli-usage) • [🐍 Python API](#-python-api)

<br/>

**Repository**
[sumaldevservices-alt/tg-session-toolkit](https://github.com/sumaldevservices-alt/tg-session-toolkit)

</div>

---

## ⚡ Features

- **Multi-Framework Auto-Detection:** Seamlessly identifies and parses **Telethon** (`v1`) and **Pyrogram** (`v2`) string sessions.
- **Datacenter Resolution:** Maps DC IDs to regional locations (DC1/DC3 Miami, DC2/DC4 Amsterdam, DC5 Singapore) and default IPs.
- **256-Bit AuthKey Integrity:** Verifies cryptographic key length and struct integrity without exposing plain keys.
- **Zero External Dependencies:** Built 100% on standard Python libraries (`struct`, `base64`, `ipaddress`).
- **Developer CLI & JSON Output:** Inspect sessions from your terminal or pipe structured JSON directly into DevOps scripts.

---

## 🔒 Privacy & Security First

> [!IMPORTANT]
> **No Network Calls / No Telemetry:** This tool performs **100% offline parsing**. It **NEVER** transmits session strings, auth keys, or user IDs over the internet or any third-party service. Your MTProto credentials remain completely safe on your local machine.

---

## 🚀 Installation

```bash
git clone https://github.com/sumaldevservices-alt/tg-session-toolkit.git
cd tg-session-toolkit
pip install -e .
```

---

## 💻 CLI Usage

### Inspect a session
```bash
tg-session inspect "1BVtsOMQBu..."
```

**Output:**
```text
========================================
 Framework:       TELETHON
 Datacenter:      DC2 - Amsterdam, Netherlands
 IP Address:      149.154.167.51
 Port:            443
 Auth Key Valid:  YES (256-bit AES/RSA)
========================================
```

### Export as JSON
```bash
tg-session inspect "1BVtsOMQBu..." --json
```

```json
{
  "framework": "telethon",
  "dc_id": 2,
  "dc_location": "DC2 - Amsterdam, Netherlands",
  "ip": "149.154.167.51",
  "port": 443,
  "auth_key_valid": true,
  "auth_key_length": 256,
  "user_id": null,
  "is_bot": null,
  "test_mode": false
}
```

### View Datacenter Network
```bash
tg-session dc-list
```

---

## 🐍 Python API

```python
from tg_session_toolkit import identify_and_decode

session_str = "1BVtsOMQ..."
info = identify_and_decode(session_str)

print(f"Framework: {info.framework}")
print(f"Datacenter: {info.dc_location}")
print(f"Key Valid: {info.auth_key_valid}")
```

---

## 🧪 Testing

Run unit tests with pytest:
```bash
pytest tests/
```

---

## 📜 License

MIT License. Developed & Maintained by **Sumal Dev Services**.
