# Site de Leandro J P Silva, Hipnoterapeuta

Site de uma página, sem dependências: um único `index.html` com CSS, JavaScript e fotos embutidas.

## Publicar na Vercel

1. Na Vercel, clique em "Add New > Project" e importe este repositório.
2. Não mude nada nas configurações: o `vercel.json` já diz para publicar a pasta `site/` sem build.
3. Depois do deploy, confira se o endereço é `https://institucional-leandro-jp-silva.vercel.app`.
   Se for outro, troque `DOMINIO` em `fonte/build.py`, rode o build e envie de novo.
   O cartão do WhatsApp depende desse endereço estar certo.

### Cartão do WhatsApp

O cartão usa `site/og-image.jpg` (1200x630) e as tags Open Graph do `index.html`.
O WhatsApp guarda a prévia de cada link em cache: depois de mudar a imagem, aumente o número
em `og-image.jpg?v=2` no `template.html` (para `?v=3`, e assim por diante) e rode o build.
Para testar, cole o link numa conversa do WhatsApp ou no
[Facebook Sharing Debugger](https://developers.facebook.com/tools/debug/).

## Pastas

- `site/`: o que vai para a hospedagem. Envie os quatro arquivos para a raiz do domínio:
  `index.html`, `og-image.jpg`, `apple-touch-icon.png` e `favicon-32.png`.
- `fonte/`: o que você edita.
  - `build.py`: dados do profissional no topo (WhatsApp, Instagram, Google Meu Negócio, endereço, domínio, formação, depoimentos).
  - `template.html`: textos, layout e efeitos.
  - `gerar_imagens.py`: gera a imagem de compartilhamento (`og-image.jpg`) e os ícones.
  - `fotos/`: fotos originais e as versões recortadas usadas no site.

## Como atualizar

1. Abra `fonte/build.py` e edite os dados no topo. Os itens marcados como PENDENTE são os que ainda faltam.
2. Rode, dentro da pasta `fonte/`:

   ```
   python3 build.py
   python3 gerar_imagens.py
   ```

   Requer Python 3 e a biblioteca Pillow (`pip install pillow`), usada só pelo `gerar_imagens.py`.
3. Envie o conteúdo de `site/` para a hospedagem.

### Trocar fotos

Substitua `fonte/fotos/hero-vertical.jpg` e `fonte/fotos/quem-sou-vertical.jpg`
(verticais, cerca de 2:3, até 1000px de altura, com espaço acima da cabeça por causa do formato de pílula) e rode o build de novo.

### Adicionar depoimentos

Em `build.py`, preencha a lista `DEPOIMENTOS`. Use só depoimentos reais e autorizados.
A seção aparece sozinha quando a lista tem pelo menos um item e se ajusta para 1, 2 ou 3 cartões.

### Foto do consultório

Coloque a foto em `fonte/fotos/` e escreva o nome do arquivo em `FOTO_CONSULTORIO`.

### Depois de publicar no domínio

Troque `DOMINIO` em `build.py`, rode o build e, se a prévia do WhatsApp mostrar a imagem antiga,
aumente o `?v=1` da `og:image` em `template.html` para `?v=2`.
