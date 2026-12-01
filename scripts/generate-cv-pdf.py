#!/usr/bin/env python3
"""Generate the downloadable one-page CV PDF using only Python's standard library."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "public" / "cv-oswaldo-montes.pdf"
PHOTO = ROOT / "public" / "author.jpg"
PAGE_W, PAGE_H = 595.28, 841.89  # A4, points
RAIL_W = 168

INK = (0.118, 0.149, 0.137)
MUTED = (0.38, 0.427, 0.4)
DARK = (0.125, 0.165, 0.141)
GREEN = (0.78, 0.953, 0.42)
PALE = (0.914, 0.937, 0.886)
WHITE = (1, 1, 1)

commands = []


def rgb(color):
    return " ".join(f"{channel:.3f}" for channel in color)


def rect(x, top, width, height, color):
    y = PAGE_H - top - height
    commands.append(f"{rgb(color)} rg {x:.2f} {y:.2f} {width:.2f} {height:.2f} re f")


def line(x1, top1, x2, top2, color, width=0.6):
    commands.append(
        f"{rgb(color)} RG {width:.2f} w {x1:.2f} {PAGE_H - top1:.2f} m "
        f"{x2:.2f} {PAGE_H - top2:.2f} l S"
    )


def pdf_string(value):
    raw = value.encode("cp1252", errors="replace")
    return raw.replace(b"\\", b"\\\\").replace(b"(", b"\\(").replace(b")", b"\\)").decode("cp1252")


def text(x, top, value, size=9, font="F1", color=INK):
    baseline = PAGE_H - top - size
    commands.append(
        f"BT /{font} {size:.2f} Tf {rgb(color)} rg 1 0 0 1 {x:.2f} {baseline:.2f} Tm "
        f"({pdf_string(value)}) Tj ET"
    )


def wrap(value, max_width, size):
    words = value.split()
    rows = []
    row = ""
    for word in words:
        candidate = f"{row} {word}".strip()
        if row and len(candidate) * size * 0.49 > max_width:
            rows.append(row)
            row = word
        else:
            row = candidate
    if row:
        rows.append(row)
    return rows


def paragraph(x, top, value, max_width, size=8.6, line_height=12, color=MUTED, bullet=False):
    prefix = "• " if bullet else ""
    rows = wrap(value, max_width - (10 if bullet else 0), size)
    for index, row in enumerate(rows):
        text(x + (0 if index == 0 else 10 if bullet else 0), top, prefix + row if index == 0 else row,
             size=size, color=color)
        top += line_height
    return top


def section_title(x, top, label, color):
    text(x, top, label.upper(), size=8.2, font="F2", color=color)
    return top + 17


def draw_photo():
    image_x, image_top, image_w, image_h = 32, 36, 104, 78
    image_y = PAGE_H - image_top - image_h
    commands.append(
        f"q {image_w:.2f} 0 0 {image_h:.2f} {image_x:.2f} {image_y:.2f} cm /Im1 Do Q"
    )
    commands.append(
        f"{rgb(GREEN)} RG 1.40 w {image_x:.2f} {image_y:.2f} {image_w:.2f} {image_h:.2f} re S"
    )


def experience_block(top, company, title, dates, bullets):
    right = PAGE_W - 27
    text(196, top, company, size=9.5, font="F2", color=INK)
    dates_width = len(dates) * 4.2
    text(right - dates_width, top + 1, dates, size=7.7, font="F1", color=MUTED)
    top += 13
    text(196, top, title, size=8.1, color=MUTED)
    top += 13
    for item in bullets:
        top = paragraph(199, top, item, right - 199, size=8.15, line_height=10.3, bullet=True)
        top += 2
    return top + 6


def build_page():
    rect(0, 0, RAIL_W, PAGE_H, DARK)
    rect(RAIL_W, 0, PAGE_W - RAIL_W, PAGE_H, WHITE)
    draw_photo()

    sx = 21
    rail_width = RAIL_W - 42
    y = section_title(sx, 133, "Contact", GREEN)
    y = paragraph(sx, y, "info@oswaldomontes.com", rail_width, size=7.8, line_height=11, color=WHITE) + 5
    y = paragraph(sx, y, "linkedin.com/in/oswaldomontes", rail_width, size=7.8, line_height=11, color=WHITE) + 5
    y = paragraph(sx, y, "github.com/ingoswaldo", rail_width, size=7.8, line_height=11, color=WHITE) + 5
    y = paragraph(sx, y, "oswaldomontes.com", rail_width, size=7.8, line_height=11, color=WHITE) + 5
    text(sx, y, "Colombia", size=7.8, color=WHITE)

    y = section_title(sx, 300, "Core skills", GREEN)
    for skill in ["PHP · Laravel", "Ruby · Ruby on Rails", "SQL · Data modeling", "Vue · React", "REST APIs · Integrations", "Automated testing", "Elasticsearch"]:
        y = paragraph(sx, y, skill, rail_width, size=7.8, line_height=12, color=WHITE)

    y = section_title(sx, 440, "Education", GREEN)
    text(sx, y, "Systems Engineering", size=8.4, font="F2", color=WHITE)
    text(sx, y + 14, "Bachelor’s degree", size=7.8, color=WHITE)
    paragraph(sx, y + 27, "Corporación Universitaria del Caribe · CECAR", rail_width,
              size=7.5, line_height=10.5, color=WHITE)

    mx = 196
    text(mx, 44, "OSWALDO", size=29, font="F2", color=INK)
    text(mx, 75, "MONTES", size=29, font="F2", color=INK)
    text(mx, 116, "LARAVEL DEVELOPER", size=9.3, font="F2", color=(0.325, 0.435, 0.216))
    text(mx, 131, "Backend-focused full-stack engineer", size=9, color=MUTED)
    line(mx, 153, PAGE_W - 27, 153, PALE, 1.4)

    y = section_title(mx, 171, "Profile", (0.325, 0.435, 0.216))
    summary = (
        "Backend-focused software engineer with full-stack experience building and maintaining web products. "
        "Strong in PHP and Laravel, with Ruby on Rails experience and hands-on work across APIs, integrations, "
        "data modeling, automated testing, Vue, and React."
    )
    y = paragraph(mx, y, summary, PAGE_W - mx - 29, size=8.5, line_height=12)
    y += 16

    y = section_title(mx, y, "Experience", (0.325, 0.435, 0.216))
    y = experience_block(y, "Solvo Global", "Software Engineer", "2025 — Present", [
        "Built a Laravel application from scratch for creating remodeling quotes.",
        "Maintained Vue applications and delivered ongoing product improvements.",
    ])
    y = experience_block(y, "Adwise", "Full Stack Developer · Omaflow", "2024", [
        "Modernized a Laravel commerce API and added automated tests.",
        "Added an Elasticsearch audit trail to identify who or what changed an order.",
    ])
    y = experience_block(y, "Koombea", "Mid Backend Developer", "2021 — 2024", [
        "Built a Ruby on Rails social platform for trust professionals, organized around their universities.",
        "Maintained CurbsideSOS, a Ruby on Rails and Vue product, and improved map rendering for large service areas.",
    ])

    y += 3
    y = section_title(mx, y, "Earlier experience", (0.325, 0.435, 0.216))
    paragraph(mx, y, "Web Developer · Creativos Tecnológicos IT, OnlinePayCaribe, CECAR, Zuomy Software, and Fundimur · 2014–2021",
              PAGE_W - mx - 29, size=8.2, line_height=11)


def pdf_object(number, body):
    return f"{number} 0 obj\n".encode() + body + b"\nendobj\n"


def write_pdf():
    build_page()
    stream = ("\n".join(commands) + "\n").encode("cp1252", errors="replace")
    jpeg = PHOTO.read_bytes()
    objects = [None] * 8
    objects[1] = pdf_object(1, b"<< /Type /Catalog /Pages 2 0 R >>")
    objects[2] = pdf_object(2, b"<< /Type /Pages /Kids [7 0 R] /Count 1 >>")
    objects[3] = pdf_object(3, b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>")
    objects[4] = pdf_object(4, b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>")
    objects[5] = pdf_object(5, b"<< /Type /XObject /Subtype /Image /Width 1024 /Height 768 /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length "
                            + str(len(jpeg)).encode() + b" >>\nstream\n" + jpeg + b"\nendstream")
    objects[6] = pdf_object(6, b"<< /Length " + str(len(stream)).encode() + b" >>\nstream\n" + stream + b"endstream")
    objects[7] = pdf_object(7, b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595.28 841.89] "
                            b"/Resources << /Font << /F1 3 0 R /F2 4 0 R >> /XObject << /Im1 5 0 R >> >> /Contents 6 0 R >>")

    output = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = [0] * len(objects)
    for number in range(1, len(objects)):
        offsets[number] = len(output)
        output.extend(objects[number])
    xref_offset = len(output)
    output.extend(f"xref\n0 {len(objects)}\n".encode())
    output.extend(b"0000000000 65535 f \n")
    for offset in offsets[1:]:
        output.extend(f"{offset:010d} 00000 n \n".encode())
    output.extend(f"trailer\n<< /Size {len(objects)} /Root 1 0 R >>\nstartxref\n{xref_offset}\n%%EOF\n".encode())
    OUTPUT.write_bytes(output)


if __name__ == "__main__":
    write_pdf()
    print(f"Wrote {OUTPUT}")
