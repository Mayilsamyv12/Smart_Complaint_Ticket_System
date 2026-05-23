import mysql.connector
from db_config import DB_CONFIG

def init_database():
    try:
        config = DB_CONFIG.copy()
        database_name = config.pop("database")

        conn = mysql.connector.connect(**config)
        cur = conn.cursor()
        cur.execute(f"CREATE DATABASE IF NOT EXISTS {database_name}")
        conn.commit()
        cur.close()
        conn.close()

        conn = mysql.connector.connect(**DB_CONFIG)
        cur = conn.cursor()
        
        # Create complaints table
        cur.execute("""
        CREATE TABLE IF NOT EXISTS complaints (
            id INT AUTO_INCREMENT PRIMARY KEY,
            employee_name VARCHAR(100),
            employee_email VARCHAR(100),
            department VARCHAR(50),
            problem TEXT,
            ticket_id VARCHAR(20),
            status VARCHAR(20),
            complaint_date DATE,
            resolve_date DATE,
            complete_date DATE,
            sla_days INT
        )
        """)
        print("Table 'complaints' ready.")

        # Create manager table
        cur.execute("""
        CREATE TABLE IF NOT EXISTS manager (
            manager_name VARCHAR(50),
            password VARCHAR(255)
        )
        """)
        print("Table 'manager' ready.")

        # Insert default manager if not exists
        cur.execute("SELECT COUNT(*) FROM manager")
        if cur.fetchone()[0] == 0:
            cur.execute("""
            INSERT INTO manager (manager_name, password)
            VALUES (
                'admin',
                'scrypt:32768:8:1$JYUCAggermZcyOgH$5211b6d4bcbe148c24c6cec69b3db0288b5971e80e82c29dffd92c193fcac6351c24aa3901e697188de618faa89a4ccb997523e83cba1097586e44121efe4464'
            )
            """)
            print("Default manager inserted.")

        # Create admin table
        cur.execute("""
        CREATE TABLE IF NOT EXISTS admin (
            admin_name VARCHAR(50),
            password VARCHAR(255)
        )
        """)
        print("Table 'admin' ready.")

        # Insert default admin if not exists
        cur.execute("SELECT COUNT(*) FROM admin")
        if cur.fetchone()[0] == 0:
            cur.execute("""
            INSERT INTO admin (admin_name, password)
            VALUES (
                'support',
                'scrypt:32768:8:1$e0D2cCznIVqDrnZq$ffd6b766a14ee9fe5d82d9c2b31c0bad90aed0b61516ae24982c94e1a90bb23afd55162f7715b8e166393e216ae48b95caccb69890fb52ff03a4d42673b572ee'
            )
            """)
            print("Default admin inserted.")

        conn.commit()
        cur.close()
        conn.close()
        print("Database initialized successfully.")

    except Exception as e:
        print("Database initialization failed:", e)

if __name__ == "__main__":
    init_database()
