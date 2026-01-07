import mysql.connector

def get_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",         
            password="",          
            database="anggrek_db" 
        )

        if connection.is_connected():
            print("Koneksi ke database anggrek_db berhasil")
            return connection

    except mysql.connector.Error as err:
        print("Error:", err)
        return None
import mysql.connector

def get_connection():
    try:
        conn = mysql.connector.connect(
            host="127.0.0.1",   # gunakan IP agar lebih aman
            port=3306,          # port default MySQL Laragon
            user="root",
            password="",       # default Laragon kosong
            database="app_anggrek_db"
        )

        if conn.is_connected():
            return conn

    except mysql.connector.Error as err:
        print("Gagal koneksi MySQL:", err)
        return None
