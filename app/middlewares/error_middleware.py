#registrando tratamento dos erros
from flask import jsonify

def register_error_handlers(app):
    @app.errorhandler(ValueError)
    def handle_value_error(error):
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 400
    @app.errorhandler(Exception)
    def handle_generic_error(error):
        return jsonify({
            "status": "error",
            "message": "Erro interno no servidor.",
            "details": str(error)
        }), 500