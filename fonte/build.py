#!/usr/bin/env python3
"""Gera o site do Leandro J P Silva.

Como usar:
  1. Edite os dados abaixo (contatos, endereço, domínio, depoimentos, formação).
  2. Troque as fotos na pasta fotos/ mantendo os mesmos nomes, se quiser.
  3. Rode:  python3 build.py
  O resultado vai para ../site/index.html (com fotos embutidas).
"""
import base64, html, json, pathlib, urllib.parse

AQUI = pathlib.Path(__file__).resolve().parent
SAIDA = AQUI.parent / "site"

# ------------------------------------------------------------------
# DADOS DO PROFISSIONAL
# ------------------------------------------------------------------
NOME = "Leandro J P Silva"
PRIMEIRO_NOME = "Leandro"
PROFISSAO = "Hipnoterapeuta Especialista em Ansiedade"

# WhatsApp com DDI + DDD, só números.
WHATSAPP = "557191280780"

INSTAGRAM = "https://www.instagram.com/leandrojpsilva_hipnoterapeuta/"

# Link do perfil no Google Meu Negócio. Vazio = abre uma busca no Google Maps.
GOOGLE_NEGOCIO = ""

CIDADE_UF = "Salvador/BA"
BAIRRO = "Pituba"
RUA = "Rua General Antônio Sampaio, nº 17"
LOCAL = "Hórus Corpo e Mente"  # nome do espaço onde fica o consultório
CIDADE = "Salvador"
UF = "BA"
CEP = ""  # PENDENTE: CEP do novo endereço

# Endereço público do site, sem barra no fim. Usado no cartão do WhatsApp (og:image precisa de URL completa).
# Quando o domínio próprio estiver pronto, troque aqui, rode o build e aumente o ?v= da og:image no template.
DOMINIO = "https://leandrojpsilvahipnoterapeuta.vercel.app"

# Formação: lista de frases curtas (ex.: "Formação em Hipnose Clínica pelo Instituto X").
# Vazia = o parágrafo não aparece. PENDENTE.
FORMACAO = []

# Depoimentos reais e autorizados. Vazia = a seção não aparece. PENDENTE.
# Exemplo:
# {"nome": "Mariana S.", "tema": "Ansiedade", "texto": "...", "foto": ""}
# "foto" é o nome de um arquivo em fotos/ (opcional). Sem foto, aparece a inicial.
DEPOIMENTOS = []

# Fotos do consultório (arquivo em fotos/, texto alternativo). Lista vazia = não aparecem.
FOTOS_CONSULTORIO = [
    ("consultorio-recepcao.jpg", "Recepção do Hórus Corpo e Mente, na Pituba"),
    ("consultorio-sala.jpg", "Sala de atendimento do consultório"),
]

# Foto da Hero. Alternativa anterior: "hero-vertical.jpg" (camisa clara, sorrindo).
FOTO_HERO = "hero-vertical-nova.jpg"
FOTO_SOBRE = "quem-sou-vertical.jpg"

TITULO = f"{NOME} | {PROFISSAO}"
DESCRICAO = (f"{PROFISSAO} em {CIDADE_UF}. Hipnose clínica e regressão terapêutica "
             "para ansiedade, medos e autossabotagem. Presencial e online.")


# ------------------------------------------------------------------
def b64(nome):
    p = AQUI / "fotos" / nome
    tipo = "image/png" if p.suffix.lower() == ".png" else "image/jpeg"
    return f"data:{tipo};base64," + base64.b64encode(p.read_bytes()).decode()


def esc(t):
    return html.escape(t, quote=True)


def secao_depoimentos():
    if not DEPOIMENTOS:
        return ""
    cards = []
    for i, d in enumerate(DEPOIMENTOS):
        if d.get("foto"):
            av = f'<span class="av"><img src="{b64(d["foto"])}" alt="" loading="lazy"></span>'
        else:
            av = f'<span class="av" aria-hidden="true">{esc(d["nome"][:1].upper())}</span>'
        cards.append(
            f'<figure class="depo rv" style="--d:{i*0.1:.1f}s"><blockquote>“{esc(d["texto"])}”</blockquote>'
            f'<figcaption>{av}<span><b>{esc(d["nome"])}</b><small>{esc(d["tema"])}</small></span></figcaption></figure>')
    return ('<section class="secao escuro" id="depoimentos"><div class="wrap">'
            '<div class="cabeca"><h2 class="arco">Quem passou por aqui</h2></div>'
            f'<div class="depo-grade" style="--n:{len(DEPOIMENTOS)}">' + "".join(cards) + '</div></div></section>')


def main():
    cep_txt = f", CEP {CEP}" if CEP else ""
    endereco_completo = f"{RUA}, {LOCAL}, {BAIRRO}, {CIDADE}/{UF}{cep_txt}"
    mapa = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(f"{RUA.replace('nº ', '')}, {BAIRRO}, {CIDADE} {UF}")
    google = GOOGLE_NEGOCIO or ("https://www.google.com/maps/search/?api=1&query="
                                + urllib.parse.quote(f"{NOME} {RUA} {CIDADE}"))
    jsonld = {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "name": NOME,
        "description": DESCRICAO,
        "url": DOMINIO + "/",
        "image": DOMINIO + "/og-image.jpg",
        "address": {"@type": "PostalAddress", "streetAddress": RUA, "addressLocality": CIDADE,
                    "addressRegion": UF, "addressCountry": "BR"},
        "areaServed": [CIDADE, "Online"],
        "sameAs": [INSTAGRAM] + ([GOOGLE_NEGOCIO] if GOOGLE_NEGOCIO else []),
    }
    if WHATSAPP:
        jsonld["telephone"] = "+" + WHATSAPP
    if CEP:
        jsonld["address"]["postalCode"] = CEP

    formacao = ""
    if FORMACAO:
        formacao = '<p class="rv" style="--d:.18s">' + esc(" ".join(FORMACAO)) + "</p>"
    foto_cons = ""
    if FOTOS_CONSULTORIO:
        foto_cons = '<div class="fotos-consultorio">' + "".join(
            f'<figure class="foto-consultorio abre"><img src="{b64(arq)}" alt="{esc(alt)}" loading="lazy"></figure>'
            for i, (arq, alt) in enumerate(FOTOS_CONSULTORIO)) + '</div>' 

    trocas = {
        "{{TITULO}}": esc(TITULO), "{{DESCRICAO}}": esc(DESCRICAO), "{{DOMINIO}}": DOMINIO,
        "{{NOME}}": esc(NOME), "{{PRIMEIRO_NOME}}": PRIMEIRO_NOME, "{{PROFISSAO}}": esc(PROFISSAO),
        "{{WHATSAPP}}": WHATSAPP, "{{INSTAGRAM}}": INSTAGRAM, "{{GOOGLE_NEGOCIO}}": esc(google),
        "{{MAPA}}": esc(mapa), "{{CIDADE_UF}}": CIDADE_UF, "{{BAIRRO}}": BAIRRO,
        "{{ENDERECO_LINHA1}}": esc(RUA), "{{ENDERECO_LINHA2}}": esc(f"{LOCAL}, {BAIRRO}, {CIDADE}/{UF}{cep_txt}"),
        "{{JSONLD}}": json.dumps(jsonld, ensure_ascii=False),
        "{{FOTO_HERO}}": b64(FOTO_HERO), "{{FOTO_SOBRE}}": b64(FOTO_SOBRE),
        "{{DEPOIMENTOS_SECAO}}": secao_depoimentos(), "{{FORMACAO}}": formacao,
        "{{FOTO_CONSULTORIO}}": foto_cons,
    }
    out = (AQUI / "template.html").read_text(encoding="utf-8")
    for k, v in trocas.items():
        out = out.replace(k, v)
    assert "{{" not in out, "Ficou algum marcador sem trocar"
    SAIDA.mkdir(exist_ok=True)
    (SAIDA / "index.html").write_text(out, encoding="utf-8")
    print("ok:", SAIDA / "index.html", f"{len(out)//1024} KB", "|", endereco_completo)


if __name__ == "__main__":
    main()
