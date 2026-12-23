# Canfighter Healthcare 🩺

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=flat-square&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.0-092E20?style=flat-square&logo=django&logoColor=white)
![Gemini AI](https://img.shields.io/badge/Google_Gemini_API-AI_Support-4285F4?style=flat-square&logo=googlegemini&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=flat-square&logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

**Canfighter Healthcare** is a Django-based healthcare support web application designed to help cancer patients and caregivers manage health profiles, log daily symptoms, receive AI-assisted routine suggestions, maintain emergency contacts, and generate weekly PDF summaries.

---

## ✨ Key Features

- **User Authentication & Profile Setup** — Sign up, sign in, profile editing, and medical document upload support (`ProfileSetup`).
- **Daily Health Tracking** — Log daily health inputs, symptoms, and notes (`DailyHealthInput`).
- **AI-Assisted Daily Routine & Warnings** — Integrates with Google Gemini API to generate personalized daily routines and warnings (`DailyRoutinePlan`).
- **Weekly Reports & PDF Export** — Generates structured weekly summary views and downloadable PDF reports (`WeeklyReport`).
- **Emergency Contacts** — Manage quick-access emergency contacts (`EmergencyContacts`).
- **Responsive UI** — Styled HTML/CSS/JavaScript templates with dedicated pages for dashboard, doctor info, daily input, routine, emergency contacts, and reports.

---

## 🗂️ Project Structure

```text
Canfighter-healthcare/
├── Authantication_App/     # Django app (admin, apps, migrations)
├── mypractical/            # Project config (settings, urls, wsgi, asgi)
├── static/                 # CSS, JavaScript, and image assets
├── templates/              # HTML templates & registration views
├── manage.py               # Django management utility
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variable template
├── .gitignore              # Ignored files (db, media, secrets, cache)
└── LICENSE                 # MIT License
```

---

## ⚙️ Local Setup

### 1. Clone the repository
```bash
git clone https://github.com/Ravi-mali09/Canfighter-healthcare.git
cd Canfighter-healthcare
```

### 2. Create & activate a virtual environment
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
Copy `.env.example` to `.env` and fill in your own keys:
```env
DJANGO_SECRET_KEY=your-django-secret-key
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
GEMINI_API_KEY=your-google-gemini-api-key
```

### 5. Run migrations & start the server
```bash
python manage.py migrate
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser.

---

## 🔐 Security Notice

- Never commit `.env`, API keys, `db.sqlite3`, or uploaded user `media/` files to Git.
- Always configure `DJANGO_DEBUG=False` and proper `DJANGO_ALLOWED_HOSTS` before deploying to production.

---

## 👤 Author

**Ravi Mali** — BCA Graduate | Python & Django Developer  
[Portfolio](https://ravi-mali09.github.io/portfolio/) · [LinkedIn](https://www.linkedin.com/in/ravi-mali-b0572933a) · [GitHub](https://github.com/Ravi-mali09)

## 📄 License

This project is licensed under the [MIT License](LICENSE).
