# SQL connection and crud operations:

import pyodbc as odbc
# print(odbc.drivers())

SERVER = "DESKTOP-C5R8VD0\SQLSERVER_TS"   # adjust to your server/instance
 # DB_NAME = "taskDB"

def get_connection(database=None, autocommit=False):
    """Return a odbc connection object."""
    conn_str = (
        f"Driver={{ODBC Driver 17 for SQL Server}};"
        f"Server={SERVER};"
        f"{'Database=' + database + ';' if database else ''}"
        "Trusted_Connection=yes;"
    )
    return odbc.connect(conn_str, autocommit=autocommit)


def create_DB():
    conn = get_connection(autocommit=True)  # autocommit is important for CREATE DATABASE
    cursor = conn.cursor()
    # Step 3: Create database if it does not exist
    cursor.execute("""
    IF NOT EXISTS (
        SELECT name FROM sys.databases WHERE name = N'taskDB'
    )
    BEGIN
        CREATE DATABASE taskDB;
    END
    """)
    
    cursor.close()
    conn.close()

def create_Table():
    # Step 1: Connect to the new database    
    conn = get_connection(database='taskDB')
    cursor = conn.cursor()
    
    # Step 2: Create table if not exists
    cursor.execute("""
    IF NOT EXISTS (
        SELECT * FROM INFORMATION_SCHEMA.TABLES WHERE TABLE_NAME = 'Tasks'
    )
    BEGIN
        CREATE TABLE Tasks (
            Task_ID INT IDENTITY(1,1) PRIMARY KEY,
            Task_title NVARCHAR(100) ,
            Task_Description NVARCHAR(250) ,
            Task_status INT DEFAULT 0,);
    END
    """)
    conn.commit()
    cursor.close()
    conn.close()


