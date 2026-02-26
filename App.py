import sqlite3
from flask import Flask, jsonify, request
app = Flask(__name__)

def conexao_db():
    connection = sqlite3.connect('livros.db')
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    connection = conexao_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS livros(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        Titulo TEXT NOT NULL,
        Autor TEXT NOT NULL)   
        """)

    connection.commit()
    connection.close()


livros = [
    {
      'id': 1,
        'Titulo': 'Os cinco aneis',
        'Autor': 'Musashi Miyamoto'
    },
    {
        'id': 2,
        'Titulo': 'A Batalha do Apocalipse',
        'Autor': 'Eduardo Spohr'
    },
    {
        'id': 3,
         'Titulo': 'O rapto do garoto de ouro',
         'Autor': 'Marcos Rey'
    },
]

@app.route('/livros', methods = ['GET'])
def obter_livros():
    connection = conexao_db()
    livros = connection.execute('SELECT * FROM livros').fetchall()
    connection.close()

    return jsonify([dict(livro) for livro in livros])

@app.route('/livros/<int:id>', methods = ['GET'])
def obter_livro_por_id(id):
    connection = conexao_db()
    livro = connection.execute(
        'SELECT * FROM livros WHERE id = ?',
    (id,)
    ).fetchone()
    connection.close()

    if livro is None:
        return jsonify({'Erro': 'Livro não encontrado'}), 404
    return jsonify(dict(livro))

@app.route('/livros/<int:id>', methods= ['PUT'])
def editar_livro_por_id(id):
    livro = request.get_json()

    if not livro or not livro.get('Titulo') or not livro.get('Autor'):
        return jsonify({'Erro': 'Dados Inválidos'})

    connection = conexao_db()
    cursor = connection.cursor()

    cursor.execute(
        'UPDATE livros SET Titulo = ?, Autor = ? WHERE id = ?',
        (livro['Titulo'], livro['Autor'], id)
    )

    connection.commit()
    connection.close()

    return jsonify({'mensagem': 'Livro atualizado com sucesso'})

@app.route('/livros', methods = ['POST'])
def incluir_novo_livro():
        novo_livro = request.get_json()

        if not novo_livro or not novo_livro.get('Titulo') or not novo_livro.get('Autor'):
            return jsonify({'Erro': 'Dados Inválidos'}), 400

        connection = conexao_db()
        cursor = connection.cursor()

        cursor.execute(
            'INSERT INTO livros (Titulo, Autor) VALUES (?, ?)',
            (novo_livro['Titulo'], novo_livro['Autor'])
        )
        connection.commit()
        connection.close()

        return jsonify({'mensagem': 'Livro adicionado com sucesso'})

@app.route('/livros/<int:id>', methods = ['DELETE'])
def excluir_livro(id):
    connection = conexao_db()
    cursor = connection.cursor()

    cursor.execute('DELETE FROM livros WHERE id = ?', (id,))
    connection.commit()
    connection.close()

    return jsonify({'mensagem': 'Livro excluido com sucesso'})

if __name__ == '__main__':
    init_db()
    app.run(port = 5000, host = 'localhost', debug = True)

