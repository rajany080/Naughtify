# Naughtify 📬

*Async Notifications Made Simple (WIP)*

Naughtify is an **open-source notification handler library** written in Python.
It helps you send, track, and manage notifications across different mediums (WhatsApp, SMS, Email, etc.) using services like **MSG91**, while keeping everything **pluggable, async-friendly, and open for extension**.

⚠️ **Note:** This project is under active development. Expect breaking changes.

---

## ✨ Features (Planned + Implemented)

* 🔌 Connect any SQL database (Postgres, SQLite, MySQL, etc.)
* 📬 Unified API for sending notifications across multiple channels
* ⏳ Task-based notification queue with status tracking
* ⚡ Async-first design (`asyncio` powered)
* 🧩 Service adapters — start with MSG91, extend to your own service
* 🛠️ Open source and extensible

---

## 📦 Installation

Since this is not yet on PyPI, install locally:

```bash
git clone https://github.com/your-username/Naughtify.git
cd Naughtify
pip install -e .
```

---

## 🚀 Quick Start

```python
import asyncio
from CoreLogic.core import Naughtify

async def main():
    client = Naughtify(
        db_url="sqlite+aiosqlite:///naughtify.db",
        service_config={"msg91": {"api_key": "YOUR_API_KEY"}}
    )

    await client.connect_to_db()

    task_id = await client.send(
        user_id="1234567890",
        medium="whatsapp",
        message="Hello from Naughtify 🚀"
    )
    print(f"Task created with ID: {task_id}")

asyncio.run(main())
```

---

## 🗂️ Project Structure

```
Naughtify/
├── CoreLogic/
│   ├── __init__.py
│   └── core.py        # Main Naughtify client
├── tests/
│   └── test.py        # Unit tests
└── README.md
```

---

## 🛡️ License

⚠️ **License to be decided.** (Planned: MIT or Apache-2.0)

---

## 🛣️ Roadmap

* [x] Initial async client setup
* [ ] Database task manager (CRUD for notifications)
* [ ] Service adapter for MSG91
* [ ] Email + SMS service adapters
* [ ] Background worker for retries & scheduled tasks
* [ ] PyPI release

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!
Feel free to fork this repo and submit a PR.

---
