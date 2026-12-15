
from flask import Flask, render_template_string

app = Flask(__name__, static_folder="img", static_url_path="/img")

HTML = """
<!DOCTYPE html>
<html lang="pt-br">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Acessos</title>
<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
body {
    background: #080b12;
    color: white;
    font-family: Arial, sans-serif;
}
header { text-align: center; padding: 45px 20px 20px; }
header h1 { font-size: 27px; color: #a78bfa; }
main { max-width: 500px; margin: 15px auto; padding: 25px 20px; text-align: center; }
main h2 { font-size: 21px; margin-bottom: 30px; color: #e5e7eb; }
.card {
    background: #111827;
    border: 1px solid #252d40;
    border-radius: 18px;
    padding: 18px;
    margin-bottom: 22px;
}
.card img {
    width: 100%; height: 190px;
    object-fit: cover; border-radius: 12px;
    margin-bottom: 17px;
}
.card h3 { font-size: 19px; margin-bottom: 17px; }
.btn {
    display: block; width: 100%; padding: 14px;
    background: linear-gradient(90deg, #713cff, #477cff);
    color: white; text-decoration: none;
    font-weight: bold; border-radius: 10px;
}
footer { text-align: center; padding: 30px 15px; color: #687386; font-size: 13px; }
</style>
</head>
<body>
<header><h1>Bem-vindo!</h1></header>
<main>
<h2>Clique Abaixo para Acessar:</h2>
<div class="card">
<img src="{{ url_for('static', filename='freefire.png') }}" alt="Free Fire">
<h3>FREE FIRE 2019</h3>
<a class="btn" href="https://4br.me/FREEFIRE201934BTS" target="_blank" rel="noopener noreferrer">ACESSAR AGORA</a>
</div>
<div class="card">
<img src="{{ url_for('static', filename='fanta.png') }}" alt="Fanta Sensi">
<h3>FANTA SENSI</h3>
<a class="btn" href="https://encurtalink.online/ZAYONINFINITO" target="_blank" rel="noopener noreferrer">ACESSAR AGORA</a>
</div>
</main>
<footer>© 2026 - Todos os direitos reservados.</footer>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
