# Customers API

A simple FastAPI application connected to MySQL using SQLAlchemy.

## Features

- SQLAlchemy `Customer` model defines the `customers` table.
- SQLAlchemy creates the table automatically when the API starts.
- `GET /customers` returns all customers.
- `GET /customers/{customer_id}` returns one customer.
- A missing customer returns HTTP 404.
- Pydantic response schema controls the returned fields.

## Requirements

- Python
- MySQL Server
- A MySQL database named `customers_db`

Create the `customers_db` database in MySQL Workbench if it does not already exist. The application creates the `customers` table from `models.py`; you do not need to manually create that table.

## Setup on Windows PowerShell

Open PowerShell in this project folder.

1. Create and activate a virtual environment:

   ```powershell
   py -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Copy `.env.example` and name the copy `.env`.

   In `.env`, replace `YOUR_ENCODED_PASSWORD` with your MySQL password.
   Encode special characters in the password. For example, `@` becomes `%40`.
   Do not share your password or upload `.env` to GitHub.

4. Make sure MySQL Server is running and the `customers_db` database exists.

5. If you want to recreate the customers table and insert the five sample records, run this ONCE:

   ```powershell
   python reset_and_seed.py
   ```

   WARNING: This drops and recreates only the `customers` table, deleting its existing records before inserting the sample customers. Do not run it if you need to keep existing customer data.

6. Start the API:

   ```powershell
   python -m uvicorn main:app --reload
   ```

7. Open the API documentation:

   http://127.0.0.1:8000/docs

## Endpoints

- `GET /` — welcome message
- `GET /customers` — list all customers
- `GET /customers/{customer_id}` — retrieve one customer by ID

Try an existing ID, such as `1`, and a nonexistent ID, such as `999`, to check the 404 response.

## Project files

- `database.py` — SQLAlchemy engine and database session
- `models.py` — SQLAlchemy Customer model
- `schemas.py` — Pydantic response schema
- `main.py` — FastAPI application and routes
- `reset_and_seed.py` — optional one-time SQLAlchemy table reset and sample-data insertion
- `.env.example` — template for the private database connection setting
