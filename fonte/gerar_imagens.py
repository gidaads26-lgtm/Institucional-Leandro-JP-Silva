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
FRASE = "Quanto tempo a ansiedade ainda vai decidir por você?"
CIDADE = "Salvador/BA e online"

CAFE = (43, 22, 14); NOGUEIRA = (97, 64, 49); MADEIRA = (190, 134, 95)
AMBAR = (233, 160, 75); MARFIM = (246, 239, 231); TINTA = (28, 15, 9)

CANDIDATAS_TIT = ["/usr/share/fonts/truetype/google-fonts/ofl/zillaslab/ZillaSlab-SemiBold.ttf",
                  "/usr/share/fonts/truetype/google-fonts/ofl/bitter/Bitter[wght].ttf"]
CANDIDATAS_TXT = ["/usr/share/fonts/truetype/google-fonts/ofl/onest/Onest[wght].ttf",
                  "/usr/share/fonts/opentype/inter/Inter-Medium.otf"]
CANDIDATAS_TXT_FORTE = ["/usr/share/fonts/opentype/inter/Inter-SemiBold.otf",
                        "/usr/share/fonts/opentype/inter/Inter-Bold.otf"]


def fonte(lista, tam, peso=None):
    for c in lista:
        if pathlib.Path(c).exists():
            f = ImageFont.truetype(c, tam)
            if peso:
                try:
                    f.set_variation_by_name(peso)
                except Exception:
                    pass
            return f
    return ImageFont.load_default()


def brilho(img, cx, cy, raio, cor, forca):
    camada = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(camada).ellipse((cx - raio, cy - raio, cx + raio, cy + raio), fill=cor + (forca,))
    camada = camada.filter(ImageFilter.GaussianBlur(raio * 0.45))
    img.alpha_composite(camada)


def pilula_foto(img, arquivo, x0, y0, pw, ph):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((x0 + 14, y0 + 14, x0 + pw + 14, y0 + ph + 14), radius=pw // 2, outline=AMBAR + (220,), width=3)
    foto = Image.open(AQUI / "fotos" / arquivo).convert("RGB").resize((pw, ph), Image.LANCZOS)
    mask = Image.new("L", (pw * 4, ph * 4), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, pw * 4 - 1, ph * 4 - 1), radius=pw * 2, fill=255)
    img.paste(foto, (x0, y0), mask.resize((pw, ph), Image.LANCZOS))


def quebra(d, texto, fonte_, largura):
    linhas, atual = [], ""
    for p in texto.split():
        teste = (atual + " " + p).strip()
        if d.textlength(teste, font=fonte_) <= largura:
            atual = teste
        else:
            linhas.append(atual); atual = p
    return linhas + [atual]


def og():
    """Cartão de 1200x630 para WhatsApp e redes. O rosto fica no centro, porque a miniatura
    quadrada do WhatsApp corta as laterais."""
    W, H = 1200, 630
    img = Image.new("RGBA", (W, H), CAFE + (255,))
    brilho(img, 600, 330, 330, AMBAR, 115)
    brilho(img, 1120, 80, 160, MADEIRA, 40)
    d = ImageDraw.Draw(img)
    # arco de órbita discreto no canto direito, longe da foto
    d.ellipse((980, -420, 1560, 160), outline=MADEIRA + (80,), width=2)
    d.ellipse((1118, 114, 1132, 128), fill=AMBAR + (255,))

    pw, ph = 286, 434
    pilula_foto(img, "hero-vertical-nova.jpg", 600 - pw // 2, 92, pw, ph)

    d = ImageDraw.Draw(img)
    f_nome = fonte(CANDIDATAS_TIT, 56, "Bold")
    f_prof = fonte(CANDIDATAS_TXT_FORTE, 23)
    f_sub = fonte(CANDIDATAS_TXT, 21)
    f_frase = fonte(CANDIDATAS_TIT, 31, "SemiBold")
    f_selo = fonte(CANDIDATAS_TXT_FORTE, 21)

    # coluna esquerda: quem é
    d.text((64, 196), "Leandro", font=f_nome, fill=MARFIM)
    d.text((64, 258), "J P Silva", font=f_nome, fill=MARFIM)
    d.line((66, 346, 126, 346), fill=AMBAR, width=3)
    d.text((64, 366), "Hipnoterapeuta Clínico", font=f_prof, fill=AMBAR)
    d.text((64, 400), "Especialista em Ansiedade", font=f_sub, fill=(222, 206, 190))

    # coluna direita: a pergunta e o convite
    x, larg = 860, 300
    y = 168
    for linha in quebra(d, FRASE, f_frase, larg):
        d.text((x, y), linha, font=f_frase, fill=MARFIM)
        y += 40
    d.text((x, y + 16), CIDADE, font=f_sub, fill=MADEIRA)
    selo = "Agende pelo WhatsApp"
    tw = d.textlength(selo, font=f_selo)
    yb = y + 64
    d.rounded_rectangle((x, yb, x + tw + 52, yb + 54), radius=27, fill=AMBAR)
    d.text((x + 26, yb + 14), selo, font=f_selo, fill=TINTA)
    img.convert("RGB").save(SAIDA / "og-image.jpg", quality=88, optimize=True, progressive=True)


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
    f = fonte(CANDIDATAS_TIT, int(S * 0.46), "Bold")
    bb = d.textbbox((0, 0), "L", font=f)
    d.text(((S - (bb[2] - bb[0])) / 2 - bb[0], (S - (bb[3] - bb[1])) / 2 - bb[1]), "L", font=f, fill=MARFIM)
    img.resize((tam, tam), Image.LANCZOS).save(SAIDA / arquivo)


if __name__ == "__main__":
    og()
    icone(180, "apple-touch-icon.png")
    icone(32, "favicon-32.png")
    print("ok:", [p.name for p in SAIDA.iterdir()])
