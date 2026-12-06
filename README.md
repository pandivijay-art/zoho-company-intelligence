# Zoho Company Intelligence Website – Task 6

A Flask website that reads the existing `zoho_company_db` MySQL database.
It does not create, update, or delete database records.

## Pages
- Home
- Company Overview
- Products & Services
- Leadership Intelligence
- Location Intelligence
- Company Network
- Data Analytics
- Data Quality
- About the Project

## 1. Requirements
- Windows
- Python 3.10 or newer
- MySQL Server running
- Existing database `zoho_company_db`
- VS Code

## 2. Open the project
Open the `zoho_company_website` folder in VS Code.

## 3. Create a virtual environment
Open VS Code Terminal and run:

```powershell
py -m venv .venv
```

Activate it in PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt terminal:

```cmd
.venv\Scripts\activate.bat
```

## 4. Install packages

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 5. Configure MySQL
Copy `.env.example` and rename the copy to `.env`.
Open `.env` and enter your actual MySQL password.

Do not share `.env` or upload it to GitHub.

## 6. Run the website

```bash
python app.py
```

Open this address in your browser:

`http://127.0.0.1:5000`

Stop the server with `Ctrl + C` in the terminal.

## Notes
- The application uses only the six existing tables: `company`, `leadership`, `products`, `locations`, `missing_data`, and `ai_summary`.
- Database reads are limited to 1,000 rows per table for this starter assessment website.
- Company-network relationships are not invented. The page explains when structured relationship data is unavailable.
- Collected product, leadership, and location rows should be manually verified before describing them as confirmed facts.
- The charts use Chart.js from a CDN, so an internet connection is needed to load the chart library.
