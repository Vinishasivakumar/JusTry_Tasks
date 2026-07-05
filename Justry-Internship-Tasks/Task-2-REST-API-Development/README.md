# Task 2: REST API Development

## Objective
To develop a foundational RESTful API using Python and the Flask framework. The API mimics an e-commerce backend system managing standard entities such as Products and Users.

## Features
- **Application Factory Pattern:** Professionally structure Flask applications using `create_app` for environment isolation and easier testing.
- **Blueprints:** Route segregation using Flask Blueprints mapping endpoints intelligently under `/api/v1/...`.
- **CRUD Endpoints:**
  - `GET /api/v1/products`: Fetches a list of all products.
  - `POST /api/v1/products`: Adds a new product to the catalog.
  - `PUT /api/v1/products/<id>`: Updates existing details like price or stock limit.
  - `DELETE /api/v1/products/<id>`: Removes a product.
  - `POST /api/v1/users`: Handles secure customer registration.
- **Robust Error Handling:** Intercepts runtime exceptions dynamically returning standardized HTTP Error responses (e.g., 400 Bad Request if missing fields, 404 Not Found, 500 Internal error).

## Limitations
This is a volatile, in-memory API (data disappears upon server restart). In a complete system, this would be tied to a database like PostgreSQL via an ORM such as SQLAlchemy.

## Getting Started

1. **Virtual Environment Setup (Optional but recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

2. **Dependencies**
   Install the required Flask dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. **Running the Server**
   To spin up the web development server:
   ```bash
   python app.py
   ```
   The backend will be available at `http://127.0.0.1:5000/`.

## Screenshots
Any requested HTTP client screenshots (like Postman or cURL testing results) are placed in the `screenshots/` directory.
