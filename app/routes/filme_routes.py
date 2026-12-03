from flask import Blueprint, jsonify,request
from app.decorators import token_required
from app import db
from pydantic import ValidationError
from app.models.filmes import *

filme_bp = Blueprint('filme_bp', __name__, url_prefix='/filmes')

@filme_bp.route('/', methods=['GET'])
def get_filmes():
    return jsonify({"message": "Essa é a rota de listagem dos filmes"})

@filme_bp.route('/<string:filme_id>', methods=['GET'])
def get_filme_id(filme_id):
    return jsonify({"message": "Essa é a rota de buscar um filme"})

@filme_bp.route('/', methods=['POST'])
@token_required
def create_filme(token):
    try:
        filme = Filme(**request.get_json())
    except ValidationError as e:
        return jsonify({"error": e.errors()}), 400
    except Exception:
        return jsonify({"error": "Corpo da requisição inválido"}), 400

    result = db.filmes.insert_one(filme.model_dump(exclude_none=True))
    
    return jsonify({"message": "Filme criado com sucesso!",
                    "id": str(result.inserted_id)}), 201

@filme_bp.route('/<string:filme_id>', methods=['PUT'])
def update_filme(filme_id):
    return jsonify({"message": "Essa é a rota de atualizacao de filme"})

@filme_bp.route('/<string:filme_id>', methods=['DELETE'])
def delete_filme(filme_id):
    return jsonify({"message": "Essa é a rota de remover um filme"})    