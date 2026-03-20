import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "app.db")


def get_connection():
    return sqlite3.connect(DB_PATH)


def crear_tablas():
    conn = get_connection()
    cursor = conn.cursor()

    # 🔐 Tabla usuarios
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        tipo TEXT
    )
    """)

    # ❓ Tabla preguntas
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS preguntas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        texto TEXT,
        tipo TEXT,
        opciones TEXT
    )
    """)

    conn.commit()
    conn.close()


def insertar_usuarios_iniciales():
    conn = get_connection()
    cursor = conn.cursor()

    usuarios = [
        ("admin", "123", "gestion"),
        ("operario", "123", "operario")
    ]

    for u in usuarios:
        try:
            cursor.execute(
                "INSERT INTO usuarios (username, password, tipo) VALUES (?, ?, ?)", u
            )
        except:
            pass  # evita duplicados

    conn.commit()
    conn.close()


def validar_usuario(username, password):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT tipo FROM usuarios WHERE username=? AND password=?",
        (username, password)
    )

    resultado = cursor.fetchone()
    conn.close()

    return resultado[0] if resultado else None


# 🔥 GUARDAR PREGUNTA (ADMIN)
def guardar_pregunta(texto, tipo, opciones):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO preguntas (texto, tipo, opciones) VALUES (?, ?, ?)",
        (texto, tipo, opciones)
    )

    conn.commit()
    conn.close()


# 🔥 OBTENER PREGUNTAS (OPERARIO)
def obtener_preguntas():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT texto, tipo, opciones FROM preguntas")
    preguntas = cursor.fetchall()

    conn.close()
    return preguntas