from flask import Blueprint, jsonify,request
from app.decorators import token_required
from app import db
from pydantic import ValidationError
from app.models.filmes import *
from bson import ObjectId
from bson.errors import InvalidId

filme_bp = Blueprint('filme_bp', __name__, url_prefix='/filmes')

@filme_bp.route('/', methods=['GET'])
def get_filmes():
    genero = request.args.get('genero')
    filtro = {}
    if genero:
        filtro = {"genero": genero}
    filmes_cursor = db.filmes.find(filtro)
    filmes_list = [FilmeDBModel(**filme).model_dump(by_alias=True, exclude_none=True) for filme in filmes_cursor]
    return jsonify(filmes_list)

@filme_bp.route('/<string:filme_id>', methods=['GET'])
def get_filme_id(filme_id):
    try:
        oid = ObjectId(filme_id)
    except InvalidId:
        return jsonify({"error": "Id invalido"}), 400

    filme = db.filmes.find_one({'_id': oid})

    if not filme:
        return jsonify({"error": f"Filme com o id {filme_id} nao encontrado"}), 404
        
    return jsonify(FilmeDBModel(**filme).model_dump(by_alias=True, exclude_none=True))
    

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
@token_required
def update_filme(token, filme_id):
    try:
        oid = ObjectId(filme_id)
        update_data = UpdateFilme(**request.get_json())
    except InvalidId:
        return jsonify({"error": "Id invalido"}), 400
    except ValidationError as e:
        return jsonify({"error": e.errors()}), 400
    except Exception:
        return jsonify({"error": "Corpo da requisicao invalido"}), 400

    dados = update_data.model_dump(exclude_unset=True)

    if not dados:
        return jsonify({"error": "Nenhum campo para atualizar"}), 400

    update_result = db.filmes.update_one(
        {"_id": oid},
        {"$set": dados}
    )

    if update_result.matched_count == 0:
        return jsonify({"error": "Filme nao encontrado"}), 404

    updated_filme = db.filmes.find_one({"_id": oid})
    return jsonify(FilmeDBModel(**updated_filme).model_dump(by_alias=True, exclude_none=True))

@filme_bp.route('/<string:filme_id>', methods=['DELETE'])
@token_required
def delete_filme(token, filme_id):
    try:
        oid = ObjectId(filme_id)
    except InvalidId:
        return jsonify({"error": "Id invalido"}), 400

    delete_result = db.filmes.delete_one({"_id": oid})

    if delete_result.deleted_count == 0:
        return jsonify({"error": "Filme nao encontrado"}), 404

    return "", 204  