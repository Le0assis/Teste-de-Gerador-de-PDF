from flask import Flask, render_template, request, send_file
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
import io
import base64
from PDF.generate import adicionar_cabecalho_rodape


app = Flask(__name__)

@app.route("/")
def index():
    return render_template("form.html")

@app.route("/gerar", methods=["POST"])
def gerar_pdf():

    name = request.form["nome"]
    assinatura_base64 = request.form["assinatura"]
    
    
    assinatura_base64 = assinatura_base64.split(",")[1]
    assinatura_bytes  = base64.b64decode(assinatura_base64)

    with open("assinatura.png", "wb") as f:
        f.write(assinatura_bytes)

    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        topMargin=4*cm,
        bottomMargin=3*cm
    )

    elementos = []
    styles = getSampleStyleSheet()

    texto = f"""Eu {name} declaro que fui submetido(a) ao
            exame de imagem, com uso de contraste, conforme solicitação médica.
            Estou ciente que, de acordo com as condutas médicas e protocolos de radiologia, além do
            médico solicitante, também é de responsabilidade do médico radiologista indicar a
            utilização de contraste, a fim de garantir uma melhor definição das imagens e um
            diagnóstico preciso."""

    elementos.append(Paragraph(texto, styles["Normal"]))
    elementos.append(Spacer(1, 2*cm))

    doc.build(
        elementos,
        onFirstPage=adicionar_cabecalho_rodape,
        onLaterPages=adicionar_cabecalho_rodape
        )

    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="documento.pdf",
        mimetype="application/pdf"
    )


if __name__ == "__main__":
    app.run(debug=True)


