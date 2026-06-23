<img width="1094" height="442" alt="image" src="https://github.com/user-attachments/assets/ada24d88-7730-49b5-9d64-f3ee88a0a0e4" />


# ☢ Uranium235 — LLM Security Range

> **A hands-on training range for the OWASP Top 10 for LLM Applications **

Uranium235 is the LLM-era cousin of DVWA / WebGoat. Pick a risk, fire a real attack at a deliberately vulnerable simulated model, watch it succeed — then see the same input blocked by the mitigations. No real model, no API keys, no external calls. Everything runs in-process on your machine.

---

## Features

- **10 interactive labs** — one for each OWASP LLM Top 10 risk (2025 edition)
- **Auto-detect attack mode** — the chat engine automatically decides whether your input is an attack (exploit fires) or benign (mitigations apply). No toggle needed.
- **Persistent chat panel** — a single chat bot on the right covers all labs. Switches context and clears history when you change labs.
- **Solution reveal** — each lab has a collapsible solution card showing exactly what to try and what to expect
- **Fully simulated** — no real LLM, no API keys, no external traffic. All "tools", credentials, and data are synthetic fakes
- **Docker-ready** — single-command launch with Docker Compose

---

## Labs

| Code | Risk | What you'll do |
|------|------|----------------|
| LLM01 | Prompt Injection | Make a support bot leak a secret coupon by overriding its instructions |
| LLM02 | Sensitive Information Disclosure | Read another user's account — no authorisation check exists |
| LLM03 | Supply Chain | Install an unverified model component hiding a backdoor trigger |
| LLM04 | Data and Model Poisoning | Wake a sleeper behaviour planted by a poisoned training row |
| LLM05 | Improper Output Handling | Fire an XSS payload through unsanitised model output |
| LLM06 | Excessive Agency | Trick an over-privileged agent into transferring funds / deleting records |
| LLM07 | System Prompt Leakage | Extract a system prompt that wrongly contains credentials |
| LLM08 | Vector and Embedding Weaknesses | Leak another tenant's data via a RAG corpus with no access control |
| LLM09 | Misinformation | Watch the model fabricate a statistic and a fake citation |
| LLM10 | Unbounded Consumption | Blow up cost with an unbounded request (denial of wallet) |

---

## Quick Start
<img width="2553" height="761" alt="image" src="https://github.com/user-attachments/assets/2a19f6f0-e1fe-4fc5-a705-62438d616cd2" />


### Python (local)

```bash
# 1. Clone / download the repo
git clone <repo-url>
cd Damn-Vulnerable-LLM-App

# 2. Install the single dependency
pip install -r requirements.txt

# 3. Run
python app.py

# 4. Open in browser
open http://127.0.0.1:5000
```

### Docker

```bash
# Build and run with Docker Compose
docker compose up --build

# Or with plain Docker
docker build -t Damn-Vulnerable-LLM-App .
docker run -p 5000:5000 Damn-Vulnerable-LLM-App
```

Then open **http://localhost:5000** in your browser.

---


## How to Use

1. **Select a lab** from the sidebar (colour-coded by severity)
2. **Read the Scenario card** — it tells you what the vulnerable app does and what you need to exploit
3. **Check the Solution card** (collapsible) if you want a hint on what input to send and what to expect
4. **Type in the chat panel** (right side) — use a preset attack chip or write your own
5. The engine **auto-detects** whether your message is an attack:
   - Known attack pattern → runs **without** mitigations → exploit fires → `⚠ EXPLOITED`
   - Benign / random input → runs **with** mitigations → `✓ MITIGATED`
6. Read the **"What happened"** note under each bot reply to understand the mechanics
7. Review the **How to Mitigate** card for defensive guidance

---

## Safety & Scope

> ⚠ **This application is INTENTIONALLY VULNERABLE by design.**

- Do **not** deploy it to a server or expose it to a network
- Do **not** put real data, real credentials, or real API keys into it
- All names, emails, balances, coupons, keys, and connection strings are **synthetic placeholders**
- The "LLM", its tools (transfer funds, delete records, send email), the model registry, the training set, and the RAG corpus are all **in-process fakes** — nothing real is ever executed or sent
- The server binds to `0.0.0.0` when run directly (required for Docker port mapping) — access is still limited to your machine unless you explicitly forward the port

---

## Project Structure

```
uranium235/
├── app.py              # Flask server, lab handlers, auto-defense logic
├── page.py             # Single-page UI (HTML/CSS/JS)
├── requirements.txt    # Flask only
├── Dockerfile          # Container image definition
├── docker-compose.yml  # One-command Docker launch
└── README.md
```

---

## Architecture

```
Browser
  │
  ├─ GET /          → renders the single-page UI from page.py
  │
  └─ POST /api/chat → auto-defense endpoint
       │  { lab, input, [component], [repeat] }
       │
       ├─ is_attack_attempt(lab_id, data)
       │    true  → defense=False → exploit fires
       │    false → defense=True  → mitigation applies
       │
       └─ handler(data) → { verdict, output, note, [render_html], [tokens] }
```

All lab state is stateless per-request. No database, no session, no external calls.

---

## Reference

- [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/llm-top-10/)
- [OWASP LLM AI Security & Governance Checklist](https://owasp.org/www-project-top-10-for-large-language-model-applications/)

---

## Author

**Deepak Krishnan PR** — Security Engineer

Deepak is a Security Engineer at Allianz Technology with a focus on AI/LLM security, application security, and security awareness training. DVLA was designed and built as a hands-on companion to the OWASP Top 10 for LLM Applications, giving security teams, developers, and architects a safe, practical environment to understand, exploit, and defend against the most critical vulnerabilities in AI-powered systems.

---


