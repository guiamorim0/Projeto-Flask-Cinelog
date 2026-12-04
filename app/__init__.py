from flask import Flask
from pymongo import MongoClient

db = None

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')
    global db

    try:
        client = MongoClient(app.config['MONGO_URI'])
        db = client.get_default_database()
    except Exception as e:
        print(f"Erro ao tentar fazer conexao com o banco de dados: {e}")

    from .routes.filme_routes import filme_bp
    from .routes.auth_routes import auth_bp
    from .routes.avaliacao_routes import avaliacao_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(filme_bp)
    app.register_blueprint(avaliacao_bp)
    return app