<div align="center">
  <h1>🧭 HireLens</h1>
  <p><strong>Intelligent Talent & Recruitment Platform</strong></p>

  [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
  [![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
  [![Python 3.8+](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
</div>

<hr>

Welcome to **HireLens**! A beautifully designed, simple, and clean Streamlit application that streamlines your recruitment tracking and talent management.

## ✨ Features

- **📊 Interactive Dashboard:** Track recruitment metrics with beautiful visualizations.
- **☁️ Google API Integration:** Seamless connectivity for data management.
- **🧑‍💼 Talent & Candidate Views:** Dedicated interfaces for both HR managers and candidates.
- **🔒 Secure Authentication:** Role-based login and access control.

---

## Deploy a demo on Streamlit Community Cloud

[Create a Streamlit app](https://share.streamlit.io/deploy?repository=sanchitishere%2FAI_Driven_Smart_Hiring_Platform_with_Candidate_Matching_Copilot&branch=main&mainModule=main.py)

1. Sign in with GitHub and select `sanchitishere/AI_Driven_Smart_Hiring_Platform_with_Candidate_Matching_Copilot`, branch `main`, entry point `main.py`.
2. In Advanced settings select Python 3.12. Paste the contents of [.streamlit/secrets.toml.example](.streamlit/secrets.toml.example) into **Secrets**.
3. Set different random passwords for the two roles. Add a [Groq API key](https://console.groq.com/keys) from your free account. Keep keys and passwords out of Git. Check [Groq limits](https://console.groq.com/docs/rate-limits) before sharing the demo.
4. Deploy and open the assigned URL. Sign in as `admin` with the admin password or `Riya Sharma` with the candidate password. Try Company FAQ with a fictional question to verify Groq. An empty password disables that role.

Use fictional data only. Anyone with the shared candidate password can enter any candidate name. Session data resets when the session ends. Groq receives prompts and relevant inputs, including text extracted from resumes. This is a demo with no individual identity verification.

## Run locally

Use Python 3.12 and a virtual environment.

```bash
git clone https://github.com/sanchitishere/AI_Driven_Smart_Hiring_Platform_with_Candidate_Matching_Copilot.git
cd AI_Driven_Smart_Hiring_Platform_with_Candidate_Matching_Copilot
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```

Edit the ignored secrets file before starting. Set both passwords. For local inference set `AI_PROVIDER = "ollama"`, start Ollama and run `ollama pull llama3.2`. For Groq use the cloud settings above. Environment variables override matching secrets. Omitting AI_PROVIDER selects Groq when a key exists and Ollama otherwise. Provider errors never switch providers.

```bash
streamlit run main.py
python -m unittest discover -s tests
```

## Optional local Gmail and Calendar access

Enable Gmail and Google Calendar APIs in Google Cloud. Create a Desktop OAuth client and place its downloaded file at `credentials.json` in the project root. On first use, authorize in the local browser. Keep both that file and the generated `token.json` private. This desktop OAuth flow requires a local browser and is unsuitable for Community Cloud.
