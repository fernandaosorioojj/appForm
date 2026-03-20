from database.connection import get_connection


def obtener_preguntas():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT texto, tipo, opciones FROM preguntas")
    preguntas = cursor.fetchall()

    conn.close()
    return preguntas