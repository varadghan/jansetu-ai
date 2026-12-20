# JanSetu AI

### Multilingual AI-Powered Government Welfare Scheme Discovery and Eligibility Assistant

## Overview

JanSetu AI is a social-impact hackathon project designed to help
citizens discover government welfare schemes, understand preliminary
eligibility conditions, prepare required documents and access official
government portals.

The initial prototype focuses on Maharashtra.

## Features

- Government scheme discovery and search
- Database of 15 curated government schemes
- Rule-based preliminary eligibility recommendations
- Gemini AI chatbot with keyword-based RAG
- English, Hindi and Marathi support
- Voice input and text-to-speech
- Required document checklists
- Branded PDF checklist downloads
- Browser-local saved schemes dashboard
- Responsive and accessible interface

## Technology Stack

- Python
- FastAPI
- Streamlit (original prototype)
- Google Gemini API
- HTML, CSS and JavaScript
- JSON database
- gTTS
- ReportLab
- Git and GitHub

## System Architecture

Frontend → FastAPI → Python Backend
                     ├── Gemini AI
                     ├── RAG Retrieval
                     ├── Eligibility Engine
                     ├── JSON Database
                     ├── Speech-to-Text
                     └── PDF Generation

## Installation

Clone the repository and open the project folder.

Create and activate a Python virtual environment:

```cmd
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

Create a local `.env` file containing your own Gemini API key
and supported Gemini model:

```text
GEMINI_API_KEY=your_own_api_key
GEMINI_MODEL=your_supported_model
```

Never commit the `.env` file.

## Run the Application

```cmd
python -m uvicorn api:app --host 127.0.0.1 --port 8002
```

Open http://127.0.0.1:8002 in your browser.

API documentation:
http://127.0.0.1:8002/docs

## Team

- Varad Ghan — Backend Development, AI and System Integration
- Sukruti — Product Design, UI/UX and Visual Identity

## Limitations

The application provides preliminary guidance, not official
eligibility decisions. Scheme conditions require ongoing
verification against government sources.

Some database content remains in English. Saved schemes are
stored locally in the browser. AI and audio services require
internet access.

JanSetu AI is an independent student project and is not an
official government service.

## Future Scope

- Expansion across India
- More government schemes
- Complete regional language localization
- Secure user accounts and synchronized bookmarks
- Regular verified scheme updates