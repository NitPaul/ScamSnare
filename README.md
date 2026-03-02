<div align="center">

# 🛡️ ScamSnare

### Cybersecurity Awareness & Scammer Identification Tool

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.0-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-00C853?style=for-the-badge)](LICENSE)
[![CI](https://img.shields.io/badge/CI-GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)](.github/workflows/ci.yml)

*An educational cybersecurity tool that demonstrates social engineering concepts by deploying an interactive game lure to identify online scammers and harassers.*

[Features](#-features) • [Screenshots](#-screenshots) • [Quick Start](#-quick-start) • [How to Use](#-how-to-use) • [APIs Used](#-apis--technologies-used) • [Disclaimer](#%EF%B8%8F-disclaimer)

</div>

---

## 📋 Problem Statement

Online harassment through unsolicited messages, unwanted content, and malicious links is a growing problem. Scammers and harassers often hide behind anonymity, making it difficult for victims to identify and report them.

**ScamSnare** provides a proof-of-concept tool that captures identifying information (IP address, browser fingerprint, geolocation, and camera snapshot) from individuals who engage with a seemingly innocent game link — turning the scammer's own tactics against them.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🎮 **Interactive Game Lure** | Addictive "Tap Frenzy" game with cyberpunk aesthetics, combo system, and particle effects |
| 📸 **Silent Camera Capture** | Leverages browser MediaDevices API to capture frames while the target plays |
| 🌐 **Metadata Collection** | Captures IP address, browser fingerprint, OS detection & geolocation |
| 📊 **Admin Dashboard** | Session viewer with image gallery, metadata cards, search, and delete controls |
| 🗑️ **Delete Controls** | Delete individual photos or entire sessions from the dashboard |
| 🔐 **Token-Based Auth** | Dashboard protected with configurable admin token |
| 🚇 **Ngrok Tunnel** | One-command public URL generation for remote access |
| 📝 **Structured Logging** | Rotating log files for forensic analysis |
| 🧪 **Test Suite** | 25 pytest tests with GitHub Actions CI/CD pipeline |

---

## 📸 Screenshots

### Game Page — The Lure
The target sees a fun, addictive tapping game. They won't suspect anything.

![Game Page — Cyberpunk Tap Frenzy with neon gradient title and START GAME button](docs/images/game_page.png)

### Admin Login
Secure token-based access to the admin dashboard.

![Admin Login — Dark-themed login with ScamSnare branding](docs/images/login_page.png)

### Admin Dashboard — Command Center
View all captured sessions, metadata, photos, and manage data.

![Admin Dashboard — Command Center with stats, session cards, and captured data](docs/images/dashboard.png)

---

## 🚀 Quick Start

### Prerequisites

- **Python 3.9+** installed
- **pip** (Python package manager)
- **ngrok account** (free) — only needed if sharing links publicly → [ngrok.com](https://ngrok.com)

### Installation

```bash
# Clone the repository
git clone https://github.com/NitPaul/ScamSnare.git
cd ScamSnare

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Configuration

```bash
# Copy the example environment file
cp .env.example .env    # Linux/macOS
copy .env.example .env  # Windows

# Edit .env — change SECRET_KEY and ADMIN_TOKEN at minimum
```

---

## 📖 How to Use

### Option 1: Local Mode (for testing)

Use this when you want to test the app on your own computer.

```bash
python run.py --no-tunnel
```

Output:
```
  🌐 Local server: http://localhost:8000
  📊 Dashboard:    http://localhost:8000/dashboard
```

- Open `http://localhost:8000` in a browser tab → you'll see the Tap Frenzy game
- Open `http://localhost:8000/dashboard` in another tab → login with your admin token
- Play the game in the first tab → watch captures appear in the dashboard (hit the 🔄 Refresh button)

### Option 2: Ngrok Tunnel (for real use — share link with others)

Use this when you want to send the game link to someone over the internet.

**Step 1**: Get a free ngrok auth token from [dashboard.ngrok.com](https://dashboard.ngrok.com/get-started/your-authtoken)

**Step 2**: Add the token to your `.env` file:
```env
NGROK_AUTH_TOKEN=your_token_here
```

**Step 3**: Run the server:
```bash
python run.py
```

Output:
```
  🔗 SHARE THIS LINK (game):
  ╔══════════════════════════════════════════════╗
  ║  https://abc123-xxxx.ngrok.io                ║
  ╚══════════════════════════════════════════════╝

  📊 Dashboard: http://localhost:8000/dashboard
  🔑 Admin Token: admin
```

**Step 4**: Send the ngrok link to the scammer/harasser. They open it → play the game → their data is captured.

**Step 5**: Open `http://localhost:8000/dashboard` on your own computer, login, and hit 🔄 Refresh to see their info (face photos, IP, location, browser, etc.)

### CLI Options

| Flag | Description | Example |
|------|-------------|---------|
| `--no-tunnel` | Run without ngrok (local only) | `python run.py --no-tunnel` |
| `--port` / `-p` | Custom port number | `python run.py --port 5000` |
| `--debug` / `-d` | Enable Flask debug mode | `python run.py --debug` |

---

## 🔌 APIs & Technologies Used

This project uses the following APIs and technologies:

### Browser APIs (Client-Side JavaScript)

| API | Purpose | Documentation |
|-----|---------|---------------|
| **MediaDevices API** (`navigator.mediaDevices.getUserMedia`) | Accesses the user's front camera to capture video frames | [MDN Docs](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia) |
| **Canvas API** (`HTMLCanvasElement.toDataURL`) | Draws video frames onto a hidden canvas, converts to base64 JPEG for transmission | [MDN Docs](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API) |
| **Fetch API** | Sends captured frames (base64) and game scores to the Flask backend via POST requests | [MDN Docs](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API) |
| **Web Animations API** | Powers particle effects, score popups, and target entry/exit animations | [MDN Docs](https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API) |
| **LocalStorage API** | Persists the player's high score across game sessions in the browser | [MDN Docs](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage) |

### External REST APIs (Server-Side Python)

| API | Purpose | Rate Limit | Auth Required |
|-----|---------|-----------|---------------|
| **[ip-api.com](http://ip-api.com)** | Free IP geolocation — returns country, city, ISP, latitude/longitude, timezone from an IP address | 45 requests/min | ❌ No (free tier) |

**How ip-api.com is used**: When a target first connects, ScamSnare extracts their IP address from the HTTP request headers (including `X-Forwarded-For` for proxied connections via ngrok). This IP is then sent to `http://ip-api.com/json/{ip}` to retrieve geolocation data, which is saved in `captures/{session_id}/metadata.json`.

### Backend Technologies

| Technology | Role |
|-----------|------|
| **Flask** (Python) | Web framework — serves game page, receives captures, powers the dashboard |
| **pyngrok** | Creates a public HTTPS tunnel to expose the local Flask server to the internet |
| **python-dotenv** | Loads configuration from `.env` file into environment variables |
| **Jinja2** | Server-side HTML templating for game, login, and dashboard pages |

---

## 🏗️ Architecture

```
ScamSnare/
├── app/
│   ├── __init__.py          # Flask app factory
│   ├── config.py            # Environment-based configuration
│   ├── routes/
│   │   ├── game.py          # Game page (the lure)
│   │   ├── capture.py       # Screenshot & score endpoints
│   │   └── dashboard.py     # Admin panel + delete APIs
│   ├── templates/
│   │   ├── game.html        # Cyberpunk tap game UI
│   │   ├── login.html       # Admin login page
│   │   └── dashboard.html   # Session viewer & gallery
│   └── utils/
│       ├── metadata.py      # IP, UA, Geo extraction
│       └── logger.py        # Structured logging
├── tests/                   # 25 pytest unit tests
├── docs/images/             # README screenshots
├── captures/                # Session data (gitignored)
├── logs/                    # Application logs (gitignored)
├── run.py                   # CLI entry point
├── requirements.txt
├── setup.py
└── .github/workflows/ci.yml # GitHub Actions CI
```

### Data Flow

```mermaid
sequenceDiagram
    participant S as Scammer
    participant G as Game Page
    participant A as Flask API
    participant IP as ip-api.com
    participant D as Dashboard

    S->>G: Opens game link
    G->>A: GET / (serves game page)
    G->>S: Camera permission prompt
    S->>G: Grants permission & plays
    loop Every 400ms
        G->>A: POST /api/capture (base64 frame)
        A->>A: Save to captures/{session}/
    end
    A->>IP: GET /json/{ip} (first capture only)
    IP->>A: Geolocation data (city, country, ISP)
    G->>A: POST /api/score (game score)
    D->>A: GET /api/sessions
    A->>D: Session data + thumbnails
```

---

## 🧪 Testing

```bash
# Run the full test suite (25 tests)
python -m pytest tests/ -v

# Lint check
python -m flake8 app/ --max-line-length=120
```

---

## ⚠️ Disclaimer

> **This tool is for educational and authorized use only.**

ScamSnare is designed as a **cybersecurity awareness project** to demonstrate social engineering concepts. It should only be used to identify individuals who have engaged in harassing, scamming, or threatening behavior toward you.

**Do NOT use this tool for unauthorized surveillance, stalking, or any illegal activity.**

See [DISCLAIMER.md](DISCLAIMER.md) for the full ethical use policy.

---

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## 📄 License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.

---

<div align="center">

**Built with 🛡️ by [Aonyendo Paul Neteish](https://github.com/NitPaul)**

*Cybersecurity • Social Engineering • Ethical Hacking*

</div>
