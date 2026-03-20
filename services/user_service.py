from database.connection import get_connection


def obtener_usuario(username, password):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    SELECT username, rol 
    FROM usuarios
    WHERE username = ? AND password = ?
    """

    cursor.execute(query, (username, password))
    row = cursor.fetchone()

    conn.close()

    if row:
        return {"username": row[0], "rol": row[1]}
    return None