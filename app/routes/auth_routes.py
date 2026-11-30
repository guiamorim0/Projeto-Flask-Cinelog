from flask import Blueprint, jsonify

auth_bp = Blueprint('auth_bp', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    return jsonify({"message":"Essa é a rota de login"})

@auth_bp.route('/', methods=['GET'])
def index():
    return jsonify({"message": "Boas-vindas as Cinelog"})