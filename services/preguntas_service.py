from database.connection import get_connection


def obtener_preguntas():
    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT id, texto FROM preguntas"

    cursor.execute(query)
    rows = cursor.fetchall()

    conn.close()

    preguntas = []
    for row in rows:
        preguntas.append({
            "id": row[0],
            "texto": row[1]
        })

    return preguntas