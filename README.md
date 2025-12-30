# ProShop - Django E-commerce

This is a standard Django MVT (Model-View-Template) e-commerce application.

## Features

- Product Listing
- Product Details
- Shopping Cart (Session-based)
- Checkout & Order Creation
- User Authentication (Login/Register)

## Prerequisites

- Python 3.9+
- pip

## Setup Instructions

1.  **Clone the repository** (if not already done).

2.  **Create a virtual environment:**

    ```bash
    python -m venv venv
    ```

3.  **Activate the virtual environment:**

    - Windows:
      ```bash
      venv\Scripts\activate
      ```
    - Mac/Linux:
      ```bash
      source venv/bin/activate
      ```

4.  **Install dependencies:**

    ```bash
    cd backend
    pip install -r requirements.txt
    ```

5.  **Apply migrations:**

    ```bash
    python manage.py migrate
    ```

6.  **Create a superuser (optional, for admin access):**

    ```bash
    python manage.py createsuperuser
    ```

7.  **Run the development server:**

    ```bash
    python manage.py runserver
    ```

8.  **Access the application:**
    Open your browser and go to `http://127.0.0.1:8000/`

## Project Structure

- `backend/`: Main project folder.
  - `base/`: Django app containing models, views, and urls.
  - `templates/`: HTML templates.
  - `static/`: Static files (CSS, JS, Images).
  - `manage.py`: Django management script.

## Notes

- The React frontend has been removed.
- The project now uses standard Django templates.
- Python version updated to use the latest available in the environment.
