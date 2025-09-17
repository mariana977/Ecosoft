@app.route("/prueba")
def prueba():
    db = get_connection()
    cursor = db.cursor()
    cursor.execute("SELECT NOW()")
    resultado = cursor.fetchone()
    cursor.close()
    db.close()
    return f"La conexión funciona. Fecha/Hora: {resultado[0]}"
