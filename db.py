import pymysql

def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",  # mets ton mot de passe ici si besoin
        database="presencekat_db"
    )
