# AI Resume Parser

A Python-based tool that extracts text from resumes and job descriptions (PDF or Word), then uses a Large Language Model (via Groq) to compute a **match score** between a candidate's resume and a job description — based on skills, experience, and projects.

## Features

- 📄 Extracts text from both **PDF** (`.pdf`) and **Word** (`.doc`, `.docx`) files
- 🤖 Uses **Groq's LLM API** (`llama-3.3-70b-versatile`) to analyze and compare resume content against a job description
- 🎯 Returns a structured **match score (0–100)** based on skills, experience, and project alignment
- 🔐 Loads API credentials securely via environment variables (`.env`)

## Tech Stack

| Component | Library |
|---|---|
| PDF parsing | [`pypdf`](https://pypi.org/project/pypdf/) |
| Word parsing | [`python-docx`](https://pypi.org/project/python-docx/) |
| LLM inference | [`groq`](https://pypi.org/project/groq/) |
| Environment config | [`python-dotenv`](https://pypi.org/project/python-dotenv/) |
| Data validation | [`pydantic`](https://pypi.org/project/pydantic/) |

## Project Structure

```
AI_Resume_Parser/
├── extracter.py       # Extracts text from PDF / Word documents
├── main.py             # Entry point: takes resume + JD, gets match score from LLM
├── requirements.txt    # Python dependencies
├── .env                # Stores GROQ_API_KEY (not committed to git)
└── README.md
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/Amansaxena16/AI_Resume_Parser.git
cd AI_Resume_Parser
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate      # On Linux/macOS
.venv\Scripts\activate         # On Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your Groq API key

Create a `.env` file in the project root:

```
groq_api_key=your_groq_api_key_here
```

You can get a free API key from [console.groq.com](https://console.groq.com).

## Usage

Run the main script:

```bash
python main.py
```

You'll be prompted to enter two file paths:

```
Enter your Candidate Resume file path: /path/to/resume.pdf
Enter your JD file path: /path/to/job_description.docx
```

The script will:
1. Extract text from both files
2. Send the extracted content to the LLM for comparison
3. Print a match score based on skills, experience, and projects

### Example output

```json
{
  "match_score": 78
}
```

## How It Works

1. **Text Extraction** (`extracter.py`)
   - Detects file type by extension (`.pdf` vs `.doc`/`.docx`)
   - Extracts and returns raw text content from the document

2. **LLM Matching** (`main.py`)
   - Sends the resume text and JD text to Groq's LLM in a single prompt
   - Requests a structured JSON response (`{"match_score": <int>}`)
   - Parses and displays the result

## Roadmap / Ideas for Improvement

- [ ] Support `.xlsx` and plain text file inputs
- [ ] Return a detailed breakdown (matched skills, missing skills, experience gap) instead of just a score
- [ ] Add a simple web UI (Streamlit/Flask) instead of CLI prompts
- [ ] Batch mode: match one JD against multiple resumes
- [ ] Cache/store results in a database for later review

## License

This project is for personal/educational use. Add a license of your choice (MIT, Apache 2.0, etc.) if you plan to open-source it publicly.