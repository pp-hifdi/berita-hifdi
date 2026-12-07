#!/usr/bin/env python3
"""Rakit article-114 (Advokasi: JKN kritis, suntikan dana lawan reformasi pembiayaan).

Naskah kiriman: ~/workspace/artikel-jkn-kritis/naskah-final.md (Repil Ansen, Pengurus Pusat HIFDI).
Jalankan: python3 scripts/build-article-114.py
Lalu:     python3 scripts/seo_refresh.py && python3 scripts/validate_seo.py
"""
from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "article-113" / "index.html"
OUT = ROOT / "article-114" / "index.html"
NASKAH = pathlib.Path("/home/hermes/workspace/artikel-jkn-kritis/naskah-final.md")

TITLE = "JKN Kritis, Minta Disuntik: Sampai Kapan Suntikan Dana Menjadi Solusi?"
DEK = ("Reformasi pembiayaan dan penguatan layanan primer tidak bisa lagi ditunda. Dana "
       "Rp20 triliun sudah dikucurkan, tetapi dana tahap pertama habis dipakai membayar klaim "
       "dalam hitungan pekan.")
DESC = ("Opini Repil Ansen, Pengurus Pusat HIFDI: dana Rp20 triliun untuk BPJS Kesehatan belum "
        "menyelesaikan persoalan. Kapitasi, insentif Prolanis, dan peta jalan pembiayaan JKN "
        "harus dibenahi, bukan hanya disuntik dana.")
HERO = "article-114-jkn-hero.jpg"
OG = "article-114-og.jpg"
DATE_ID = "7 Desember 2026"
BYLINE = "Repil Ansen"
BYLINE_ROLES = "Pengurus Pusat Himpunan Fasyankes Dokter Indonesia (HIFDI)"
KATEGORI = "Advokasi"
KATEGORI_SLUG = "advokasi"

SOURCES = [
    ("ANTARA, &ldquo;Dana Rp20 triliun untuk BPJS cair bertahap Oktober-November&rdquo;, "
     "28 September 2026",
     "https://www.antaranews.com/berita/5762165/dana-rp20-triliun-untuk-bpjs-cair-bertahap-oktober-november"),
    ("Bloomberg Technoz, &ldquo;Bantuan JKN Rp10 T: Rp5,1 T Telah Diserap, November Ada "
     "Tambahan&rdquo;, 28 Oktober 2026 (dana diterima 14 Oktober, dipakai membayar klaim faskes)",
     "https://www.bloombergtechnoz.com/detail-news/126012/bantuan-jkn-rp10-t-rp5-1-t-telah-diserap-november-ada-tambahan"),
    ("Center for Health Policy and Management UGM, ringkasan Peraturan Menteri Kesehatan "
     "Nomor 3 Tahun 2023 tentang standar tarif pelayanan kesehatan (kapitasi FKTP)",
     "https://chpm.fkkmk.ugm.ac.id/permenkes-nomor-3-tahun-2023-tentang-standar-tarif-pelayanan-kesehatan-dalam-penyelenggaraan-jaminan-kesehatan"),
    ("Berita HIFDI, &ldquo;Negara Membayar Rp7,2 Triliun untuk Strok, tapi Skriningnya Baru "
     "Menyentuh Puskesmas&rdquo;, 20 November 2026",
     "https://berita.hifdi.id/article-113/"),
]

EXTRA_CSS = """
.author-box { display: block; margin: 40px 0 0; padding: 18px 22px; background: #F7F7F5; border-left: 3px solid #1B4028; border-radius: 6px; font-size: 14px; line-height: 1.68; color: #4A534C; }
.author-box b { color: #1B4028; }
"""


def parse_naskah() -> tuple[str, str, list[str]]:
    raw = NASKAH.read_text(encoding="utf-8").strip()
    blocks = [b.strip() for b in re.split(r"\n\s*\n", raw) if b.strip()]
    return blocks[0].lstrip("# ").strip(), blocks[1], blocks[2:]


def esc(s: str) -> str:
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    out = []
    open_q = True
    for ch in s:
        if ch == '"':
            out.append("&ldquo;" if open_q else "&rdquo;")
            open_q = not open_q
        else:
            out.append(ch)
    return "".join(out)


def quote_html(b: str) -> str:
    parts = [ln.lstrip("> ").strip() for ln in b.split("\n")]
    parts = [p for p in parts if p]
    return f"<blockquote><p>&ldquo;{esc(' '.join(parts))}&rdquo;</p></blockquote>"


def body_html(blocks: list[str]) -> str:
    out = []
    for b in blocks:
        if b.startswith("## "):
            out.append(f"<h2>{esc(b[3:].strip())}</h2>")
        elif b.startswith(">"):
            out.append(quote_html(b))
        else:
            out.append(f"<p>{esc(b)}</p>")
    out.append('<div class="author-box"><b>Tentang penulis.</b> Repil Ansen adalah Pengurus Pusat '
               'Himpunan Fasyankes Dokter Indonesia (HIFDI).</div>')
    return "\n\n".join(out)


def base_css() -> str:
    raw = SRC.read_text(encoding="utf-8")
    start = raw.index("<style>")
    end = raw.rindex("</style>")
    return raw[start:end].replace("<style>", "").replace("</style>", "").strip()


def main() -> None:
    title, dek, blocks = parse_naskah()
    assert title == TITLE, f"judul naskah berbeda: {title}"
    assert dek == DEK, "dek naskah berbeda dari konstanta"
    body = body_html(blocks)
    sources_html = "\n".join(
        f'<li>{text}. <a href="{url}">{url}</a></li>' for text, url in SOURCES
    )
    html = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE} - HIFDI">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="https://berita.hifdi.id/images/{OG}">
<meta property="og:type" content="article">
<title>{TITLE} - HIFDI</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=DM+Sans:wght@300;400;500&family=DM+Mono:wght@400&display=swap" rel="stylesheet">
<style>
{base_css()}
{EXTRA_CSS}
</style>
</head>
<body>
<header>
<div class="header-inner">
<a class="header-left" href="https://hifdi.id">
<img class="header-logo" src="../images/logo-hifdi.png" alt="Logo HIFDI">
<span class="header-brand-name">Berita HIFDI</span>
</a>
<a class="back-link" href="../">&larr; Kembali ke Portal</a>
</div>
</header>
<div class="article-container">
<span class="article-category">{KATEGORI}</span>
<h1 class="article-title">{TITLE}</h1>
<div class="article-subtitle">&ldquo;{DEK}&rdquo;</div>
<div class="article-meta">
<span>{DATE_ID}</span>
<span>{KATEGORI}</span>
</div>
<img class="featured-image" src="../images/{HERO}" alt="Kartu opini Berita HIFDI: JKN Kritis, Minta Disuntik, dengan tiga angka, Rp20 triliun dana tambahan, Rp10 triliun tahap pertama, dan kapitasi FKTP Rp3.600 sampai Rp16.000 per peserta.">
<p class="featured-caption">Kartu opini Berita HIFDI: tiga angka yang menjadi pijakan tulisan ini. Desain: Berita HIFDI.</p>
<div class="byline">
<div class="byline-name">{BYLINE}</div>
<div class="byline-roles">{BYLINE_ROLES}</div>
</div>
<div class="article-body">{body}
<div class="sources-box">
<div class="sources-title">Referensi</div>
<ul>
{sources_html}
</ul>
</div>
</div>
</div>
<div class="article-footer">
<a class="back-to-portal" href="../">&larr; Kembali ke Portal Berita</a>
</div>
</div>
<footer>
<p>&copy; 2026 Himpunan Fasyankes Dokter Indonesia (HIFDI) &nbsp;|&nbsp; <a href="https://hifdi.id">hifdi.id</a> &nbsp;|&nbsp; <a href="https://academy.hifdi.id">academy.hifdi.id</a></p>
</footer>
</body>
</html>
"""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} | {len(re.sub(r'<[^>]+>', ' ', body).split())} kata badan")


if __name__ == "__main__":
    main()
