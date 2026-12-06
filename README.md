
# EduSphere

### An AI-Powered Teaching Workspace for Modern Educators

EduSphere is an AI-powered teaching and classroom management application built with Python and Streamlit. It is designed to help teachers, lecturers, tutors, and educators manage their daily academic activities through one organised platform.

EduSphere combines essential classroom management tools with AI-powered features to simplify teaching tasks, improve productivity, and support better classroom organisation.

---

## Project Overview

Managing a classroom involves several responsibilities, including student records, attendance, assessments, assignments, lesson planning, and academic progress.

EduSphere brings these activities together in one application. It also integrates AI capabilities to help educators generate teaching materials and interact with their classroom information.

## Key Features

### 1. Student Records
- Add and manage student records.
- Import student information using CSV files.
- Maintain organised student information.
- Manage student academic marks.

### 2. Daily Attendance
- Mark students as Present, Absent, or Leave.
- Record attendance by date.
- Update attendance records.
- View attendance summaries.

### 3. AI Quiz Maker
- Generate multiple-choice quizzes using AI.
- Create questions with four answer options.
- Review correct answers.
- Record quiz attempts.
- Export quizzes as PDF.

### 4. AI Assignment Maker
- Generate assignments using AI.
- Prepare homework and classroom questions.
- Create educational tasks and worksheets.
- Export assignments.

### 5. Class Notes
- Upload PDF and text-based study materials.
- Process teaching documents.
- Ask questions about uploaded notes.
- Retrieve relevant information using semantic search.

### 6. Teacher Help Desk
- Interact with an AI-powered teaching assistant.
- Ask questions in natural language.
- Get assistance with classroom information.
- Access relevant student and academic information.

### 7. Class Progress
- Review student academic performance.
- View class performance summaries.
- Analyse academic results.
- Monitor classroom progress.

### 8. Lesson Planner
- Generate structured lesson plans using AI.
- Prepare learning objectives.
- Organise classroom activities.
- Create lesson preparation material.

### 9. Student Report Cards
- Generate individual student reports.
- Review academic performance.
- Include attendance information.
- Export student reports as PDF.

---

## Technology Stack

EduSphere uses the following technologies:

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| SQLite | Database management |
| Groq API | AI model integration |
| LangChain | AI application framework |
| Hugging Face | Text embeddings |
| FAISS | Vector search and retrieval |
| Pandas | Data processing |
| PyPDF | PDF text extraction |
| ReportLab | PDF generation |

---

## Project Structure

```text
EduSphere/
│
├── Home.py
├── config.py
├── database.py
├── ui.py
├── llm.py
│
├── student_service.py
├── attendance_service.py
├── quiz_service.py
├── quiz_attempt_service.py
├── assignment_service.py
├── notes_service.py
├── agent_service.py
├── pdf_service.py
├── sample_data.py
│
├── pages/
│   ├── 1_Student_Records.py
│   ├── 2_Daily_Attendance.py
│   ├── 3_Quiz_Maker.py
│   ├── 4_Assignment_Maker.py
│   ├── 5_Class_Notes.py
│   ├── 6_Teacher_Help_Desk.py
│   ├── 7_Class_Progress.py
│   ├── 8_Lesson_Planner.py
│   └── 9_Student_Report_Cards.py
│
├── data/
│   ├── school.db
│   ├── sample_students.csv
│   ├── notes/
│   ├── sample_notes/
│   └── vector_store/
│
├── tests/
├── .streamlit/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Installation and Setup

Follow these steps to run EduSphere on your local machine.

### Step 1: Clone the Repository

```bash
git clone https://github.com/muhammad-musab03/EduSphere.git
```

Navigate to the project directory:

```bash
cd EduSphere
```

### Step 2: Create a Virtual Environment

For Windows:

```bash
python -m venv .venv
```

Activate the environment:

```bash
.venv\Scripts\activate
```

For macOS and Linux:

```bash
python3 -m venv .venv
```

```bash
source .venv/bin/activate
```

### Step 3: Install Dependencies

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install the required packages:

```bash
pip install -r requirements.txt
```

---

## Groq API Configuration

EduSphere uses the Groq API to provide AI-powered features such as quiz generation, assignment creation, lesson planning, and AI assistance.

### Step 1: Get a Groq API Key

Visit the official Groq Console:

https://console.groq.com/keys

Sign in and generate your API key.

### Step 2: Create a .env File

Create a file named `.env` in the main project directory.

You can copy the example file:

Windows:

```powershell
Copy-Item .env.example .env
```

macOS / Linux:

```bash
cp .env.example .env
```

### Step 3: Add Your API Key

Open `.env` and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
CHAT_MODEL=openai/gpt-oss-20b
TEMPERATURE=0.4
```

Replace `your_groq_api_key_here` with your actual API key.

Keep your API key private. Never upload your `.env` file to GitHub.

---

## Run EduSphere

After installing the dependencies and configuring your API key, run:

```bash
streamlit run Home.py
```

The application will start locally.

Open your browser and visit:

```text
http://localhost:8501
```

To stop the application, press:

```text
Ctrl + C
```

---

## How to Use

1. Start EduSphere from the Home page.
2. Load sample class data to explore the application.
3. Manage students through Student Records.
4. Record daily attendance.
5. Generate quizzes using Quiz Maker.
6. Prepare assignments using Assignment Maker.
7. Upload teaching materials in Class Notes.
8. Ask questions through Teacher Help Desk.
9. Monitor academic performance in Class Progress.
10. Generate lesson plans.
11. Prepare individual student report cards.

---

## Sample Data

EduSphere includes sample student information and sample teaching notes for demonstration.

Use the **Load sample class data** option on the Home page to explore the application.

The sample CSV file is available at:

```text
data/sample_students.csv
```

Use the same column structure when importing student records.

---

## Testing

The project includes automated tests for selected application services and quiz response validation.

Run the tests using:

```bash
python -m unittest discover -s tests -v
```

---

## Data Storage

EduSphere uses SQLite and local file storage.

- `data/school.db` – Classroom database.
- `data/notes/` – Uploaded teaching notes.
- `data/sample_notes/` – Sample teaching materials.
- `data/vector_store/` – FAISS vector index.
- `data/sample_students.csv` – Sample student records.

Keep regular backups of important data.

---

## Troubleshooting

### 1. Streamlit Command Not Found

Install the project dependencies:

```bash
pip install -r requirements.txt
```

Alternatively, run:

```bash
python -m streamlit run Home.py
```

### 2. Groq API Key Error

Check the following:

- Your `.env` file exists in the project root.
- Your Groq API key is valid.
- The API key is correctly configured.
- Restart the application after updating the key.

### 3. AI Features Not Working

Check your internet connection, API key, account limits, and model availability.

### 4. Class Notes Loading Issues

The embedding model may need to download the first time it is used. Allow the download to complete.

---

## Security and Privacy

- Never upload API keys or passwords to GitHub.
- Do not publish private student information.
- Keep your `.env` file private.
- Use sample or anonymised data for demonstrations.
- Review institutional privacy requirements before using real student records.

---

## Current Project Scope

EduSphere is currently designed as a local classroom management and AI-assisted teaching application.

It uses SQLite and local file storage. A complete multi-school account system, authentication, and role-based access management are not currently included.

AI-generated content should always be reviewed by educators before being shared with students.

---

## Future Improvements

Potential future enhancements include:

- Teacher authentication and login.
- Multiple classroom and school workspaces.
- Role-based access management.
- Cloud database integration.
- Cloud-based file storage.
- Advanced academic analytics.
- Additional report export formats.
- OCR support for scanned PDF documents.

---

## Author

**Muhammad Musab**

GitHub Profile:  
https://github.com/muhammad-musab03

GitHub Repository:  
https://github.com/muhammad-musab03/EduSphere

---

## License

No open-source license has currently been specified.

All rights are reserved by the project owner unless a license is added to this repository.
