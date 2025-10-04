# 💰 Fiscal Flow API

## Project Overview

The **Fiscal Flow API** is a robust, secure backend solution for tracking and managing personal financial transactions. Built using the Django REST Framework (DRF), this API provides full CRUD (Create, Read, Update, Delete) functionality for transactions, dynamic categorization, and core reporting features, all secured and scoped to the individual authenticated user.

This project is the Capstone for [Your Program Name/Course].

## 💻 Tech Stack

* **Backend Framework:** Python 3.11+, Django 5+
* **API Toolkit:** Django REST Framework (DRF)
* **Database:** SQLite (default for development), PostgreSQL (recommended for production)
* **Authentication:** Token-Based Authentication (DRF's `TokenAuthentication`)

## ✨ Key Features

1.  **Secure Authentication:** User registration, login, and secure session management.
2.  **Transaction Management:** Full CRUD operations for recording income and expense entries.
3.  **User-Scoped Data:** All data (transactions and categories) is strictly filtered to the authenticated user.
4.  **Dynamic Categorization:** Users can create and manage their own categories (e.g., 'Groceries', 'Rent', 'Side Hustle').
5.  **Financial Reporting:** A specialized endpoint provides real-time summary statistics (Total Income, Total Expense, Net Balance) with date-range filtering.

## ⚙️ Setup and Installation

Follow these steps to get a development environment running locally.

### 1. Clone the Repository

```bash
git clone [https://github.com/](https://github.com/)[Your-GitHub-Username]/fiscal-flow-api.git
cd fiscal-flow-api
```

### 2. Set up the Virtual Environment

```bash
python -m venv venv
# On macOS/Linux
source venv/bin/activate
# On Windows
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install django djangorestframework
# If you integrate Djoser later:
# pip install djoser
```

### 4. Database Setup

Apply initial migrations to create the database schema:

```bash
python manage.py migrate
```

### 5. Create a Superuser

Required to access the Django Admin panel and initially test the API:

```bash
python manage.py createsuperuser
```

### 6. Run the Server

```bash
python manage.py runserver
```

The API should now be running at `http://127.0.0.1:8000/`.

-----

## 🚀 API Endpoints

The following endpoints are exposed by the backend and are secured using Token Authentication (except `/auth/register/`). All API access begins with the `/api/` prefix.

### **Authentication**

| Endpoint Path | Method | Description |
| :--- | :--- | :--- |
| `/api/auth/register/` | `POST` | Creates a new user account. |
| `/api/auth/login/` | `POST` | Authenticates user and returns an **Auth Token**. |
| `/api/auth/logout/` | `POST` | Invalidates the user's current token/session. |

### **Transaction Management**

| Endpoint Path | Method | Description |
| :--- | :--- | :--- |
| `/api/transactions/` | `GET` | Lists all transactions for the authenticated user. |
| `/api/transactions/` | `POST` | Creates a new transaction (Income or Expense). |
| `/api/transactions/<id>/` | `GET` | Retrieves details for a specific transaction. |
| `/api/transactions/<id>/` | `PUT/PATCH` | Updates a specific transaction. |
| `/api/transactions/<id>/` | `DELETE` | Deletes a specific transaction. |

### **Category Management**

| Endpoint Path | Method | Description |
| :--- | :--- | :--- |
| `/api/categories/` | `GET` | Lists all custom categories for the authenticated user. |
| `/api/categories/` | `POST` | Creates a new category. |
| `/api/categories/<id>/` | `DELETE` | Deletes a specific category. |

### **Reporting**

| Endpoint Path | Method | Description |
| :--- | :--- | :--- |
| `/api/reports/summary/` | `GET` | Calculates Total Income, Total Expense, and Net Balance. Supports optional query parameters: `?start_date=YYYY-MM-DD` and `&end_date=YYYY-MM-DD`. |

-----

## 💡 Usage Example (cURL)

### 1. Register a User

```bash
curl -X POST [http://127.0.0.1:8000/api/auth/register/](http://127.0.0.1:8000/api/auth/register/) \
-H "Content-Type: application/json" \
-d '{"username": "testuser", "email": "test@example.com", "password": "securepassword123"}'
```

### 2. Obtain Authentication Token (Login)

*(The response will contain your token, e.g., `{"auth_token": "a1b2c3d4e5f6..."}.` Use this token for all subsequent requests.)*

```bash
curl -X POST [http://127.0.0.1:8000/api/auth/login/](http://127.0.0.1:8000/api/auth/login/) \
-H "Content-Type: application/json" \
-d '{"username": "testuser", "password": "securepassword123"}'
```

### 3. Create a Transaction (Requires Token)

```bash
curl -X POST [http://127.0.0.1:8000/api/transactions/](http://127.0.0.1:8000/api/transactions/) \
-H "Authorization: Token a1b2c3d4e5f6..." \
-H "Content-Type: application/json" \
-d '{"amount": 50.00, "type": "EXPENSE", "description": "Coffee and lunch", "category": 1}'
```

-----

## 📝 Project Plan (As Developed)

| Week | Phase | Deliverables |
| :--- | :--- | :--- |
| **Week 1** | Idea & Design | ERD, API Endpoints List, Feature Scope |
| **Week 2** | Initial Building | Project Setup, Models (`User`, `Transaction`, `Category`), Basic CRUD |
| **Week 3** | Core Functionality | Token Authentication, User-Scoped Filtering, Category Integration |
| **Week 4** | Advanced Features | **Reporting Endpoint**, Error Handling, **README.md Documentation** |
| **Week 5** | Finalization | Comprehensive Testing, Video Presentation, Final Submission |

-----

## 🧑‍💻 Author

Youssef Bouhssina

https://github.com/Youssef-Bouhssina