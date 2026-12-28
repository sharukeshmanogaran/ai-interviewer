# AI Interviewer — Product Requirements Document

**Author:** Sharukesh M  
**Project Type:** Final-Year Engineering Project  
**Tech Stack:** Python, Groq API, Beyond Presence API, Streamlit

---

## 1. What I’m Building & Why
Preparing for technical interviews is stressful, especially when you don't have anyone available to conduct a realistic mock session based on your actual resume. Generic question banks don't feel like a real interview because they ignore the projects and skills you’ve actually worked on.

**AI Interviewer** solves this by letting a candidate upload their resume, pick the role they’re applying for, and practice in either a **text chat** or a **live video avatar** session. At the end, it reads the entire conversation and gives a clear, honest score card with feedback they can actually use to improve.

---

## 2. How It Works (User Flow)
The app follows a simple six-step flow from start to finish:

1. **Enter Name** – The user types in their name to personalize the session.
2. **Choose Role** – The user enters the job title they’re preparing for (e.g., *Java Developer*, *Cybersecurity Analyst*, *Backend Engineer*).
3. **Upload Resume (PDF)** – The user uploads their current resume.
4. **AI Reads It** – The app pulls the text out of the PDF and sends it to the **Groq** LLM, which summarizes their background and prepares tailored questions based on their skills and projects.
5. **Pick Interview Mode** – The user chooses between:
   * **Text Interview:** A back-and-forth chatbot session where the AI asks one question at a time and follows up on their answers.
   * **Video Interview:** A more realistic session powered by the **Beyond Presence** AI avatar API.
6. **Score Card** – Once the session ends, both modes feed the transcript back into Groq to generate a final score card covering overall performance, technical depth, communication, strengths, and things to work on.

---

## 3. Core Features (Must-Haves)

### Setup & Resume Reading
* Simple form for **Name**, **Target Role**, and **PDF upload**.
* Basic safety checks on the uploaded file (accept `.pdf` only, cap file size at 5 MB, and show a friendly error if the PDF is blank or scanned as an image).
* Clean text extraction using `pypdf` before passing anything to the LLM.

### Text Interview (Chatbot Mode)
* Keeps track of the full conversation during the session so follow-up questions feel natural.
* Asks one question at a time instead of dumping a huge list at once.
* Includes an **End Interview** button whenever the user is ready for their score.

### Video Interview (Avatar Mode)
* Connects to the **Beyond Presence** API using the candidate’s name, role, and resume summary as context.
* If the video API hits a quota limit or has a network hiccup during a demo, the app should clearly notify the user and let them switch to **Text Interview** without losing their uploaded resume.

### Final Score Card
* Uses Groq to return a structured JSON evaluation so the UI stays clean and consistent every time:
  * Overall Score (out of 100)
  * Technical Skills (out of 10)
  * Communication (out of 10)
  * Role Fit (out of 10)
  * 3 specific strengths
  * 3 practical areas to improve
* Option to download the score card as a text or markdown summary.

---

## 4. Security & Good Practices
Because I’m also building skills in cybersecurity, I want this project to follow basic secure coding habits right from the start:
* **No hardcoded API keys:** Keep `GROQ_API_KEY` and `BEYOND_PRESENCE_API_KEY` inside a `.env` file and make sure `.gitignore` blocks it from ever being pushed to GitHub.
* **Input & file validation:** Verify the uploaded file is actually a PDF and stay within the 5 MB limit before parsing.
* **Prompt-injection protection:** Wrap the extracted resume text inside clear delimiters when sending it to Groq so any weird instructions written inside a PDF can’t override the interviewer’s behavior.

---

## 5. Project Structure
```text
ai-interviewer/
├── .env                    # Secret API keys (never commit)
├── .gitignore              # Ignores .env, venv/, __pycache__/
├── PRD.md                  # This document
├── requirements.txt        # Python packages
├── app.py                  # Main UI & flow logic
└── services/
    ├── pdf_parser.py       # PDF checks and text extraction
    ├── groq_service.py     # Resume reading, chat loop, and scoring
    └── avatar_service.py   # Beyond Presence API integration