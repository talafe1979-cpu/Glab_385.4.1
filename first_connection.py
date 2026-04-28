# Import Library
import mysql.connector as mydbconnection
from mysql.connector import Error 

def connect():
# Establish connection
    conn = None

    try:
        conn = mydbconnection.connect(
        database = 'classicmodels',
        user='root',
        password='password'
    )    

# Perform SQL operations
# Return Results (Get results from sql)
        if conn.is_connected():
            print('Connected to MYSQL DB')

    except Error as e:
        print(f'Error: {e}')

    finally: 
    # Close our connection
        if conn is not None and conn.is_connected():
            conn.close()
            print('DB Connection Closed')

if __name__ == '__main__':
    connect()