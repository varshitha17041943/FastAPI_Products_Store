# TechMart — Full-Stack Product Store

A full-stack e-commerce product management web application built with **Python, FastAPI, MySQL, SQLAlchemy ORM, Jinja2, HTML, and CSS** supporting full CRUD operations, catalog search, and price sorting.

## Features

- **Home Dashboard:** Displays total inventory count and recently added products.
- **Product Catalog with Search & Sort:** Search products by ID or Name and sort listings by ID, Name (A–Z), or Price (Low-to-High / High-to-Low).
- **Add, Edit & Delete Products:** Complete CRUD workflow with form validation, duplicate ID protection, and optional product image previews.
- **MySQL Database Integration:** Persists product records using SQLAlchemy ORM and `mysql-connector-python`.

## Tech Stack

- **Backend:** Python, FastAPI
- **Database & ORM:** MySQL, SQLAlchemy, MySQL Connector
- **Frontend:** Jinja2 Templates, HTML5, CSS3

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/varshitha17041943/product_store_fastapi_project.git](https://github.com/varshitha17041943/product_store_fastapi_project.git)
   cd product_store_fastapi_project
   ```

2. **Activate virtual environment & install dependencies:**
   ```bash
   env\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Configure MySQL:**
   Ensure MySQL is running locally on port `3306` with a database named `productfastapi`.

4. **Run the server:**
   ```bash
   uvicorn main:app --reload
   ```
   Open `http://127.0.0.1:8000` in your browser.
