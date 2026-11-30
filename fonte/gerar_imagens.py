#!/usr/bin/env python3
"""Gera og-image.jpg (1200x630), apple-touch-icon.png (180) e favicon-32.png na pasta ../site.

As fontes do site (Zilla Slab e Onest) não precisam estar instaladas: o script procura
por elas e, se não achar, usa Bitter e Inter, que têm desenho parecido.
"""
import pathlib
from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = pathlib.Path(__file__).resolve().parent
SAIDA = AQUI.parent / "site"
SAIDA.mkdir(exist_ok=True)

NOME = "Leandro J P Silva"
PROFISSAO = "Hipnoterapeuta Especialista em Ansiedade"
FRASE = "Hipnose clínica para ansiedade, medos e autossabotagem"
CIDADE = "Salvador/BA e online"

CAFE = (43, 22, 14); NOGUEIRA = (97, 64, 49); MADEIRA = (190, 134, 95)
AMBAR = (233, 160, 75); MARFIM = (246, 239, 231); TINTA = (28, 15, 9)

CANDIDATAS_TIT = ["/usr/share/fonts/truetype/google-fonts/ofl/zillaslab/ZillaSlab-SemiBold.ttf",
                  "/usr/share/fonts/truetype/google-fonts/ofl/bitter/Bitter[wght].ttf"]
CANDIDATAS_TXT = ["/usr/share/fonts/truetype/google-fonts/ofl/onest/Onest[wght].ttf",
                  "/usr/share/fonts/opentype/inter/Inter-Medium.otf"]


def fonte(lista, tam, peso=None):
    for c in lista:
        if pathlib.Path(c).exists():
            f = ImageFont.truetype(c, tam)
            if peso:
                try:
                    f.set_variation_by_axes([peso])
                except Exception:
                    pass
            return f
    return ImageFont.load_default()


def brilho(img, cx, cy, raio, cor, forca):
    camada = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(camada).ellipse((cx - raio, cy - raio, cx + raio, cy + raio), fill=cor + (forca,))
    camada = camada.filter(ImageFilter.GaussianBlur(raio * 0.45))
    img.alpha_composite(camada)


def og():
    W, H = 1200, 630
    img = Image.new("RGBA", (W, H), CAFE + (255,))
    cx, cy = 600, 315
    pw, ph = 300, 456
    brilho(img, cx, cy, 300, AMBAR, 110)
    d = ImageDraw.Draw(img)
    # contorno âmbar deslocado, como no site
    x0, y0 = cx - pw // 2, cy - ph // 2
    d.rounded_rectangle((x0 + 14, y0 + 14, x0 + pw + 14, y0 + ph + 14), radius=pw // 2, outline=AMBAR + (200,), width=3)
    foto = Image.open(AQUI / "fotos" / "hero-vertical-nova.jpg").convert("RGB").resize((pw, ph), Image.LANCZOS)
    mask = Image.new("L", (pw * 4, ph * 4), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, pw * 4 - 1, ph * 4 - 1), radius=pw * 2, fill=255)
    mask = mask.resize((pw, ph), Image.LANCZOS)
    img.paste(foto, (x0, y0), mask)

    d = ImageDraw.Draw(img)
    f_nome = fonte(CANDIDATAS_TIT, 46, 650)
    f_prof = fonte(CANDIDATAS_TXT, 21)
    f_frase = fonte(CANDIDATAS_TIT, 27, 500)
    f_sel = fonte(CANDIDATAS_TXT, 21)
    # coluna esquerda
    d.text((60, 210), "Leandro", font=f_nome, fill=MARFIM)
    d.text((60, 262), "J P Silva", font=f_nome, fill=MARFIM)
    d.text((60, 336), "Hipnoterapeuta", font=f_prof, fill=MADEIRA)
    d.text((60, 364), "Especialista em Ansiedade", font=f_prof, fill=MADEIRA)
    # coluna direita
    x = 884
    for i, linha in enumerate(["Hipnose clínica", "para ansiedade, medos", "e autossabotagem"]):
        d.text((x, 200 + i * 36), linha, font=f_frase, fill=MARFIM)
    d.text((x, 322), CIDADE, font=f_prof, fill=MADEIRA)
    selo = "Agende pelo WhatsApp"
    tw = d.textlength(selo, font=f_sel)
    d.rounded_rectangle((x, 372, x + tw + 48, 424), radius=26, fill=AMBAR)
    d.text((x + 24, 384), selo, font=f_sel, fill=TINTA)
    img.convert("RGB").save(SAIDA / "og-image.jpg", quality=86, optimize=True, progressive=True)


def icone(tam, arquivo):
    esc = 4
    S = tam * esc
    img = Image.new("RGBA", (S, S), CAFE + (255,))
    d = ImageDraw.Draw(img)
    m = S * 0.16
    d.ellipse((m, m, S - m, S - m), outline=MADEIRA + (255,), width=max(2, S // 45))
    pd = S * 0.06
    px, py = S * 0.76, S * 0.27
    d.ellipse((px - pd, py - pd, px + pd, py + pd), fill=AMBAR + (255,))
    f = fonte(CANDIDATAS_TIT, int(S * 0.46), 700)
    bb = d.textbbox((0, 0), "L", font=f)
    d.text(((S - (bb[2] - bb[0])) / 2 - bb[0], (S - (bb[3] - bb[1])) / 2 - bb[1]), "L", font=f, fill=MARFIM)
    img.resize((tam, tam), Image.LANCZOS).save(SAIDA / arquivo)


if __name__ == "__main__":
    og()
    icone(180, "apple-touch-icon.png")
    icone(32, "favicon-32.png")
    print("ok:", [p.name for p in SAIDA.iterdir()])
