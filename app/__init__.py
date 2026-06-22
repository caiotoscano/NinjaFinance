#arquivo para criar e configurar toda a aplicação flask, como cria o app, registra as rotas e cria a rota inicial
from flask import Flask, render_template
from app.routes.database_routes import database_bp
from app.routes.usuario_routes import usuario_bp
from app.routes.log_routes import log_bp
from app.routes.conta_routes import conta_bp
from app.routes.auth_routes import auth_bp
from app.routes.dashboard_routes import dashboard_bp
from app.routes.categoria_routes import categoria_bp
from app.routes.transacao_routes import transacao_bp
from app.middlewares.error_middleware import register_error_handlers
from app.middlewares.log_middleware import register_log_middleware
from app.routes.exportacao_routes import exportacao_bp
from app.routes.importacao_routes import importacao_bp
from app.routes.relatorio_routes import relatorio_bp
from app.routes.anexo_routes import anexo_bp

def create_app():
    app = Flask(__name__)

    @app.route("/login-page")
    def login_page():
        return render_template("login.html")
    @app.route("/dashboard-page")
    def dashboard_page():
        return render_template("dashboard.html")
    @app.route("/transacoes-page")
    def transacoes_page():
        return render_template("transacoes.html")
    @app.route("/cadastros-page")
    def cadastros_page():
        return render_template("cadastros.html")
    app.register_blueprint(exportacao_bp)
    app.register_blueprint(database_bp)
    app.register_blueprint(usuario_bp)
    app.register_blueprint(transacao_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(log_bp)
    app.register_blueprint(conta_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(categoria_bp)
    register_log_middleware(app)
    register_error_handlers(app)
    app.register_blueprint(importacao_bp)
    app.register_blueprint(relatorio_bp)
    app.register_blueprint(anexo_bp)
    

    @app.route("/")
    def home():
        return {
            "status": "ok",
            "message": "NinjaFinance API funcionando!"
        }
    return app
