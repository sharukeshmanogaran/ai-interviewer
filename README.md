# AI Interviewer

A Streamlit mock interview app with resume-aware questions, text chat, Beyond Presence video avatars, and Groq-generated score cards.

## Setup

1. Create a virtual environment and install dependencies:
   ```powershell
   py -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. Open `.env` and add `GROQ_API_KEY` and `BEYOND_PRESENCE_API_KEY`.
3. Run:
   ```powershell
   streamlit run app.py
   ```

For video interviews, configure `BEYOND_PRESENCE_API_URL` and optionally `BEYOND_PRESENCE_AGENT_ID` for your Beyond Presence account.

## Accounts and Demo

Visitors can create an account with a name, email, and password, or sign in with that email and password. Passwords are stored as salted PBKDF2-HMAC hashes in a local SQLite database at `data/accounts.sqlite3`; plaintext passwords are never saved. Set `AUTH_DB_PATH` to choose another database file location.

Use **Try Demo** on the landing or login page to open the existing interview setup without creating an account. Demo users can exercise the same interview flow and service integrations as account users.

The default SQLite file is suitable for local development. For a deployed instance, point `AUTH_DB_PATH` at persistent storage (for example, a mounted Render disk); an ephemeral filesystem will lose account records when the instance is replaced.
**Live Demo:** https://ai-interviewer-by-sharks.streamlit.app