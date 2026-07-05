---
title: ATS Resume API
emoji: 🚀
colorFrom: blue
colorTo: green
sdk: docker
pinned: false
---

# AI Resume ATS Scorer

An AI-powered Resume Analysis and ATS Scoring platform that leverages Natural Language Processing (NLP), a fine-tuned Sentence Transformer (BERT-family), semantic similarity, and Large Language Models (LLMs) to evaluate resumes against job descriptions and generate actionable recommendations.

---

## Live Demo

### Frontend

https://huggingface.co/spaces/Maaz2002/ats-resume-ui

### Backend API

https://huggingface.co/spaces/Maaz2002/ats-resume-api

### GitHub Repository

https://github.com/SyedMaaz786/ai-resume-ats

---

# Features

## Resume Parsing

- Upload PDF, DOC, and DOCX resumes
- Automatic text extraction
- Resume preprocessing
- Metadata extraction

---

## ATS Resume Analysis

- ATS Compatibility Score
- Resume Formatting Analysis
- Keyword Matching
- Semantic Resume Matching
- Skill Validation
- Resume Content Evaluation
- Resume Improvement Suggestions

---

## NLP Pipeline

- Resume Parsing
- Text Cleaning
- Skill Extraction
- Sentence Embedding Generation
- Semantic Similarity
- Resume–Job Description Matching
- ATS Score Generation

---

## Fine-Tuned Semantic Matching Model

The project includes a custom fine-tuned Sentence Transformer model based on **all-mpnet-base-v2** to improve semantic similarity between resumes and job descriptions.

### Fine-Tuning Pipeline

- Custom Resume–Job Description Dataset
- Sentence Transformers
- Cosine Similarity Loss
- 10 Epoch Training
- Validation-Based Model Selection
- Exported Fine-Tuned Model

---

## LLM Integration

Groq Llama 3 is used to generate:

- Resume improvement suggestions
- ATS optimization recommendations
- Personalized resume feedback

---

## Authentication

- Email Authentication
- Google OAuth
- JWT Authentication
- Resume Analysis History
- User Dashboard

---

## Report Generation

- Download ATS Report as PDF
- Category-wise Score Breakdown
- Resume Feedback Summary

---

# System Architecture

```
                Resume + Job Description
                           │
                           ▼
                  Resume Text Extraction
                           │
                           ▼
                    Text Preprocessing
                           │
                           ▼
                    Skill Extraction
                           │
                           ▼
          Fine-Tuned Sentence Transformer
                (all-mpnet-base-v2)
                           │
                           ▼
                  Semantic Similarity
                           │
                           ▼
                  ATS Score Generation
                           │
                           ▼
              Groq Llama 3 Recommendation Engine
                           │
                           ▼
                  Streamlit Dashboard
```

---

# Tech Stack

## Frontend

- Streamlit

## Backend

- FastAPI

## AI / Machine Learning

- Natural Language Processing (NLP)
- Sentence Transformers
- Fine-Tuned Sentence Transformer (all-mpnet-base-v2)
- Semantic Similarity
- Large Language Models (LLMs)
- Groq Llama 3

## Libraries

- PyTorch
- Transformers
- Sentence Transformers
- spaCy
- Scikit-learn
- Pandas
- NumPy
- WeasyPrint
- Jinja2

## Database

- Supabase

## Authentication

- Email Authentication
- Google OAuth

## Deployment

- Hugging Face Spaces
- Docker

---

# Project Structure

```
AI_RESUME_ATS/

│
├── backend/
│   ├── api/
│   ├── auth/
│   ├── models/
│   ├── services/
│   ├── utils/
│   └── main.py
│
├── frontend/
│   ├── components/
│   ├── services/
│   ├── views/
│   └── streamlit_app.py
│
├── jupyter notebooks/
│   ├── Data Preparation
│   ├── Exploratory Data Analysis
│   ├── Sentence Embeddings
│   ├── Fine-Tuning
│   └── Model Evaluation
│
├── Dockerfile
├── requirements.txt
└── README.md
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/SyedMaaz786/ai-resume-ats

cd ai-resume-ats
```

---

## Install Dependencies

```bash
pip install -r requirements.txt

python -m spacy download en_core_web_md
```

---

## Configure Environment Variables

Create a `.env` file.

```env
SUPABASE_URL=

SUPABASE_KEY=

SUPABASE_ANON_KEY=

SUPABASE_JWT_SECRET=

GROQ_API_KEY=
```

Configure frontend secrets:

```
frontend/.streamlit/secrets.toml
```

---

## Run Backend

```bash
uvicorn backend.main:app --reload
```

Backend:

```
http://localhost:8000
```

---

## Run Frontend

```bash
streamlit run frontend/streamlit_app.py
```

Frontend:

```
http://localhost:8501
```

---

# Current Capabilities

- Resume Parsing
- ATS Score Generation
- Resume Formatting Analysis
- Resume–Job Description Semantic Matching
- Fine-Tuned Sentence Transformer
- NLP-Based Skill Extraction
- LLM-Based Resume Recommendations
- Authentication
- Resume History
- PDF Report Generation

---

# Model Development

The project includes a complete experimentation pipeline consisting of:

- Exploratory Data Analysis (EDA)
- Dataset Preparation
- Sentence Embedding Generation
- Fine-Tuning a Sentence Transformer
- Model Validation
- Model Export
- Backend Integration

---

# Technologies Used

## AI / ML

- Machine Learning
- Natural Language Processing
- Large Language Models (LLMs)
- Sentence Transformers
- Fine-Tuned BERT-Based Semantic Model
- Semantic Similarity

## Frameworks

- FastAPI
- Streamlit

## Libraries

- PyTorch
- Transformers
- Sentence Transformers
- spaCy
- Scikit-learn
- Pandas
- NumPy
- WeasyPrint

## Database

- Supabase

## Deployment

- Docker
- Hugging Face Spaces

---

# Future Enhancements

- Multi-language Resume Support
- AI Resume Rewriting
- Resume Keyword Optimization
- Interview Question Generation
- Recruiter Dashboard
- Resume Version Tracking
- AI Career Assistant

---

# Author

**Syed Maaz**

GitHub: https://github.com/SyedMaaz786
