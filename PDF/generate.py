from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def adicionar_cabecalho_rodape(canvas, doc):
    largura, altura = A4

    # Cabeçalho
    canvas.drawImage(
        "cabecalho.png",
        0,
        altura - 3*cm,
        width=21*cm,
        height=3*cm
    )

    # Rodapé
    canvas.drawImage(
        "rodape.png",
        0,
        0,
        width=21*cm,
        height=2*cm
    )


def generate_pdf(name, assinatura_path):

    doc = SimpleDocTemplate(
        "final.pdf",
        pagesize=A4,
        topMargin=4*cm,
        bottomMargin=3*cm
    )

    elementos = []
    styles = getSampleStyleSheet()

    text = f"""
    Eu {name} declaro que fui submetido(a) ao
    exame de imagem, com uso de contraste, conforme solicitação médica.
    Estou ciente que, de acordo com as condutas médicas e protocolos de radiologia, além do
    médico solicitante, também é de responsabilidade do médico radiologista indicar a
    utilização de contraste, a fim de garantir uma melhor definição das imagens e um
    diagnóstico preciso.
    """

    paragrafo = Paragraph(text, styles["Normal"])
    elementos.append(paragrafo)

    elementos.append(Spacer(1, 2*cm))

    assinatura = Image(assinatura_path, width=6*cm, height=2*cm)
    elementos.append(assinatura)

    doc.build(
        elementos,
        onFirstPage=adicionar_cabecalho_rodape,
        onLaterPages=adicionar_cabecalho_rodape
    )

