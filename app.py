##.\venv\Scripts\activate
##pip install flask
## python app.py
##pip freeze (ver oq tem no seu pip)
## echo venv/ > .gitignore
##git init
##git add 
##git commit -m "first commit"
##git branch -M main
##git remote add origin https://github.com/caio-victor16/biblioteca-flask.git
##git push -u origin main
from flask import Flask, jsonify, request, render_template
import dados

biblioteca = dados.carregar_do_arquivo()

app = Flask(__name__)

@app.route('/', methods=['GET'])
def hello():
    return render_template('index.html', biblioteca=biblioteca)

@app.route('/biblioteca', methods=['GET', 'POST'])
@app.route('/biblioteca/<isbn>', methods=['GET', 'DELETE', 'PUT'])
def manipula_livros(isbn=None):
    if request.method == 'GET':
        if isbn:
            for l in biblioteca:
                if l['isbn'] == isbn:
                    return l
            return jsonify(f'mensagem: IBSN: {isbn} não encontrado'), 404
        else:
            return biblioteca
        
    elif request.method == 'POST':
        novo_livro = request.get_json()
        biblioteca.append(novo_livro)
        dados.salvar_no_arquivo(biblioteca)
        return jsonify("Livro cadastrado com sucesso"), 201

    elif request.method == 'DELETE':
        for l in biblioteca:
            if l['isbn'] == isbn:
                biblioteca.remove(l)
                dados.salvar_no_arquivo(biblioteca)
                return 'livro deletado', 204
        return jsonify(f'mensagem: ISBN: {isbn} não encontrado'), 404

    elif request.method == 'PUT':
        alteracoes = request.get_json()
        for livro in biblioteca:
            if livro['isbn'] == isbn:
                for key, value in alteracoes.items():
                    livro[key] = value
                dados.salvar_no_arquivo(biblioteca)
                return "livro atualizado com sucesso", 200
        return "livro não localizado", 404

    else:
        return jsonify('Solicitação não pode ser atendida'), 200



if __name__ == '__main__':
    app.run(debug=True)



