# Finance Tracking System (Django REST API)

## Overview

This project is a backend system for managing and analyzing financial transactions.
It supports role-based access control and provides APIs for CRUD operations, filtering, and analytics.

---

## Features

### Financial Records

* Create, update, delete transactions
* Fields: amount, type, category, date, notes
* Filter by category, type, and date

### Analytics

* Total income
* Total expenses
* Balance calculation
* User-wise financial insights (for analysts)

### Role-Based Access

* **Admin** → Manage users + full CRUD
* **Analyst** → View all users + analytics
* **Viewer** → View own records only

### Authentication

* JWT-based authentication
* Secure API access

---

## Tech Stack

* Python
* Django
* Django REST Framework
* MySQL
* JWT Authentication

---

## Project Structure

finance_system/
│
├── transactions/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── permissions.py
│   ├── urls.py
│
├── settings.py

---

## Setup Instructions

```bash
git clone https://github.com/your-username/finance-tracker-api.git
cd finance-tracker-api

pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

---

## Authentication

### Login API:

POST `/api/login/`

Response:

```json
{
  "access": "your_token"
}
```

Use token:

```
Authorization: Bearer <token>
```

---

## API Endpoints

| Endpoint                  | Method | Description                |
| ------------------------- | ------ | -------------------------- |
| /api/register/            | POST   | Create user (Admin only)   |
| /api/login/               | POST   | Get JWT token              |
| /api/transactions/        | GET    | View transactions          |
| /api/transactions/        | POST   | Create transaction (Admin) |
| /api/filter-transactions/ | GET    | Filter data (Analyst)      |
| /api/summary/             | GET    | Overall summary            |
| /api/user-summary/        | GET    | User-wise analytics        |

---

## Example

### Filter API:

```
GET /api/filter-transactions/?category=Food&type=expense
```

---

## Design Decisions

* Used Django Groups for role management
* Implemented APIView for flexibility
* Ensured data isolation using request.user
* Analysts can access all user data for insights

---

## API Documentation

Swagger UI available at:

```
http://127.0.0.1:8000/swagger/
```

---

## Author

Yash Mane
