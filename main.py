from flask import Flask, render_template, request, jsonify
from gramatica import DADOS, criar_gramatica
from gerador import gerar

app = Flask(__name__)

@app.get('/')
def index():
    return render_template('index.html')

@app.post('/gerar')
def gerar_historia():
    dados = request.get_json(silent=True)
    if not isinstance(dados, dict) or dados.get('genero') not in DADOS:
        return jsonify(erro='Gênero inválido.'), 400
    campos = []
    for chave in ('personagem', 'lugar'):
        valor = dados.get(chave, '')
        if not isinstance(valor, str) or len(valor)>100 or '<' in valor or '>' in valor:
            return jsonify(erro='Use até 100 caracteres, sem sinais < ou >.'), 400
        campos.append(valor.strip())
    tamanho = dados.get('tamanho', 'media')
    if tamanho not in ('curta', 'media', 'longa'):
        return jsonify(erro='Tamanho inválido.'), 400
    return jsonify(gerar(criar_gramatica(dados['genero'], *campos, tamanho=tamanho)))

if __name__ == '__main__':
    app.run()
