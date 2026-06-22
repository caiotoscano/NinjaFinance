#criação da rota para acessar logs do sistema
from flask import Blueprint, Response, request
from xml.etree.ElementTree import Element, SubElement, tostring
from xml.dom import minidom
from app.database.mongo_connection import get_mongo_database
from app.middlewares.auth_middleware import token_required


log_bp = Blueprint(
    "logs",
    __name__,
    url_prefix = "/logs"
)

@log_bp.route("", methods = ["GET"])
@token_required
def listar_logs():
    db = get_mongo_database()
    logs = list(
        db.logs.find().sort("timestamp", -1).limit(20)
    )
    for log in logs:
        log["_id"] = str(log["_id"])
        log["timestamp"] = str(log["timestamp"])
    return {
        "status": "success",
        "data": logs
    }, 200

@log_bp.route("/exportar-xml", methods = ["GET"])
@token_required
def exportar_logs_xml():
    db = get_mongo_database()
    usuario_filtro = request.args.get("usuario")
    filtro = {}
    if usuario_filtro:
        filtro["usuario"] = usuario_filtro
    logs = list(db.logs.find(filtro).sort("timestamp", -1))
    root = Element("logs")
    for index, log in enumerate(logs, start = 1):
        evento = SubElement(root, "evento", id = str(index))
        SubElement(evento, "usuario").text = str(log.get("usuario", "anonimo"))
        SubElement(evento, "acao").text = str(log.get("metodo", log.get("acao", "")))
        SubElement(evento, "descricao").text = str(log.get("endpoint", ""))
        SubElement(evento, "data_hora").text = str(log.get("timestamp", ""))
        SubElement(evento, "tipo_evento").text = str(log.get("tipo_evento", ""))
        SubElement(evento, "ip_origem").text = str(log.get("ip_origem", ""))

        dados_vinculados = SubElement(evento, "dados_vinculados")
        SubElement(dados_vinculados, "status_code").text = str(
            log.get("status_code", log.get("statuts_code", ""))
        )
        SubElement(dados_vinculados, "tempo_resposta_ms").text = str(log.get("tempo_resposta_ms", ""))

    xml_bruto = tostring(root, encoding = "utf-8")
    xml_formatado = minidom.parseString(xml_bruto).toprettyxml(
        indent = "    ",
        encoding = "utf-8"
    )

    return Response(
        xml_formatado,
        mimetype = "application/xml",
        headers = {
            "Content-Disposition": "attachment;filename=logs_ninjafinance.xml"
        }
    )


        
