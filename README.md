# Meta Reporter

Meta Reporter is an automated bot suite designed to interact with Instagram utilizing the `nodriver` library. The primary goal of this project is to create an automated flow for reporting specific Instagram posts or profiles while actively evading generic bot-detection mechanisms via stealth and human-like interactions.

## 🚀 Features

The tools included simulate real human behaviors and disguise the browser fingerprint to reduce the likelihood of triggering CAPTCHAs or immediate blocks:

- **Human-like Interactions:** Randomized mouse movements, delays, and directional scrolling mimic organic interaction rhythms.
- **Fingerprint Disguising:** Spoofs viewport capabilities, user agents, and window resolutions on each run.
- **Proxy Support:** Capable of running the browser instances behind specified proxy connections.
- **Persistent Sessions:** Saves user data directories (cookies, cached logins) so that repeated runs do not hit the initial login wall or trigger repetitive suspicious-login alerts.
- **Semi-Automated Recovery:** Uses a wait-prompt architecture. If a CAPTCHA or a new login flow interrupts the session, the automation pauses, allowing the human user to solve the check manually before continuing.

## 📋 Prerequisites

It is required to run these programs inside a **virtual environment** because modern systems (like Ubuntu via PEP 668) prevent globally pip-installing complex Python dependencies.

1. Ensure your virtual environment is active:
   ```bash
   source .venv/bin/activate
   ```
2. Your terminal prompt should now have `(.venv)` at the beginning, confirming the environment is active and `nodriver` is correctly available.

## 💻 Available Bots

### 1. The Main Engine (`instagram_report_bot.py`)
This is the fully functioning, top-level bot that combines all evasion features into a singular operational flow to report an Instagram link.

**Usage:**
```bash
python instagram_report_bot.py <target_instagram_url> [--proxy IP:PORT]
```

**Examples:**
- Report a specific post:
  ```bash
  python instagram_report_bot.py https://www.instagram.com/p/SHORTCODE/
  ```
- Run the bot through a proxy:
  ```bash
  python instagram_report_bot.py https://www.instagram.com/p/SHORTCODE/ --proxy 77.103.240.3:8080
  ```

**How it works (Results & Outcomes):**
1. Launches the browser and checks your login state. If not logged in, it pauses on the terminal asking you to manually log in.
2. Navigates to the targeted Profile or Post.
3. Performs natural randomized scrolling and cursor events.
4. Searches the page's HTML securely for the "More options" (...) modal, text buttons, and specifically clicks through "Report" -> "Spam" (Default) -> "Submit/Next".
5. If it cannot find structural elements matching standard formats, it pauses rather than failing out so that you can manually select the correct option, thereby increasing resilience against UI changes.

### 2. Standalone Prototypes & Sandbox Scripts

If you want to test specific evasion routines individually without triggering the full reporting path, use the sandbox scripts:

- **`proxy_bot.py`**: Tests if a specific proxy string connects and verifies the masked IP by opening `httpbin.org/ip`.
  ```bash
  python proxy_bot.py
  ```
- **`disguised_bot.py`**: Tests fingerprint protections by launching a browser pointing to `bot.sannysoft.com`, generating random heights/widths and simulating different operating systems.
  ```bash
  python disguised_bot.py
  ```
- **`human_bot.py`**: Tests pure interaction simulations. Opens the Instagram login page, simulates random cursor jumps, clicks, and scrolling logic, and then safely stops.
  ```bash
  python human_bot.py
  ```

## ⚠️ Important Considerations
- **Anti-Bot Volatility:** Instagram frequently updates its application syntax and changes class names or SVG labels. The `instagram_report_bot.py` is configured to fall back to a manual terminal prompt if those tags break so you do not lose a running session. 
- **CAPTCHAs:** Regardless of the fingerprinting strategies employed, headless Chromium is an arms race against companies like Cloudflare and Meta. It is highly recommended to monitor the browser window during runs.
