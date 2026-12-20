from io import BytesIO
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


GREEN = colors.HexColor("#16866A")
NAVY = colors.HexColor("#164E63")
LIGHT = colors.HexColor("#F0F7F5")
GREY = colors.HexColor("#667788")


def create_checklist_pdf(scheme, checked_documents):

    buffer = BytesIO()

    pdf = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        leftMargin=40,
        rightMargin=40,
        topMargin=110,
        bottomMargin=55
    )

    logo_path = (
        Path(__file__).resolve().parent.parent
        / "frontend"
        / "assets"
        / "logo.webp"
    )

    title_style = ParagraphStyle(
        "Title",
        fontName="Helvetica-Bold",
        fontSize=25,
        leading=30,
        textColor=NAVY
    )

    heading_style = ParagraphStyle(
        "Heading",
        fontName="Helvetica-Bold",
        fontSize=15,
        leading=20,
        textColor=GREEN
    )

    body_style = ParagraphStyle(
        "Body",
        fontName="Helvetica",
        fontSize=11,
        leading=16,
        textColor=NAVY,
        spaceAfter=8
    )

    def header_footer(canvas, doc):

        width, height = A4

        canvas.setFillColor(GREEN)
        canvas.rect(0, height - 8, width, 8, fill=1, stroke=0)

        if logo_path.exists():

            canvas.drawImage(
                str(logo_path),
                40,
                height - 92,
                width=200,
                height=67,
                preserveAspectRatio=True,
                mask="auto"
            )

        canvas.setStrokeColor(LIGHT)
        canvas.line(40, height - 99, width - 40, height - 99)

        canvas.setFont("Helvetica", 9)
        canvas.setFillColor(GREY)

        canvas.drawString(
            40,
            28,
            "JanSetu AI | Citizen Assistance"
        )

        canvas.drawRightString(
            width - 40,
            28,
            f"Page {doc.page}"
        )

    documents = scheme.get("documents", [])

    checked = set(checked_documents)

    ready = sum(
        index in checked
        for index in range(len(documents))
    )

    story = []

    story.append(
        Paragraph("Document Checklist", title_style)
    )

    story.append(Spacer(1, 12))

    story.append(
        Paragraph(
            escape(scheme["name"]),
            heading_style
        )
    )

    story.append(Spacer(1, 12))

    story.append(
        Paragraph(
            f"<b>Documents ready:</b> {ready} of {len(documents)}",
            body_style
        )
    )

    story.append(Spacer(1, 12))

    rows = [
        ["Required Document", "Status"]
    ]

    for index, document in enumerate(documents):

        status = "READY" if index in checked else "PENDING"

        rows.append([
            Paragraph(escape(document), body_style),
            status
        ])

    table = Table(
        rows,
        colWidths=[385, 130],
        repeatRows=1
    )

    table.setStyle(TableStyle([

        ("BACKGROUND", (0, 0), (-1, 0), GREEN),

        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),

        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, LIGHT]),

        ("VALIGN", (0, 0), (-1, -1), "TOP"),

        ("ALIGN", (1, 1), (1, -1), "CENTER"),

        ("TOPPADDING", (0, 0), (-1, -1), 12),

        ("BOTTOMPADDING", (0, 0), (-1, -1), 12)

    ]))

    for index in range(len(documents)):

        status_color = GREEN if index in checked else GREY

        table.setStyle(TableStyle([

            ("TEXTCOLOR", (1, index + 1),
             (1, index + 1), status_color)

        ]))

    story.append(table)

    story.append(Spacer(1, 20))

    story.append(
        Paragraph("Application Guidance", heading_style)
    )

    story.append(
        Paragraph(
            "Prepare the required documents and verify "
            "the latest requirements before applying.",
            body_style
        )
    )

    official_url = scheme.get("official_url", "")

    if official_url.startswith(("https://", "http://")):

        safe_url = escape(
            official_url,
            {'"': '&quot;'}
        )

        story.append(
            Paragraph(
                f'<link href="{safe_url}" color="#16866A">'
                'Open Official Government Website'
                '</link>',
                body_style
            )
        )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph(
            "<b>Disclaimer:</b> This checklist provides "
            "preliminary guidance. Confirm all requirements "
            "with the official government authority.",
            body_style
        )
    )

    pdf.build(
        story,
        onFirstPage=header_footer,
        onLaterPages=header_footer
    )

    return buffer.getvalue()