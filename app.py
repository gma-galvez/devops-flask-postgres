from flask import Flask
import psycopg2

app = Flask(__name__)

VERSION = "2.0.0"

@app.route("/")
def inicio():

    try:

        conexion = psycopg2.connect(
            host="db",
            database="empresa",
            user="admin",
            password="admin123"
        )

        cursor = conexion.cursor()

        cursor.execute("SELECT * FROM clientes;")

        clientes = cursor.fetchall()

        html = f"""
        <h1>Aplicación Flask</h1>
        <h2>Versión {VERSION}</h2>
        <h3>Clientes Registrados</h3>
        <ul>
        """

        for cliente in clientes:
            html += f"<li>{cliente[1]}</li>"

        html += "</ul>"

        cursor.close()
        conexion.close()

        return html

    except Exception as e:
        return str(e)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)