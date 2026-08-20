from flask import Flask

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Hola Mundo DevOps</title>
    <style>
        body {
            margin: 0;
            height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            font-family: 'Segoe UI', Arial, sans-serif;
        }
        .card {
            background: white;
            padding: 50px 60px;
            border-radius: 16px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.2);
            text-align: center;
        }
        .card h1 {
            font-size: 2.2em;
            color: #333;
            margin-bottom: 10px;
        }
        .card p {
            color: #666;
            font-size: 1em;
        }
        .badge {
            display: inline-block;
            margin-top: 15px;
            padding: 6px 16px;
            background: #764ba2;
            color: white;
            border-radius: 20px;
            font-size: 0.85em;
        }
    </style>
</head>
<body>
    <div class="card">
        <h1>👋 Hola Mundo</h1>
        <p>Aplicación desplegada con CI/CD 🚀</p>
        <span class="badge">Docker + GitHub Actions + Render</span>
    </div>
</body>
</html>
"""


@app.route("/")
def hola_mundo():
    return HTML


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
