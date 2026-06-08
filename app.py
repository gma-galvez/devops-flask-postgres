from flask import Flask
import psycopg2

app = Flask(__name__)

VERSION = "3.0.0"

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

        filas = ""

        for cliente in clientes:
            filas += f"""
            <tr>
                <td>{cliente[0]}</td>
                <td>{cliente[1]}</td>
            </tr>
            """

        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Centro de Monitoreo DevOps</title>

            <style>
                body {{
                    font-family: Arial, sans-serif;
                    background: #0f172a;
                    color: white;
                    margin: 0;
                }}

                .header {{
                    background: #111827;
                    padding: 30px;
                    text-align: center;
                }}

                .container {{
                    width: 90%;
                    margin: 30px auto;
                }}

                .cards {{
                    display: flex;
                    gap: 20px;
                    margin-bottom: 20px;
                }}

                .card {{
                    flex: 1;
                    background: #1e293b;
                    padding: 20px;
                    border-radius: 10px;
                    text-align: center;
                }}

                table {{
                    width: 100%;
                    border-collapse: collapse;
                    background: #1e293b;
                }}

                th {{
                    background: #2563eb;
                    padding: 12px;
                }}

                td {{
                    padding: 12px;
                    text-align: center;
                    border-bottom: 1px solid #334155;
                }}

                tr:hover {{
                    background: #334155;
                }}
            </style>

        </head>

        <body>

            <div class="header">
                <h1>🚀 Centro de Monitoreo DevOps</h1>
                <p>Versión {VERSION}</p>
            </div>

            <div class="container">

                <div class="cards">

                    <div class="card">
                        <h2>{len(clientes)}</h2>
                        <p>Clientes</p>
                    </div>

                    <div class="card">
                        <h2>PostgreSQL</h2>
                        <p>Base de Datos</p>
                    </div>

                    <div class="card">
                        <h2>ONLINE</h2>
                        <p>Estado</p>
                    </div>

                </div>

                <h2>📋 Clientes Registrados</h2>

                <table>
                    <tr>
                        <th>ID</th>
                        <th>Nombre</th>
                    </tr>

                    {filas}

                </table>

            </div>

        </body>
        </html>
        """

        cursor.close()
        conexion.close()

        return html

    except Exception as e:
        return str(e)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)