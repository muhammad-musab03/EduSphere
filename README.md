# EduSphere

**A simple, modern teaching workspace for educators everywhere.**

EduSphere brings everyday classroom tasks into one Streamlit application. It is designed for school teachers, tutors, lecturers, professors and independent educators. The interface keeps routine work straightforward while optional AI tools help prepare teaching material.

## Features

| Area | What you can do |
|---|---|
| Student Records | Add students, import a class list from CSV, view records and enter subject marks. |
| Daily Attendance | Mark Present, Absent or Leave, update a register and review attendance summaries. |
| Quiz Maker | Generate multiple-choice quizzes, review answers, record attempts and export student copies or answer keys as PDF. |
| Assignment Maker | Prepare homework, worksheets, essays and projects; export as PDF or Markdown. |
| Class Notes | Upload PDF, TXT or Markdown resources and ask questions based on those notes. |
| Teacher Help Desk | Ask questions about saved class records and teaching notes in everyday language. |
| Class Progress | Review class averages, subject performance and attendance patterns. |
| Lesson Planner | Create structured lesson plans with objectives, timings, activities and homework. |
| Student Report Cards | Export an individual student report with marks and attendance as PDF. |

Core student, attendance and marks workflows work without an AI key. AI features are optional and require administrator setup.

## Quick start

1. Install Python 3.10 or newer.
2. Create and activate a virtual environment.
3. Install dependencies: `pip install -r requirements.txt`
4. Start the app: `streamlit run Home.py`
5. Open the local URL displayed by Streamlit.

## Enable AI features

The application uses Groq for text generation and a local sentence-transformer model for semantic search over uploaded class notes.

For local development, copy `.env.example` to `.env` and set your private key. For Streamlit Community Cloud, add the values under **App → Settings → Secrets**:

```toml
GROQ_API_KEY = "your_private_api_key"
CHAT_MODEL = "openai/gpt-oss-20b"
```

Never commit `.env`, API keys or `.streamlit/secrets.toml` to a public repository. The model name and API configuration are administrator settings and are not shown in the teacher-facing interface.

## Data and deployment

- SQLite data is stored in `data/school.db`.
- Uploaded teaching material is stored in `data/notes/`.
- The local FAISS search index is stored in `data/vector_store/`.
- Back up the database and notes before updating or redeploying.
- Ephemeral hosting environments may reset local files. Use persistent storage or a managed database/storage service for a public production deployment with multiple users.
- This version is a single-workspace application. It does not yet provide separate accounts, roles, or isolated databases for multiple schools or customers. Add authentication and tenant-level data separation before selling it as a hosted multi-customer service.

## Sample data

Use **Load sample class data** on the Home page to explore the workflows. Sample rows are added only when their roll numbers do not already exist.

## Troubleshooting

- If AI tools are unavailable, confirm the API key is configured in the hosting platform's Secrets settings.
- If PDF notes contain only scanned images, OCR is required before their text can be searched.
- If the app is redeployed, verify that the database and notes are backed up or stored on persistent storage.
- Check the hosting platform's application logs for technical details. User-facing pages show a short, readable error message instead of a traceback.

## Project status

Python syntax and basic local database/service checks should be run before each release. A successful syntax check does not replace a full browser test, deployment test or live AI API test.
