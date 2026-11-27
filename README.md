<div align="center">

<!-- Animated Header -->
<a href="https://github.com/sumaldevservices-alt/tg-session-toolkit">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=22&pause=1000&color=00D2FF&center=true&vCenter=true&width=600&lines=%F0%9F%94%90+Telegram+Session+Toolkit;Decode+%E2%80%A2+Validate+%E2%80%A2+Inspect+MTProto+Sessions;Telethon+%26+Pyrogram+Auto-Detection;Zero+Dependencies+%E2%80%A2+100%25+Offline" alt="Typing SVG" />
</a>

<br/><br/>

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Telethon](https://img.shields.io/badge/Telethon-V1%20Session-0088cc?style=for-the-badge&logo=telegram&logoColor=white)](https://github.com/LonamiWebs/Telethon)
[![Pyrogram](https://img.shields.io/badge/Pyrogram-V2%20Session-2496ED?style=for-the-badge&logo=telegram&logoColor=white)](https://github.com/pyrogram/pyrogram)
[![Dependencies](https://img.shields.io/badge/Dependencies-Zero-brightgreen?style=for-the-badge)](.)
[![License](https://img.shields.io/badge/License-MIT-F5A623?style=for-the-badge&logo=open-source-initiative&logoColor=white)](LICENSE)

<br/>

<p>
  <b>A privacy‑first, zero‑dependency Python library and CLI to safely decode, validate, and inspect Telegram MTProto StringSessions across both Telethon and Pyrogram frameworks — without ever touching the network.</b>
</p>

[⚡ Features](#-features) • [🔒 Privacy & Security](#-privacy--security-first) • [📦 Installation](#-installation) • [💻 CLI](#-cli-usage) • [🐍 Python API](#-python-api) • [🌐 DC Network](#-telegram-datacenter-network) • [🧪 Tests](#-testing)

</div>

---

## ⚡ Features

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>🔍 Multi‑Framework Auto‑Detection</h4>
      <p>Automatically identifies whether a session string belongs to <b>Telethon v1</b> or <b>Pyrogram v2</b> and selects the correct binary parser.</p>
    </td>
    <td width="50%" valign="top">
      <h4>🌍 Datacenter Resolver</h4>
      <p>Maps DC IDs → regional names, cities, and default IPs across Telegram's five production datacenters.</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>🔑 256‑Bit AuthKey Integrity</h4>
      <p>Verifies the MTProto AES/RSA cryptographic key length and struct integrity — <b>without ever printing or logging plain keys</b>.</p>
    </td>
    <td width="50%" valign="top">
      <h4>📦 Zero External Dependencies</h4>
      <p>Built 100% on Python's standard library (<code>struct</code>, <code>base64</code>, <code>ipaddress</code>). Works on any Python 3.10+ installation out of the box.</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>🖥️ Developer CLI + JSON Export</h4>
      <p>Inspect sessions directly from the terminal. Pipe structured JSON into CI/CD scripts, monitoring, and automation workflows.</p>
    </td>
    <td width="50%" valign="top">
      <h4>🛡️ Pyrogram Extended Metadata</h4>
      <p>Extracts <b>User ID</b>, <b>Bot/User flag</b>, and <b>Test Server mode</b> from Pyrogram sessions — data not available in Telethon format.</p>
    </td>
  </tr>
</table>

---

## 🔒 Privacy & Security First

> [!IMPORTANT]
> **ZERO Network Calls. ZERO Telemetry. ZERO Data Collection.**
>
> This tool performs **100% offline, local‑only parsing**. It will **NEVER** transmit session strings, auth keys, user IDs, or any metadata over the internet. Your MTProto credentials stay completely on your machine.
>
> ✅ No outbound HTTP requests  
> ✅ No analytics or tracking  
> ✅ No temporary file writes  
> ✅ Auth keys are validated by length/structure only — never printed or logged  

---

## 📦 Installation

```bash
git clone https://github.com/sumaldevservices-alt/tg-session-toolkit.git
cd tg-session-toolkit
pip install -e .
```

> **Note:** Zero dependencies beyond Python 3.10+ stdlib. No `pip install` of third‑party packages required.

---

## 💻 CLI Usage

### Inspect a Telethon session
```bash
tg-session inspect "1BVtsOMQBu..."
```

```
========================================
 Framework:       TELETHON
 Datacenter:      DC2 - Amsterdam, Netherlands
 IP Address:      149.154.167.51
 Port:            443
 Auth Key Valid:  YES (256-bit AES/RSA)
========================================
```

### Inspect a Pyrogram session
```bash
tg-session inspect "BAAAAIgCAAD..."
```

```
========================================
 Framework:       PYROGRAM
 Datacenter:      DC5 - Singapore
 IP Address:      91.108.56.130
 Port:            443
 Auth Key Valid:  YES (256-bit AES/RSA)
 Telegram User:   987654321
 Account Type:    User Account
========================================
```

### Export JSON (for scripts & CI)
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

### View All Datacenters
```bash
tg-session dc-list
```

```
Telegram Datacenter Network:
  [DC1] DC1 - Miami, USA - Default IP: 149.154.175.50 (Americas)
  [DC2] DC2 - Amsterdam, Netherlands - Default IP: 149.154.167.51 (Europe)
  [DC3] DC3 - Miami, USA - Default IP: 149.154.175.100 (Americas)
  [DC4] DC4 - Amsterdam, Netherlands - Default IP: 149.154.167.91 (Europe)
  [DC5] DC5 - Singapore - Default IP: 91.108.56.130 (Asia)
```

---

## 🐍 Python API

```python
from tg_session_toolkit import identify_and_decode, decode_telethon_session

# Auto‑detect framework and decode
info = identify_and_decode("1BVtsOMQ...")

print(f"Framework:    {info.framework}")
print(f"Datacenter:   {info.dc_location}")
print(f"IP:           {info.ip}")
print(f"Auth Key OK:  {info.auth_key_valid}")

# Or decode a specific framework explicitly
telethon_info = decode_telethon_session("1BVtsOMQ...")
print(telethon_info.to_dict())
```

---

## 🌐 Telegram Datacenter Network

| DC ID | Location | Region | Default IP |
|:---:|---|---|---|
| **DC1** | Miami, USA | Americas | `149.154.175.50` |
| **DC2** | Amsterdam, Netherlands | Europe | `149.154.167.51` |
| **DC3** | Miami, USA | Americas | `149.154.175.100` |
| **DC4** | Amsterdam, Netherlands | Europe | `149.154.167.91` |
| **DC5** | Singapore | Asia | `91.108.56.130` |

---

## 🧪 Testing

```bash
pytest tests/ -v
```

```
tests/test_decoder.py::test_decode_telethon_session    PASSED
tests/test_decoder.py::test_decode_pyrogram_session    PASSED
tests/test_decoder.py::test_identify_and_decode        PASSED
tests/test_decoder.py::test_invalid_sessions           PASSED
tests/test_decoder.py::test_dc_locations               PASSED

======================== 5 passed in 0.05s =========================
```

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feat/my-feature`)
3. Write tests and ensure **100% pass**
4. Submit a Pull Request

---

## 📜 License

MIT License — see the `LICENSE` file.

<div align="center">
  <br/>
  <sub>Developed & Maintained by <b>Sumal Dev Services</b> · 100% Offline · Zero Dependencies · Privacy First</sub>
</div>
