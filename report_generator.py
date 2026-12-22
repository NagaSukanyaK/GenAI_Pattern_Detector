from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, Preformatted, SimpleDocTemplate, Spacer

PROJECT_TITLE = "GenAI Code Intelligence Platform"


def generate_pdf(record):
    """Take a history record (dict) and return the PDF as bytes."""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, title=PROJECT_TITLE)
    styles = getSampleStyleSheet()
    code_style = styles["Code"]
    code_style.fontSize = 8
    code_style.leading = 10
    code_style.leftIndent = 0
    code_style.backColor = colors.whitesmoke

    def text(value):
        # escape() stops Java generics such as List<String> breaking the PDF
        value = escape(value.replace("**", "")).replace("\n", "<br/>")
        return Paragraph(value, styles["BodyText"])

    def section(title, body):
        story.extend([Spacer(1, 10), Paragraph(title, styles["Heading2"]), body])

    story = [Paragraph(PROJECT_TITLE, styles["Title"]),
             text(f"Analysis ID: {record['id']}\nDate and time: {record['created_at']}")]

    section("Detected Design Pattern", text(record["pattern"]))
    section("Confidence Score", text(record["confidence"]))
    section("AI-Generated Explanation", text(record["explanation"]))
    if record.get("evaluation"):
        section("Code Evaluation Results", text(record["evaluation"]))
    if record.get("recommendation"):
        section("Recommendations", text(record["recommendation"]))
    section("Submitted Java Code",
            Preformatted(record["code"].expandtabs(4), code_style, maxLineLength=95))

    doc.build(story)
    return buffer.getvalue()