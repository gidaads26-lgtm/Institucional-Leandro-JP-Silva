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
GOOGLE_NEGOCIO = "https://g.page/r/CWdeaKWnzAP-ECE"

# Link que abre direto a tela de avaliação do perfil no Google.
GOOGLE_AVALIAR = "https://g.page/r/CWdeaKWnzAP-ECE/review"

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

# Depoimentos reais. Copie das avaliações do Google Meu Negócio as que o Leandro escolher.
# A seção aparece sempre, com o convite para avaliar; os cartões só aparecem quando a lista tem itens.
# Exemplo:
# {"nome": "Mariana S.", "texto": "...", "nota": 5, "fonte": "Avaliação no Google", "foto": ""}
# "nota" (1 a 5) e "foto" (arquivo em fotos/) são opcionais. Sem foto, aparece a inicial.
# "fonte" é opcional; o padrão é "Avaliação no Google".
DEPOIMENTOS = [
    {"nome": "Paulo Sousa", "nota": 5, "foto": "avaliacao-paulo.jpg",
     "texto": "Foi uma experiência muito interessante e especial! Foi minha primeira vez realizando uma sessão de "
              "hipnoterapia com Leandro, e posso dizer que foi uma experiência muito positiva. Ele é uma pessoa "
              "incrível, transmite confiança e conduz a sessão com uma dinâmica muito interessante e envolvente. "
              "Foi um momento de aprendizado, autoconhecimento e reflexão. Gostei muito da experiência e, com "
              "certeza, foi algo que me surpreendeu positivamente!"},
    {"nome": "Juliana Santana", "nota": 5, "foto": "avaliacao-juliana.jpg",
     "texto": "Bem localizado, boas instalações e recepção acolhedora. O terapeuta Leandro foi uma grata surpresa "
              "durante o período do tratamento. Além de passar muita segurança em todo processo, se mostrou um "
              "profissional capacitado, atencioso, dedicado e acima de tudo muito humanizado. Só coisas boas a relatar!"},
    {"nome": "Nitrocar", "nota": 5,
     "texto": "Foi exatamente como eu imaginei, ambiente calmo e tranquilo, Leandro tem capacidade e competência "
              "aplicada, sua condução nas sessões foram acima das minhas expectativas, demonstrando conhecimento "
              "e total controle do início ao fim, super recomendo."},
]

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
    cards = []
    for i, d in enumerate(DEPOIMENTOS):
        if d.get("foto"):
            av = f'<span class="av"><img src="{b64(d["foto"])}" alt="Foto de {esc(d["nome"])}" width="200" height="200" loading="lazy"></span>'
        else:
            av = f'<span class="av" aria-hidden="true">{esc(d["nome"][:1].upper())}</span>'
        estrelas = ""
        if d.get("nota"):
            n = max(1, min(5, int(d["nota"])))
            estrelas = (f'<span class="estrelas" role="img" aria-label="Nota {n} de 5">'
                        + '<svg><use href="#i-estrela"/></svg>' * n + '</span>')
        fonte = d.get("fonte") or "Avaliação no Google"
        cards.append(
            f'<figure class="depo rv" style="--d:{i*0.1:.1f}s">{estrelas}<blockquote>“{esc(d["texto"])}”</blockquote>'
            f'<figcaption>{av}<span><b>{esc(d["nome"])}</b><small>{esc(fonte)}</small></span></figcaption></figure>')
    if cards:
        intro = "Avaliações deixadas no perfil do Leandro no Google."
        classe = "depo-grade depo-grade--destaque" if len(cards) == 3 else "depo-grade"
        grade = (f'<div class="{classe} carrossel" data-carrossel style="--n:{min(3, len(cards))}">' + "".join(cards) + '</div>'
                 '<div class="pontos" data-pontos role="group" aria-label="Escolher avaliação"></div>')
    else:
        intro = "As avaliações de quem já se consultou com o Leandro ficam reunidas no perfil dele no Google."
        grade = ""
    return ('<section class="secao depoimentos" id="depoimentos"><div class="wrap">'
            '<div class="cabeca"><h2 class="arco">Quem passou por aqui</h2>'
            f'<p class="rv">{intro}</p></div>' + grade +
            '<div class="avaliar rv">'
            '<span class="anel-icone" aria-hidden="true"><svg><use href="#i-estrela"/></svg></span>'
            '<div class="avaliar__txt"><h3>Já passou por uma consulta?</h3>'
            '<p>Conte como foi. A sua avaliação no Google ajuda outras pessoas a encontrar esse cuidado.</p></div>'
            '<div class="avaliar__acoes">'
            f'<a class="btn" href="{esc(GOOGLE_AVALIAR)}" target="_blank" rel="noopener" data-toast="google"><svg><use href="#i-estrela"/></svg>Avaliar meu atendimento</a>'
            f'<a class="link-google" href="{esc(GOOGLE_NEGOCIO)}" target="_blank" rel="noopener" data-toast="google">Ver as avaliações no Google</a>'
            '</div></div></div></section>')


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
        "{{FOTO_CONSULTORIO}}": foto_cons, "{{GOOGLE_AVALIAR}}": esc(GOOGLE_AVALIAR),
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
