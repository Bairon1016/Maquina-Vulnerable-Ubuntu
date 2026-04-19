from flask import Flask, request, render_template
import pyodbc

app = Flask(__name__)

def get_db():
    return pyodbc.connect(
        'DRIVER={SQL Server};'
        'SERVER=DESKTOP-AOK7L5J;'
        'DATABASE=usuarios;'
        'Trusted_Connection=yes;'
    )

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET'])
def login():
    resultado = None
    error = None

    usuario = request.args.get('usuario')  # 👈 GET en lugar de POST

    if usuario:
        try:
            conn = get_db()
            cursor = conn.cursor()

            # ⚠️ Vulnerable intencionalmente
            query = f"SELECT * FROM usuarios WHERE nombre = '{usuario}'"
            cursor.execute(query)
            resultado = cursor.fetchall()

        except Exception as e:
            error = str(e)

    return render_template('login.html', resultado=resultado, error=error)

if __name__ == '_main_':
    app.run(debug=True, port=5000)