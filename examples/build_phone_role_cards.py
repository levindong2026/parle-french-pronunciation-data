"""Build the A1-A2 telephone role cards. Requires ReportLab."""

from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph
import reportlab


ALPHABET = "https://getparle.app/blog/french-alphabet-pronunciation/"
TIME = "https://getparle.app/videos/ask-and-tell-time-in-french/"
LICENSE = "https://creativecommons.org/licenses/by/4.0/"
OUTPUT = Path(__file__).resolve().parents[1] / "docs/atelier/telephone/cartes-telephone-a1-a2.pdf"

PAGES = (
    {
        "heading": "La lettre O ou le chiffre zéro ?",
        "intro": "Vous téléphonez pour vérifier un code de retrait. Lisez seulement votre carte.",
        "caller": (
            "Vous avez noté le code <b>H?5L</b>. Le caractère entre H et 5 manque.",
            "Demandez : « Après le H, c’est la lettre O ou le chiffre zéro ? » "
            "Relisez ensuite le code complet et demandez : « C’est bien ça ? »",
        ),
        "receiver": (
            "Le code du premier appel est <b>H05L</b>. Dites « C’est le chiffre zéro », "
            "puis écoutez les quatre caractères avant de confirmer.",
            "Si votre partenaire dit « la lettre O », redonnez le caractère attendu "
            "et faites-lui relire le code.",
        ),
        "replay": "Inversez les rôles. La personne qui appelle note M?R2. L’accueil choisit "
                  "la lettre O ou le chiffre zéro en secret. Vérifiez le nouveau code.",
        "model_label": "Écouter les noms des lettres chez Parle",
        "model_url": ALPHABET,
    },
    {
        "heading": "La salle ou l’heure ?",
        "intro": "Vous vérifiez un rendez-vous par téléphone. Lisez seulement votre carte.",
        "caller": (
            "Votre note indique <b>jeudi, salle B12, heure manquante</b>.",
            "Demandez : « Vous pouvez répéter l’heure, s’il vous plaît ? » Puis dites le jour, la salle et l’heure "
            "pour faire confirmer les trois détails.",
        ),
        "receiver": (
            "Le rendez-vous est <b>jeudi à 16 h 30, salle B12</b>.",
            "Au premier tour, répétez seulement l’heure : « À seize heures trente. » "
            "Écoutez ensuite les trois détails et confirmez-les ou corrigez le détail erroné.",
        ),
        "replay": "Inversez les rôles. La personne qui appelle connaît vendredi à 15 h 15 "
                  "mais pas la salle. L’accueil choisit la salle C8 ou C18 en secret.",
        "model_label": "Écouter une question sur l’heure chez Parle",
        "model_url": TIME,
    },
)

WIDTH, HEIGHT = A4
LEFT = 47
RIGHT = WIDTH - LEFT
INK = HexColor("#192426")
MUTED = HexColor("#3a4a4c")
RULE = HexColor("#9aaba9")
ACCENT = HexColor("#064849")


def build_pdf(output):
    fonts = Path(reportlab.__file__).parent / "fonts"
    pdfmetrics.registerFont(TTFont("RoleText", str(fonts / "Vera.ttf")))
    pdfmetrics.registerFont(TTFont("RoleBold", str(fonts / "VeraBd.ttf")))
    pdfmetrics.registerFontFamily("RoleText", normal="RoleText", bold="RoleBold")
    normal = ParagraphStyle("role", fontName="RoleText", fontSize=13, leading=20,
                            textColor=INK, alignment=TA_LEFT)
    pdf = canvas.Canvas(str(output), pagesize=A4, invariant=True)
    pdf.setTitle("Deux appels en français : cartes à découper")
    pdf.setAuthor("Parle · Tingnova Inc.")
    pdf.setSubject("Deux jeux de rôle de français langue étrangère A1-A2")

    def line(text, y, *, size=12, bold=False, color=INK):
        pdf.setFont("RoleBold" if bold else "RoleText", size)
        pdf.setFillColor(color)
        pdf.drawString(LEFT, y, text)

    def paragraph(text, y):
        content = Paragraph(text, normal)
        _, height = content.wrap(RIGHT - LEFT, HEIGHT)
        content.drawOn(pdf, LEFT, y - height)
        return y - height

    def role(label, parts, y, lower_bound):
        line(label, y, size=16, bold=True, color=ACCENT)
        y -= 22
        for part in parts:
            y = paragraph(part, y) - 10
        if y < lower_bound:
            raise ValueError(f"Text overflows its card: {label}")

    for number, page in enumerate(PAGES, 1):
        line("PARLE  /  ATELIER DE FRANÇAIS A1-A2", 790, size=10, bold=True, color=ACCENT)
        line(page["heading"], 747, size=26, bold=True)
        paragraph(page["intro"], 724)
        role("Carte A · Vous appelez", page["caller"], 655, 465)
        line("Ma note après l’appel", 495, size=11, color=MUTED)
        pdf.setStrokeColor(RULE)
        pdf.line(LEFT, 470, RIGHT, 470)

        pdf.setDash(4, 4)
        pdf.line(LEFT, 434, RIGHT, 434)
        pdf.setDash()
        line("Découper ici", 416, size=10, color=MUTED)

        role("Carte B · Vous êtes à l’accueil", page["receiver"], 381, 217)
        pdf.setStrokeColor(RULE)
        pdf.line(LEFT, 216, RIGHT, 216)
        line("Deuxième appel · Échangez les rôles", 187, size=14, bold=True, color=ACCENT)
        if paragraph(page["replay"], 172) < 89:
            raise ValueError("Replay directions overlap the reference link")

        label = page["model_label"]
        line(label, 76, bold=True, color=ACCENT)
        pdf.linkURL(page["model_url"], (LEFT, 73, LEFT + pdfmetrics.stringWidth(label, "RoleBold", 12), 87))
        attribution = "Parle · Tingnova Inc. · Exemples fictifs · CC BY 4.0"
        line(attribution, 43, size=9, color=MUTED)
        pdf.linkURL(LICENSE, (LEFT, 40, LEFT + pdfmetrics.stringWidth(attribution, "RoleText", 9), 52))
        pdf.setFont("RoleBold", 10)
        pdf.drawRightString(RIGHT, 43, f"{number} / {len(PAGES)}")
        pdf.showPage()

    pdf.save()


if __name__ == "__main__":
    build_pdf(OUTPUT)
