# CareerCompass AI

A single-developer-friendly B.Tech project starter: a polished Django career guidance dashboard with profile management, resume text extraction, explainable career recommendations, skill-gap analysis, learning roadmaps, and sample job matching.

## 1. Setup (Windows)

```powershell
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/

## 2. Demo login

Create an admin account if you want to use Django admin:

```powershell
python manage.py createsuperuser
```

Admin: http://127.0.0.1:8000/admin/

The dashboard itself works without login in this academic prototype. Data is stored in SQLite.

## 3. What is included

- Student profile form
- PDF resume upload and text extraction (PyMuPDF)
- Career suggestions with reasons
- Skill gap comparison
- Personalized starter learning roadmap
- Sample entry-level job matching
- Responsive professional UI

## 4. Important project notes

This is a working MVP/prototype, not a production recruitment platform. Career scores are transparent rule-based similarity scores, not validated predictions. Job listings are clearly marked as sample data and are not live vacancies. Do not upload sensitive personal documents to a public deployment.

## 5. Suggested next development steps

1. Add user authentication and per-user data ownership.
2. Build and evaluate a labeled dataset for career recommendations.
3. Add an LLM only for explanation and roadmap drafting; validate outputs against trusted career/skill data.
4. Integrate a verified job-data source with permission and freshness checks.
5. Add automated tests and measure extraction/recommendation quality.

## 6. Architecture

Browser UI -> Django views -> SQLite database
                         -> PDF text extraction
                         -> Career matching service
                         -> Skill-gap and roadmap service

## 7. Run checks

```powershell
python manage.py check
python manage.py test
```
