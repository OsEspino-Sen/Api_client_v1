import sqlite3
import pandas as pd

DB_NAME = "usuarios_api.db"

def conectar():
    return sqlite3.connect(DB_NAME)

conectar_db = conectar

def crear_tabla():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY,
            nombre TEXT,
            usuario TEXT,
            email TEXT,
            ciudad TEXT,
            telefono TEXT,
            sitio_web TEXT
        )
    """)
    conn.commit()
    conn.close()

def guardar_usuarios(usuarios):
    conn = conectar()
    cursor = conn.cursor()
        
    for usuario in usuarios:
        cursor.execute("""
            INSERT OR REPLACE INTO usuarios (id, nombre, usuario, email, ciudad, telefono, sitio_web)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            usuario.get('id'), 
            usuario.get('name'),
            usuario.get('username'),
            usuario.get('email'),
            usuario['address']['city'] if isinstance(usuario.get('address'), dict) else usuario.get('city', ''), 
            usuario.get('phone'), 
            usuario.get('website')
        )) 
    
    conn.commit()
    conn.close()

def consultar_usuarios():
    conn = conectar()
    df = pd.read_sql_query("SELECT * FROM usuarios", conn)
    conn.close()
    return df

def eliminar_datos():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM usuarios")
    conn.commit()
    conn.close()

eliminar_usuarios = eliminar_datos