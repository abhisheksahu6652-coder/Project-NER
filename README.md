# Project-NER

A small Flask web app where users can register, log in, and run **Named Entity Recognition (NER)** on any text. Entities such as people, places and organizations are found with [spaCy](https://spacy.io/) and shown in a table.

## Features

- User registration and login (passwords are stored as hashes, not plain text)
- NER page: paste a paragraph and get each entity with its category (for example `PERSON`, `ORG`, `GPE`)
- The profile and NER pages are available only after login

## Tech stack

Python, Flask, spaCy (`en_core_web_sm` model), HTML templates

## How to run

```bash
git clone https://github.com/abhisheksahu6652-coder/Project-NER.git
cd Project-NER

python -m venv venv
# Windows:      venv\Scripts\activate
# macOS/Linux:  source venv/bin/activate

pip install -r requirements.txt
python -m spacy download en_core_web_sm

python app.py
```

Then open http://127.0.0.1:5000 in your browser, register an account, log in, and open **NER**.

## Project structure

```
Project-NER/
├── app.py            # Flask routes (register, login, logout, NER)
├── api.py            # NER function using spaCy
├── db.py             # Simple JSON-file user storage
├── templates/        # HTML pages
└── requirements.txt
```

## Notes

- `users.json` is created automatically when the first user registers. It stays on your computer and is listed in `.gitignore`, so it is never uploaded.
- "Sentiment Analysis" and "Abuse Detection" on the profile page are placeholders and are not built yet.
- This is a learning project. For real users you would need a proper database, HTTPS and a fixed `SECRET_KEY` environment variable.
