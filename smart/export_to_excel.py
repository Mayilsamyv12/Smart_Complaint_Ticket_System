import pandas as pd
import os
from db_config import DB_CONFIG
import mysql.connector

with mysql.connector.connect(**DB_CONFIG) as db:
    cur = db.cursor()
    query = """
    SELECT id, employee_name, employee_email, department, problem,
           ticket_id, status, complaint_date, resolve_date
    FROM complaints
    """
    cur.execute(query)
    rows = cur.fetchall()
    columns = [desc[0] for desc in cur.description]

    df = pd.DataFrame(rows, columns=columns)

os.makedirs("reports", exist_ok=True)
file_path = "reports/complaints_report.xlsx"
df.to_excel(file_path, index=False)

print("Excel file created successfully:", file_path)
