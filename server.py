from flask import Flask, request, jsonify, render_template_string
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config["JSON_AS_ASCII"] = False 
DB_FILE = "pfo2.db"

# ---------- Inicialización de la base ----------
def init_db():
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tareas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario_id INTEGER NOT NULL,
                descripcion TEXT NOT NULL,
                estado TEXT DEFAULT 'pendiente',
                FOREIGN KEY(usuario_id) REFERENCES usuarios(id)
            )
        ''')
        conn.commit()

# ---------- Rutas ----------
@app.route("/registro", methods=["POST"])
def registro():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "El cuerpo debe ser JSON válido"}), 400

    usuario = data.get("usuario")
    password = data.get("password")

    if not usuario or not password:
        return jsonify({"error": "Usuario y password requeridos"}), 400

    password_hash = generate_password_hash(password)

    try:
        with sqlite3.connect(DB_FILE) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO usuarios (usuario, password_hash) VALUES (?, ?)", 
                           (usuario, password_hash))
            conn.commit()
        return jsonify({"mensaje": "Usuario registrado con éxito"})
    except sqlite3.IntegrityError:
        return jsonify({"error": "El usuario ya existe"}), 400

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "El cuerpo debe ser JSON válido"}), 400

    usuario = data.get("usuario")
    password = data.get("password")

    if not usuario or not password:
        return jsonify({"error": "Usuario y password requeridos"}), 400

    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, password_hash FROM usuarios WHERE usuario = ?", (usuario,))
        user = cursor.fetchone()

    if user and check_password_hash(user[1], password):
        return jsonify({"mensaje": f"Bienvenido {usuario}!", "usuario_id": user[0]})
    else:
        return jsonify({"error": "Credenciales inválidas"}), 401

@app.route("/tareas", methods=["GET"])
def tareas():
    html = """
    <html>
        <head><title>Sistema de Tareas</title></head>
        <body>
            <h1>Bienvenido al Sistema de Gestión de Tareas</h1>
            <p>Usa los endpoints /registro y /login para interactuar con el sistema.</p>
        </body>
    </html>
    """
    return render_template_string(html)

# ---------- Main ----------
if __name__ == "__main__":
    init_db()
    app.run(port=5000, debug=True)
