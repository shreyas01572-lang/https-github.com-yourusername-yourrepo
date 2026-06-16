# Shreyas Foods Delivery Application - Quick Start

This is a production-grade full-stack Food Delivery Web Application built from scratch.

- **Backend:** Python Django, Django REST Framework, SimpleJWT, SQLite.
- **Frontend:** Vanilla HTML5, CSS3 (Glassmorphism theme), JavaScript, Fetch API.

---

## Quick Start Run Commands

To run this application locally, open two terminal windows:

### 1. Run the Backend API Server
In terminal 1:
```powershell
# Activate local virtual environment
.\venv\Scripts\activate

# Navigate to backend and run Django development server
cd backend
python manage.py runserver
```
The API is now running at `http://127.0.0.1:8000/`.

---

### 2. Serve the Frontend Web App
In terminal 2:
```powershell
# Serve the frontend files over HTTP
.\venv\Scripts\python -m http.server 8080 --directory frontend
```
Open your browser and navigate to:
👉 **[http://localhost:8080/index.html](http://localhost:8080/index.html)**

---

## Seed Accounts (Pre-configured)

The database is pre-seeded with sample data. You can log in using these accounts:

| Role | Username | Password | Actions |
| :--- | :--- | :--- | :--- |
| **Customer** | `shreyas` | `shreyas123` | Browse menu, add to cart, place orders, write reviews, track delivery |
| **Owner** | `owner` | `owner123` | Manage menu items, accept orders, change delivery status, view earnings |
| **Admin** | `admin` | `admin123` | Direct control via Django Admin Panel (`http://127.0.0.1:8000/admin/`) |

---

## Developer Documentation

For the complete design architecture, Postman API mappings, security practices, and production deployment guides, view the hand-off documentation:
- **[Developer Walkthrough](file:///C:/Users/hp/.gemini/antigravity-ide/brain/cbc85525-8670-466f-a337-e7c60ce6cc78/walkthrough.md)**
