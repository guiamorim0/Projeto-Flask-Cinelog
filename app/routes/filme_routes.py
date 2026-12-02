from flask import Blueprint, jsonify

filme_bp = Blueprint('filme_bp', __name__, url_prefix='/filmes')

@filme_bp.route('/', methods=['GET'])
def get_filmes():
    return jsonify({"message": "Essa é a rota de listagem dos filmes"})

@filme_bp.route('/<string:filme_id>', methods=['GET'])
def get_filme_id(filme_id):
    return jsonify({"message": "Essa é a rota de buscar um filme"})

@filme_bp.route('/', methods=['POST'])
def create_filme():
    return jsonify({"message": "Essa é a rota de criacao de filme"})

@filme_bp.route('/<string:filme_id>', methods=['PUT'])
def update_filme(filme_id):
    return jsonify({"message": "Essa é a rota de atualizacao de filme"})

@filme_bp.route('/<string:filme_id>', methods=['DELETE'])
def delete_filme(filme_id):
    return jsonify({"message": "Essa é a rota de remover um filme"})    