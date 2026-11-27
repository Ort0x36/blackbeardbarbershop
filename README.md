# Site da Blackbeard Barbershop (prévia)

Página única em `index.html`, gerada a partir de `assets-src/index.src.html`.

## Gerar

```
python3 assets-src/logo.py     # só se mudar o desenho do logo (grava marca.svg, marca-limpa.svg, favicon.svg)
python3 assets-src/build.py    # gera index.html, logo.svg, favicon.svg, robots.txt, sitemap.xml
python3 assets-src/make_og.py  # gera og-image.jpg (1200x630, prévia do link no WhatsApp)
```

## WhatsApp

`WHATSAPP_NUMBER` fica no `<script>` do fim de `assets-src/index.src.html`. Na prévia está vazio (`""`): o bilhete mostra a mensagem na tela com o aviso "Preview: this button will open the shop's WhatsApp once it's live." Para ligar: `WHATSAPP_NUMBER = "353830882425"` (só depois da loja autorizar). Para tirar o `noindex`: `PREVIEW = False` em `build.py`.

## Conteúdo

- Horário: bio do Instagram (Mon to Sat 10am til 7pm, Sunday 11am til 5pm), "open now" em `Europe/Dublin`.
- Serviços, preços e durações: página pública da Fresha (lida em 27/11/2026). Conferir antes de ligar o site.
- Link de reservas: o mesmo da bio, `https://www.fresha.com/a/blackbeard-barbershop-dublin-9-james-joyce-street-rylp82hz`.

## Fotos (img/)

Quadros dos reels do @blackbeardireland (miniaturas 360x640, recortadas para tirar as legendas e usadas pequenas). Nenhuma com criança. Origem de cada uma em `../docs/pesquisa.md`.

## Logo

Redesenhado em vetor por `assets-src/logo.py` a partir de `docs/ig/logo.jpg`: contornos da Lilita One (BLACK BEARD, com arco e desgaste) e da Work Sans 600 (EST. 2019 / BARBERSHOP), fontes OFL em `assets-src/fontes/`.
