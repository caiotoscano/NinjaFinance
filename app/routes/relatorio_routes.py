from io import BytesIO
from datetime import datetime

from flask import Blueprint, Response, g
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from app.middlewares.auth_middleware import token_required
from app.services.dashboard_service import DashboardService


relatorio_bp = Blueprint(
    "relatorio",
    __name__,
    url_prefix="/relatorios"
)


@relatorio_bp.route("/resumo-financeiro-pdf", methods=["GET"])
@token_required
def resumo_financeiro_pdf():
    buffer = BytesIO()

    pdf = canvas.Canvas(buffer, pagesize=A4)

    largura, altura = A4

    id_usuario = g.usuario_autenticado["id_usuario"]

    dashboard_service = DashboardService()

    resumo = dashboard_service.resumo_financeiro(id_usuario)

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, altura - 50, "Relatório Financeiro - NinjaFinance")

    pdf.setFont("Helvetica", 10)
    pdf.drawString(
        50,
        altura - 75,
        f"Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}"
    )
    pdf.drawString(50, altura - 90, f"Usuário ID: {id_usuario}")

    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(50, altura - 130, "Resumo financeiro")

    pdf.setFont("Helvetica", 11)
    pdf.drawString(50, altura - 160, f"Saldo total: R$ {resumo['saldo_total']:.2f}")
    pdf.drawString(50, altura - 180, f"Total de receitas: R$ {resumo['total_receitas']:.2f}")
    pdf.drawString(50, altura - 200, f"Total de despesas: R$ {resumo['total_despesas']:.2f}")
    pdf.drawString(50, altura - 220, f"Quantidade de transações: {resumo['quantidade_transacoes']}")

    pdf.showPage()
    pdf.save()

    buffer.seek(0)

    return Response(
        buffer.getvalue(),
        mimetype="application/pdf",
        headers={
            "Content-Disposition": "attachment;filename=resumo_financeiro.pdf"
        }
    )
