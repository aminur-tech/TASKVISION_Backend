# 🚀 TaskVision Backend

TaskVision Backend is built using **Django** and provides REST APIs for authentication, task management, image uploads, and polygon annotations.

---

## ✨ Features

### 🔐 Authentication

- Login
- Protected APIs

### 📋 Task Management

- Create Task
- Update Task
- Delete Task
- Task Filtering by Date
- Store Priority
- Store Tags
- Update Task Status

### 🖼️ Image Annotation

- Upload Image
- Retrieve Images
- Save Polygon Annotation
- Retrieve Polygon Data
- Delete Annotation
- Persistent Storage

---

## 🛠️ Tech Stack

- Python
- Django
- Django REST Framework
- Django ORM
- PostgreSQL (supabase)
- Supabase Storage


---

## 📁 Project Structure

```
backend/
│
├── authentication/
├── tasks/
├── annotations/
├── core/
├── media/
├── requirements.txt
└── manage.py
```

---

## ⚙️ Environment Variables

Create a `.env`

```env
SECRET_KEY=your_secret_key

DEBUG=True

DATABASE_URL=your_database_url

SUPABASE_URL=your_supabase_url

SUPABASE_KEY=your_supabase_key
```

---

## 🚀 Installation

Clone repository

```bash
git clone https://github.com/aminur-tech/TASKVISION_Backend
```

Go to project

```bash
cd taskvision-backend
```

Create virtual environment

Windows

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run migrations

```bash
python manage.py migrate
```

Create superuser

```bash
python manage.py createsuperuser
```

Run server

```bash
python manage.py runserver
```

---

## 🗄️ Database Models

### Task

- title
- priority
- due_date
- status
- tags
- created_at
- updated_at

### UploadedImage

- user
- image
- uploaded_at

### Annotation

- image
- polygon
- label
- created_at

---

## 📡 API Endpoints

### Authentication

```
POST /api/token/
POST /api/token/refresh/
```

### Tasks

```
GET    /api/tasks/
POST   /api/tasks/
PATCH  /api/tasks/{id}/
DELETE /api/tasks/{id}/
```

### Images

```
GET  /api/images/
POST /api/images/upload/
```

### Annotations

```
GET    /api/annotations/
POST   /api/annotations/
DELETE /api/annotations/{id}/
```

---

## 🐍 Python Version

```
Python 3.11.x
```

---

## ⚔️ Challenges Faced

Some challenges encountered during development:

- Designing reusable Django models.
- Implementing JWT authentication.
- Uploading images to Supabase Storage.
- Saving polygon coordinates efficiently.
- Managing serializer responses.
- Integrating frontend with backend APIs.
- Deploying Django on Vercel.
- Handling CORS and environment variables.

These challenges were solved through debugging, reading Django documentation, consulting community resources, and using AI-assisted development tools where appropriate.

---

## ▶️ Run Project

1. Clone repository.
2. Create virtual environment.
3. Install dependencies.
4. Configure `.env`.
5. Run migrations.
6. Start development server.

```
python manage.py runserver
```

---

## 🌐 Deployment

Frontend

```
https://taskvision-frontend.vercel.app/
```

Backend

```
https://taskvision-backend.vercel.app/
```

---

## 📄 License

MIT License