# Django Unchained - Bounty Board API

## Frontier Chosen
🎯 Bounty Board

## Project Description

This project is a REST API built using Django REST Framework. It simulates a Wild West bounty board where authenticated users can create and manage their own bounties. JWT authentication is used to secure the API, and each user can only access their own bounty records.

## Technologies Used

- Python
- Django
- Django REST Framework
- Simple JWT Authentication
- SQLite

## Installation

1. Clone the repository

```bash
git clone <repository-url>
cd django-unchained
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Apply migrations

```bash
python manage.py migrate
```

4. Run the development server

```bash
python manage.py runserver
```

The API will be available at:

```
http://127.0.0.1:8000/
```

---

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/api/auth/register/` | Register a new user |
| POST | `/api/auth/login/` | Login and receive JWT tokens |
| POST | `/api/auth/refresh/` | Refresh access token |

### Bounties

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/bounties/` | List all bounties belonging to the logged-in user |
| POST | `/api/bounties/` | Create a new bounty |
| GET | `/api/bounties/<id>/` | Retrieve a specific bounty |
| PUT/PATCH | `/api/bounties/<id>/` | Update a bounty |
| DELETE | `/api/bounties/<id>/` | Delete a bounty |

---

## Bounty Object

```json
{
    "id": 1,
    "target_name": "Billy the Kid",
    "reward": 5000,
    "status": "wanted",
    "owner": 1
}
```

---

## Features

- User Registration
- JWT Authentication
- Create, Read, Update and Delete (CRUD) operations
- Each bounty belongs to the authenticated user
- Users cannot access, edit, or delete other users' bounties
- SQLite database support

---

## Bonus Features Attempted

No additional bonus features were implemented.

---

## Author

Gaayathri Rathod