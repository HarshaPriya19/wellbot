# WellnessBot

Flask app for wellness accounts: registration, login, profiles, and conversation storage. It can call a Rasa server at `RASA_BASE_URL`. This repository does not include the Rasa project or the Flask route packages (`auth`, `profile`, `conversation`, `admin`) that `app.py` imports, so `flask run` will not start from this tree alone.

## What is in the repo

- `app.py`, `config.py`, `extensions.py`, `models.py`
- `requirements.txt` (Flask, JWT, and Rasa pins)
- `wellbot_health_wellness_dataset.csv`
- Write-ups: the PDF and LaTeX files, plus `RASA_INSTALLATION.md`

## Setup

```bash
python -m venv .venv
```

Windows: `.venv\Scripts\activate`  
macOS or Linux: `source .venv/bin/activate`

```bash
pip install -r requirements.txt
copy .env.example .env
```

On macOS or Linux, use `cp .env.example .env`. Set `SECRET_KEY` and `JWT_SECRET_KEY` to long random strings before using the app anywhere but a local machine. Do not commit `.env`.

```bash
flask --app app:create_app create-db
python create_admin_user.py
flask --app app:create_app run --debug
```

`create_admin_user.py` asks for an email and password. It does not ship with a default account.

## License

MIT. See `LICENSE`.
