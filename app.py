from flask import Flask, render_template, request, redirect, flash
import requests

app = Flask(__name__)
app.secret_key = "gatos_secretos"

ENDPOINT_API = "https://api.thecatapi.com/v1/images/search"

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/cat', methods=['POST'])
def cat():
    nome = request.form.get('nome')

    if not nome:
        flash("Digite um nome!")
        return redirect('/')

    resposta = requests.get(ENDPOINT_API)

    if resposta.status_code != 200:
        flash("Erro ao buscar o gato!")
        return redirect('/')

    dados = resposta.json()
    url_imagem = dados[0]['url']

    return render_template(
        "index.html",
        nome=nome,
        url_imagem=url_imagem
    )

if __name__ == "__main__":
    app.run(debug=True)
