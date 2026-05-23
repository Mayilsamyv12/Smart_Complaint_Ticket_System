import mysql.connector

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "MYSQL@mayil1",
    "database": "complaint_management_system"
}

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)



