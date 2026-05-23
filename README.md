# Smart Complaint Ticket System

## Overview

The Smart Complaint Ticket System is a Python web application for submitting, tracking, and managing customer complaints. It includes separate login views for administrators and managers, complaint submission forms, status checking, and reporting features.

## Project Structure

- `smart/`
  - `main.py` – Application entry point
  - `db_config.py` – Database configuration and connection
  - `init_db.py` – Database initialization script
  - `email_service.py` – Email notification utility
  - `export_to_excel.py` – Export complaint data to Excel
  - `database.sql` – SQL schema and sample data
  - `templates/` – HTML templates for the web app
  - `static/` – JavaScript, CSS, and other static assets

## Requirements

- Python 3.8+
- MySQL Server
- Flask
- mysql-connector-python
- pandas
- matplotlib

## Setup

1. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Initialize the database:

```powershell
python smart\init_db.py
```

## Run the Application

Start the application with:

```powershell
python smart\main.py
```

Then open the browser and navigate to `http://127.0.0.1:5000`.

## Notes

- Update database credentials and email settings in `smart/db_config.py` and `smart/email_service.py` as needed.
- Use the HTML templates in `smart/templates/` to customize the UI.
- Export reports with `smart/export_to_excel.py`.

## License

This project is provided as-is for learning and demonstration purposes.
