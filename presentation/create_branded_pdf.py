from __future__ import annotations

import argparse
import html
import re
import unicodedata
from io import BytesIO
from pathlib import Path

try:
    import qrcode
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER, TA_LEFT
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.units import cm
    from reportlab.platypus import Image, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
except ImportError as exc:
    raise SystemExit(
        "Missing dependency. Install the PDF dependencies with:\n"
        "  python -m pip install reportlab qrcode[pil]\n"
        f"Original error: {exc}"
    ) from exc


DEFAULT_PRIMARY = "#17110d"
DEFAULT_ACCENT = "#d84b22"
DEFAULT_GOLD = "#e5b949"
DEFAULT_SOFT = "#fff8f5"
DEFAULT_MUTED = "#555555"


def normalize_space(value: str) -> str:
    return " ".join((value or "").split())


def slugify(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value or "")
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", ascii_text).strip("-").lower()
    return slug or "presentation"


def place_label(city: str, country: str) -> str:
    if city and country:
        return f"{city}, {country}"
    return city or country or "votre marché"


def hex_color(value: str, fallback: str) -> colors.HexColor:
    raw = normalize_space(value) or fallback
    if not raw.startswith("#"):
        raw = f"#{raw}"
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", raw):
        raw = fallback
    return colors.HexColor(raw)


def make_qr_image(site_url: str, size: float = 3.2 * cm) -> Image | None:
    if not site_url:
        return None

    qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=8, border=2)
    qr.add_data(site_url)
    qr.make(fit=True)
    image = qr.make_image(fill_color="black", back_color="white")
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    buffer.seek(0)
    return Image(buffer, width=size, height=size)


def paragraph(text: str, style: ParagraphStyle) -> Paragraph:
    return Paragraph(html.escape(text), style)


def link_paragraph(site_url: str, style: ParagraphStyle) -> Paragraph:
    if not site_url:
        return Paragraph("Lien à ajouter après mise en ligne.", style)
    escaped_url = html.escape(site_url, quote=True)
    return Paragraph(f'<a href="{escaped_url}">{html.escape(site_url)}</a>', style)


def create_styles(primary: colors.HexColor, accent: colors.HexColor, gold: colors.HexColor, muted: colors.HexColor):
    base = getSampleStyleSheet()
    return {
        "eyebrow": ParagraphStyle(
            "Eyebrow",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=8,
            leading=11,
            textColor=gold,
            alignment=TA_CENTER,
            uppercase=True,
            spaceAfter=4,
        ),
        "hero_title": ParagraphStyle(
            "HeroTitle",
            parent=base["Title"],
            fontName="Helvetica-Bold",
            fontSize=28,
            leading=32,
            textColor=colors.white,
            alignment=TA_CENTER,
            spaceAfter=8,
        ),
        "hero_subtitle": ParagraphStyle(
            "HeroSubtitle",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=12,
            leading=17,
            textColor=colors.white,
            alignment=TA_CENTER,
        ),
        "section_label": ParagraphStyle(
            "SectionLabel",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=8,
            leading=10,
            textColor=accent,
            spaceAfter=6,
        ),
        "h2": ParagraphStyle(
            "H2",
            parent=base["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=17,
            leading=21,
            textColor=primary,
            spaceAfter=8,
        ),
        "body": ParagraphStyle(
            "Body",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=10.5,
            leading=15.5,
            textColor=muted,
            spaceAfter=8,
        ),
        "body_strong": ParagraphStyle(
            "BodyStrong",
            parent=base["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=10.5,
            leading=15.5,
            textColor=primary,
            spaceAfter=8,
        ),
        "link": ParagraphStyle(
            "Link",
            parent=base["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=10.2,
            leading=14,
            textColor=accent,
            alignment=TA_LEFT,
        ),
        "small": ParagraphStyle(
            "Small",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=8.4,
            leading=12,
            textColor=muted,
        ),
        "footer": ParagraphStyle(
            "Footer",
            parent=base["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=8,
            leading=11,
            textColor=gold,
            alignment=TA_CENTER,
        ),
    }


def card(title: str, body: str, styles: dict[str, ParagraphStyle]) -> list[Paragraph]:
    return [
        paragraph(title, styles["body_strong"]),
        paragraph(body, styles["small"]),
    ]


def build_pdf(args: argparse.Namespace, output: Path) -> None:
    company_name = normalize_space(args.company_name)
    sector = normalize_space(args.sector)
    city = normalize_space(args.city)
    country = normalize_space(args.country)
    site_url = normalize_space(args.site_url)
    angle = normalize_space(args.angle)
    sender_name = normalize_space(args.sender_name)
    whatsapp = normalize_space(args.whatsapp)
    contact_email = normalize_space(args.contact_email)
    portfolio_url = normalize_space(args.portfolio_url)
    place = place_label(city, country)

    primary = hex_color(args.primary_color, DEFAULT_PRIMARY)
    accent = hex_color(args.accent_color, DEFAULT_ACCENT)
    gold = hex_color(args.gold_color, DEFAULT_GOLD)
    soft = hex_color(args.soft_color, DEFAULT_SOFT)
    muted = hex_color(args.muted_color, DEFAULT_MUTED)
    styles = create_styles(primary, accent, gold, muted)
    footer_contact_style = ParagraphStyle(
        "FooterContact",
        parent=styles["small"],
        textColor=colors.white,
        alignment=TA_CENTER,
    )

    output.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(output),
        pagesize=A4,
        leftMargin=1.45 * cm,
        rightMargin=1.45 * cm,
        topMargin=1.35 * cm,
        bottomMargin=1.2 * cm,
        title=f"Proposition de site - {company_name}",
        author=sender_name or "Steve Mavuela",
    )

    hero = Table(
        [
            [Paragraph("PROPOSITION DE SITE", styles["eyebrow"])],
            [Paragraph(html.escape(company_name), styles["hero_title"])],
            [Paragraph(html.escape(f"{sector} - {place}"), styles["hero_subtitle"])],
        ],
        colWidths=[18.1 * cm],
    )
    hero.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), primary),
                ("BOX", (0, 0), (-1, -1), 0, primary),
                ("TOPPADDING", (0, 0), (-1, -1), 18),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 18),
                ("LEFTPADDING", (0, 0), (-1, -1), 18),
                ("RIGHTPADDING", (0, 0), (-1, -1), 18),
            ]
        )
    )

    qr_image = make_qr_image(site_url)
    link_cells = [
        [
            [
                Paragraph("LIEN DIRECT DU SITE", styles["section_label"]),
                link_paragraph(site_url, styles["link"]),
                paragraph("Le lien et le QR code peuvent être envoyés directement au décideur sur WhatsApp.", styles["small"]),
            ],
            qr_image or paragraph("QR code à générer après ajout du lien final.", styles["small"]),
        ]
    ]
    link_block = Table(link_cells, colWidths=[13.9 * cm, 4.2 * cm])
    link_block.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), soft),
                ("BOX", (0, 0), (-1, -1), 0.8, accent),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("TOPPADDING", (0, 0), (-1, -1), 12),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
                ("LEFTPADDING", (0, 0), (-1, -1), 14),
                ("RIGHTPADDING", (0, 0), (-1, -1), 14),
            ]
        )
    )

    cards = Table(
        [
            [
                card("Clarté", "Présenter l'activité, l'adresse, les offres et les contacts sans ambiguïté.", styles),
                card("Confiance", "Montrer une image plus crédible avant le premier appel ou la première visite.", styles),
                card("Contact", "Guider vite vers WhatsApp, l'appel, la réservation ou la demande d'information.", styles),
            ]
        ],
        colWidths=[5.9 * cm, 5.9 * cm, 5.9 * cm],
        hAlign="LEFT",
    )
    cards.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.white),
                ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#e8ddd8")),
                ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#e8ddd8")),
                ("TOPPADDING", (0, 0), (-1, -1), 10),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
            ]
        )
    )

    flow = [
        hero,
        Spacer(1, 0.42 * cm),
        Paragraph("Pourquoi cette proposition", styles["section_label"]),
        paragraph(
            angle
            or (
                f"J'ai préparé une première démonstration de site pour {company_name}. "
                "L'objectif est de montrer comment une vitrine digitale claire peut donner une meilleure première impression, "
                "rassurer les clients et faciliter la prise de contact."
            ),
            styles["body"],
        ),
        paragraph(
            f"Pour un acteur {sector} à {place}, le site doit surtout aider une personne intéressée à comprendre vite qui contacter, "
            "quoi demander et pourquoi faire confiance.",
            styles["body"],
        ),
        Spacer(1, 0.15 * cm),
        link_block,
        Spacer(1, 0.45 * cm),
        Paragraph("Ce que le site de démonstration met en avant", styles["h2"]),
        cards,
        Spacer(1, 0.45 * cm),
        Paragraph("Prochaine étape", styles["h2"]),
        paragraph(
            "Cette version est une base de discussion. Pour le site final, il faudra intégrer les vrais textes, photos, horaires, "
            "offres prioritaires, contacts et choix de direction de l'entreprise.",
            styles["body"],
        ),
        paragraph(
            "Si la direction se reconnaît dans cette approche, l'étape suivante est un court échange pour valider le contenu, "
            "les pages à créer et le mode de publication officiel.",
            styles["body"],
        ),
        Spacer(1, 0.35 * cm),
        Table(
            [[paragraph(f"{sender_name} | WhatsApp: {whatsapp} | Email: {contact_email}", footer_contact_style)]],
            colWidths=[18.1 * cm],
            style=TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), primary),
                    ("TEXTCOLOR", (0, 0), (-1, -1), colors.white),
                    ("TOPPADDING", (0, 0), (-1, -1), 10),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
                    ("LEFTPADDING", (0, 0), (-1, -1), 12),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                ]
            ),
        ),
    ]

    if portfolio_url:
        flow.append(Spacer(1, 0.12 * cm))
        flow.append(paragraph(f"Portfolio: {portfolio_url}", styles["small"]))

    doc.build(flow)


def write_message(args: argparse.Namespace, output: Path) -> None:
    company_name = normalize_space(args.company_name)
    site_url = normalize_space(args.site_url)
    sender_name = normalize_space(args.sender_name)
    whatsapp = normalize_space(args.whatsapp)
    link_line = f"\n\nLien du site de présentation : {site_url}" if site_url else ""
    message = f"""Bonjour,

Je vous envoie une courte présentation PDF de la proposition de site préparée pour {company_name}.{link_line}

Le site reprend les photos publiques du lieu, présente la cuisine libanaise, facilite l'accès à Ngaliema et prépare les demandes de réservation dans WhatsApp.

Cette démo est une proposition indépendante. Si la direction vous parle, je reste disponible pour vous la présenter rapidement.

{sender_name}
WhatsApp : {whatsapp}
"""
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(message.rstrip() + "\n", encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Create a WhatsApp-ready PDF presentation for a prospect site.")
    parser.add_argument("--company-name", required=True)
    parser.add_argument("--sector", default="entreprise")
    parser.add_argument("--city", default="")
    parser.add_argument("--country", default="")
    parser.add_argument("--site-url", default="")
    parser.add_argument("--angle", default="", help="Optional custom prospecting angle for the PDF intro.")
    parser.add_argument("--sender-name", default="Steve Mavuela")
    parser.add_argument("--whatsapp", default="0833650168")
    parser.add_argument("--portfolio-url", default="https://stevemav.github.io/portfolio/")
    parser.add_argument("--contact-email", default="stevemavuela@gmail.com")
    parser.add_argument("--primary-color", default=DEFAULT_PRIMARY)
    parser.add_argument("--accent-color", default=DEFAULT_ACCENT)
    parser.add_argument("--gold-color", default=DEFAULT_GOLD)
    parser.add_argument("--soft-color", default=DEFAULT_SOFT)
    parser.add_argument("--muted-color", default=DEFAULT_MUTED)
    parser.add_argument("--output", default="", help="PDF output path. Defaults to presentation/<company>-presentation-whatsapp.pdf.")
    parser.add_argument("--message-output", default="", help="WhatsApp text output path. Defaults next to the PDF.")
    parser.add_argument("--no-message", action="store_true", help="Do not write a WhatsApp message text file.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    company_slug = slugify(args.company_name)
    output = Path(args.output) if args.output else Path("presentation") / f"{company_slug}-presentation-whatsapp.pdf"
    message_output = (
        Path(args.message_output)
        if args.message_output
        else output.with_name(f"{company_slug}-message-whatsapp.txt")
    )

    build_pdf(args, output)
    print(f"WhatsApp PDF created: {output.resolve()}")

    if not args.no_message:
        write_message(args, message_output)
        print(f"WhatsApp message created: {message_output.resolve()}")


if __name__ == "__main__":
    main()
