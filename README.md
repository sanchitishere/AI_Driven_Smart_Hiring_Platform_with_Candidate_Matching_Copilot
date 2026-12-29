# 🧭 HireLens

**[Open the live app](https://sanchitishere-ai-driven-smart-hiring-platform-with--main-lg6w3t.streamlit.app/)** · [Deploy your own copy](#deploy-on-streamlit-community-cloud) · [Run locally](#run-locally) · [MIT license](LICENSE)

HireLens is a Streamlit app for exploring a hiring workflow from job description to interview. Recruiters can compare resumes against a role, track candidates through the pipeline, and generate interview questions. Candidates can check their application status and practice an interview.

The hosted demo requires a password from the app owner. To explore independently, run your own copy with the included sample data.

## Explore the app

| Workspace | What you can do |
| --- | --- |
| Recruitment | Draft and analyze job descriptions, screen resumes, compare candidate rankings, and track open roles. |
| Interviews and outreach | Generate questions by role, difficulty, and category. Draft outreach and plan interviews. |
| Talent management | Review skill gaps, engagement, attrition, and onboarding progress. |
| Candidate portal | View a sample application, practice an AI interview, and ask questions about company policies. |

**Try the interview generator.** Sign in as `admin`, open **Interview Questions**, select **Data Scientist**, **Medium**, and **Technical**, then click **Generate Questions**. This checks the AI connection without uploading a resume.

> [!IMPORTANT]
> Use fictional data only. The candidate portal uses a shared password, so anyone with that password can enter another candidate’s name. Session changes reset when the session ends. When you use Groq, prompts can include resume text and records from the current session. Review AI output before relying on it.

## Deploy on Streamlit Community Cloud

1. Fork this repository and sign in to [Streamlit Community Cloud](https://share.streamlit.io/) with GitHub.
2. Create an app from your fork. Select the `main` branch, `main.py` as the entry point, and Python 3.12 in **Advanced settings**.
3. Copy the [secrets template](.streamlit/secrets.toml.example) into **Secrets**. Fill in the passwords and a [Groq API key](https://console.groq.com/keys). Keep each setting on its own line at the top level of the TOML file.
4. Click **Deploy**. Open the assigned URL and try the interview generator above.

| Setting | Value |
| --- | --- |
| `admin_password` | A unique password for the username `admin`. |
| `candidate_password` | A separate password for sample candidates such as `Riya Sharma`. Leave blank to disable candidate access. |
| `AI_PROVIDER` | `"groq"` for the hosted app. |
| `GROQ_API_KEY` | Your private API key. Keep it out of Git and screenshots. |
| `GROQ_MODEL` | Set explicitly to `"openai/gpt-oss-20b"`, the model tested on the live demo. |

### Troubleshooting

- **Sign-in fails** — Check the matching password in **App settings → Secrets**. A blank or missing password disables that role.
- **The hosted app reports an Ollama error** — Set `AI_PROVIDER = "groq"` and check that `GROQ_API_KEY` is present. Save the settings and reboot the app.
- **Groq requests fail** — Check that `GROQ_MODEL` is set explicitly. Older configurations and the code fallback use a [retired model](https://console.groq.com/docs/deprecations). Check [Groq usage limits](https://console.groq.com/docs/rate-limits) if requests are throttled.

## Run locally

Use Python 3.12. In a macOS or Linux terminal, run the following commands.

```bash
git clone https://github.com/sanchitishere/AI_Driven_Smart_Hiring_Platform_with_Candidate_Matching_Copilot.git
cd AI_Driven_Smart_Hiring_Platform_with_Candidate_Matching_Copilot
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```

Edit the ignored `.streamlit/secrets.toml` file. Set a password for each role you want to enable and choose one provider.

- **Groq** — Use the settings in the table above.
- **Ollama** — Install and start [Ollama](https://ollama.com/), run `ollama pull llama3.2`, and set `AI_PROVIDER = "ollama"`. You can leave the Groq key blank.

Environment variables override matching secrets. If you omit `AI_PROVIDER`, HireLens selects Groq when a key is present and Ollama otherwise. It never switches providers after a failed request.

Run the tests and launch the app.

```bash
python -m unittest discover -s tests
streamlit run main.py
```

### Optional Gmail and Google Calendar integration

For local use, enable the Gmail and Google Calendar APIs in Google Cloud. Create a Desktop OAuth client and save its downloaded credentials as `credentials.json` in the project root. Authorize access in your browser on first use. Keep that file and the generated `token.json` private. The desktop OAuth flow requires a local browser and is unsuitable for Community Cloud.
