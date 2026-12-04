from flask import Blueprint, jsonify, request
from app.decorators import token_required
from app.models.avaliacao import *
from pydantic import ValidationError
from app import db
import io
import csv

avaliacao_bp = Blueprint('avaliacao_bp', __name__, url_prefix='/avaliacoes')

@avaliacao_bp.route('/upload', methods=['POST'])
@token_required
def upload_avaliacoes(token):
    if 'file' not in request.files:
        return jsonify({"error": "Nenhum arquivo foi enviado"}), 400

    file = request.files['file']

    if file.filename == '':
        return jsonify({"error": "Nenhum arquivo selecionado"}), 400

    if not file.filename.endswith('.csv'):
        return jsonify({"error": "O arquivo precisa ser .csv"}), 400
    
    stream = io.StringIO(file.stream.read().decode('utf-8'))
    reader = csv.DictReader(stream)

    avaliacoes_to_insert = []
    error = []

    for num_linha, linha in enumerate(reader, 1):
        try:
            avaliacao_data = Avaliacao(**linha)

            if avaliacao_data.nota < 1 or avaliacao_data.nota > 5:
                error.append("A nota da avaliacao é invalida")
                continue
                
            avaliacoes_to_insert.append(avaliacao_data.model_dump(mode='json'))
        except ValidationError as e:
            error.append(f"A linha {num_linha} com dados invalidos")
        except Exception:
            error.append(f"Linha {num_linha} com erro inesperado nos dados")

    if avaliacoes_to_insert:
        try:
            db.avaliacoes.insert_many(avaliacoes_to_insert)
        except Exception as e:
            return jsonify({"error": str(e)}), 500
    return jsonify({
        "message": "Upload realizado com sucesso",
        "avaliacoes importadas": len(avaliacoes_to_insert),
        "erros": error
    }), 200