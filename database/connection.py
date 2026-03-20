import pyodbc

def get_connection():
    conn = pyodbc.connect(
        "DRIVER={SQL Server};"
        "SERVER=TU_SERVIDOR;"
        "DATABASE=TU_BASE;"
        "Trusted_Connection=yes;"
    )
    return conn