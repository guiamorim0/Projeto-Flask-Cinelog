from flask import Blueprint, jsonify, request, current_app
from app.models.user import LoginPayLoad
from pydantic import ValidationError
from datetime import datetime, timedelta, timezone
import jwt

auth_bp = Blueprint('auth_bp', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    try:
        raw_data = request.get_json()
        user_data = LoginPayLoad(**raw_data)
    except ValidationError as e:
        return jsonify({"error": e.errors()}), 400
    except Exception as e:
        return jsonify({"error": "Erro durante a requisicao dos dados"}), 400

    if user_data.username == "admin" and user_data.password == "cinema123":
        token = jwt.encode(
            {
                "user_id": user_data.username,
                "exp": datetime.now(timezone.utc) + timedelta(minutes=30)
            },
            current_app.config['SECRET_KEY'], 
            algorithm="HS256" 
        )

        return jsonify({"access_token": token}), 200

    return jsonify({"message": "Credenciais invalidas"}), 401


@auth_bp.route('/', methods=['GET'])
def index():
    return jsonify({"message": "Boas-vindas as Cinelog"})