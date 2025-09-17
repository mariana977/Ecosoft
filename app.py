from flask import Flask, render_template, request, redirect, url_for, session, flash
import mysql.connector

app = Flask(__name__)
app.secret_key = "clave_secreta"

# ========================
# Conexión a MySQL
# ========================
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",       # cambia si tu usuario es distinto
        password="admin123",       # agrega tu contraseña si tienes
        database="dym_reciclaje"
    )

# ========================
# Página de inicio
# ========================
@app.route("/")
def index():
    return render_template("index.html")

# ========================
# Login
# ========================
@app.route("/login", methods=["POST"])
def login():
    tipo = request.form["tipoUser"]
    correo = request.form["nombre"]   # en el formulario usamos "nombre" pero es el correo
    contraseña = request.form["contraseña_c"]

    db = get_connection()
    cursor = db.cursor(dictionary=True)
    cursor = db.cursor(buffered=True)

    if tipo == "cliente":
        query = "SELECT * FROM cliente WHERE correo=%s AND contraseña_c=%s"
        cursor.execute(query, (correo, contraseña))

    elif tipo == "empleado":
        query = "SELECT * FROM empleados WHERE correo=%s AND contraseña_e=%s"
        cursor.execute(query, (correo, contraseña))

    elif tipo == "proveedor":
        query = "SELECT * FROM proveedor WHERE correo=%s AND contraseña_p=%s"
        cursor.execute(query, (correo, contraseña))

    else:
        flash("❌ Tipo de usuario inválido")
        return redirect(url_for("index"))

    user = cursor.fetchone()
    cursor.close()
    db.close()

    if user:
        # Añadimos el tipo de usuario para identificar el home correcto
        user["tipo"] = tipo
        session["usuario"] = user
        return redirect(url_for("home"))
    else:
        flash("❌ Credenciales incorrectas")
        return redirect(url_for("index"))
# ========================
# Registro de usuarios
# ========================
@app.route("/register", methods=["POST"])
def register():
    tipo = request.form["tipoRegistro"]
    nombre = request.form["nombre"]
    apellido = request.form["apellido"]
    telefono = request.form["telefono"]
    direccion = request.form.get("direccion")  # solo aplica para cliente/empleado
    correo = request.form["correo"]
    contraseña = request.form["contraseña_c"]

    db = get_connection()
    cursor = db.cursor()

    if tipo == "cliente":
        query = """INSERT INTO cliente (nombre, apellido, telefono, direccion, correo, contraseña_c)
                   VALUES (%s,%s,%s,%s,%s,%s)"""
        cursor.execute(query, (nombre, apellido, telefono, direccion, correo, contraseña))

    elif tipo == "empleado":
        query = """INSERT INTO empleados (nombre, apellido, telefono, direccion, correo, contraseña_e)
                   VALUES (%s,%s,%s,%s,%s,%s)"""
        cursor.execute(query, (nombre, apellido, telefono, direccion, correo, contraseña))

    elif tipo == "proveedor":
        query = """INSERT INTO proveedor (nombre, apellido, telefono, correo, contraseña_p)
                   VALUES (%s,%s,%s,%s,%s)"""
        cursor.execute(query, (nombre, apellido, telefono, correo, contraseña))

    else:
        flash("❌ Tipo de usuario inválido")
        return redirect(url_for("index"))

    db.commit()
    cursor.close()
    db.close()

    flash("✅ Registro exitoso, ahora puedes iniciar sesión")
    return redirect(url_for("index"))

# ========================
# Pedido (solo clientes)
# ========================
@app.route("/pedido", methods=["POST"])
def pedido():
    if "usuario" not in session or session["usuario"]["tipo"] != "cliente":
        return redirect(url_for("index"))

    tipo_mt = request.form["tipo_mt"]
    estado = "pendiente"

    db = get_connection()
    cursor = db.cursor()
    query = "INSERT INTO pedido (id_cliente, fecha_pedido, estado, tipo_mt) VALUES (%s, CURDATE(), %s, %s)"
    cursor.execute(query, (session["usuario"]["id_cliente"], estado, tipo_mt))
    db.commit()
    cursor.close()
    db.close()

    flash("📦 Pedido registrado con éxito")
    return redirect(url_for("home"))

# ========================
# Agregar material (solo proveedor)
# ========================
@app.route("/proveedor/agregar", methods=["POST"])
def proveedor_agregar():
    if "usuario" not in session or session["usuario"]["tipo"] != "proveedor":
        return redirect(url_for("index"))

    precio = request.form["precio"]
    db = get_connection()
    cursor = db.cursor()
    query = "INSERT INTO recepcion_material (id_proveedor, fecha_recepcion, precio_por_kg) VALUES (%s, CURDATE(), %s)"
    cursor.execute(query, (session["usuario"]["id_proveedor"], precio))
    db.commit()
    cursor.close()
    db.close()

    flash("✅ Material agregado")
    return redirect(url_for("home"))

# ========================
# Logout
# ========================
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

@app.route("/home")
def home():
    if "usuario" not in session:
        return redirect(url_for("index"))

    rol = session["usuario"]["tipo"]

    if rol == "cliente":
        return render_template("home_cliente.html", usuario=session["usuario"])
    elif rol == "empleado":
        return render_template("home_empleado.html", usuario=session["usuario"])
    elif rol == "proveedor":
        return render_template("home_proveedor.html", usuario=session["usuario"])
    else:
        return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)