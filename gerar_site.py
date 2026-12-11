#!/usr/bin/env python3
"""Site/blog do canal "Conta Essa, Ricardo" (libraniumtech.com.br/conta-essa-ricardo/).
Gera HTML estatico (bom para o Google) a partir dos roteiros dos videos.
  python3 gerar_site.py            -> so posts ja publicados (data <= hoje)
  python3 gerar_site.py --previa   -> todos os posts, os futuros com faixa PREVIA
Depois: git add -A && git commit && git push (pasta site/)."""
import os, sys, re, json, html, glob, datetime, importlib.util
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(AQUI)                       # Canal Voce Sabia/
CUR = os.path.join(BASE, 'curiosidades')
URL = 'https://libraniumtech.com.br/conta-essa-ricardo/'
CANAL = 'https://www.youtube.com/@contaessaricardo'
PREVIA = '--previa' in sys.argv
HOJE = datetime.date.today() if '--hoje' not in sys.argv else datetime.date.fromisoformat(sys.argv[sys.argv.index('--hoje') + 1])
e = html.escape

def carrega(caminho, nome):
    sp = importlib.util.spec_from_file_location(nome, caminho); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m

# ---------------------------------------------------------------- posts
POSTS = [
 dict(slug='gta-6-segredos-easter-eggs', roteiro=f'{CUR}/gta6/roteiro2.py', data='2026-12-08', yt='uUaL3BzjzQQ',
      capa=f'{BASE}/canal/miniatura_gta6_v2.jpg', fotos=False,
      h1='GTA 6: 20 segredos e easter eggs que os jogadores já descobriram',
      seo='GTA 6: 20 segredos e easter eggs (o que tem dentro da van?)',
      desc='20 segredos e easter eggs do GTA 6 que os jogadores já descobriram: o tigre na van, o Hulk da fazenda, o OVNI na estrada, o Macaco-Gambá dos pântanos e muito mais.',
      intro=['O GTA 6 saiu em 19 de novembro de 2026 para PS5 e Xbox Series X|S, e os jogadores não pararam de encontrar segredos escondidos no mapa de Leonida. Nesta página reunimos os vinte mais comentados, na mesma ordem do vídeo do canal Conta Essa, Ricardo.',
             'Se você preferir assistir, o vídeo está logo abaixo, com o Ricardo e a Vanessa contando cada segredo em desenho animado.'],
      fontes=['Dexerto', 'Correio Braziliense', 'The Loadout', 'Rockstar Games (rockstargames.com/VI)'],
      tags=['GTA 6', 'GTA VI', 'easter eggs', 'segredos', 'Rockstar Games'], rel=['gta-6-trailers-e-pc']),
 dict(slug='vingadores-doutor-destino-curiosidades', roteiro=f'{CUR}/vingadores/roteiro_vingadores.py', data='2026-12-11', yt='WvPlYXADvCY',
      capa=f'{BASE}/canal/miniatura_vingadores.jpg', fotos=True,
      h1='Vingadores: Doutor Destino — 20 curiosidades para ver antes do filme',
      seo='Vingadores: Doutor Destino — 20 curiosidades antes de ver o filme',
      desc='20 curiosidades de Vingadores: Doutor Destino: o vilão, o Kang que ficou de fora, os irmãos Russo, o elenco, as filmagens, a duração e a data de estreia no Brasil. Sem spoilers.',
      intro=['Vingadores: Doutor Destino chega aos cinemas brasileiros por volta de 17 de dezembro de 2026. Antes de ir, reunimos vinte curiosidades sobre o vilão, o elenco, os diretores e os bastidores, sem entregar nenhuma surpresa do filme.',
             'A curiosidade número 14 fala de um personagem que vai voltar, mas, de propósito, não diz quem é. Essa descoberta fica para o cinema.'],
      fontes=['GamesRadar', 'Omelete', 'Rolling Stone', 'Syfy', 'TVLine', 'Yahoo/AP', 'Quero Bolsa', 'Exame', 'Wikipedia e The Numbers (duração e custo)'],
      tags=['Vingadores', 'Doutor Destino', 'Marvel', 'curiosidades', 'cinema'], rel=['gta-6-segredos-easter-eggs']),
 dict(slug='gta-6-trailers-e-pc', roteiro=f'{CUR}/gta6_parte2/roteiro_g2.py', data='2026-12-14', yt=None,
      capa=f'{BASE}/canal/miniatura_gta6_pc.jpg', fotos=True,
      h1='GTA 6 vai ter no PC? 20 curiosidades dos trailers',
      seo='GTA 6 no PC? 20 curiosidades dos trailers (Trailer 3, Extended Look e mais)',
      desc='GTA 6 vai ter no PC? 20 curiosidades dos trailers (Trailer 1, Trailer 2, Extended Look na Netflix, Trailer 3 e pré-download) e o que se sabe sobre a versão de computador.',
      intro=['O GTA 6 saiu em 19 de novembro de 2026 para PlayStation 5 e Xbox Series X|S, e a pergunta mais comum é se ele vai ter versão para PC. Até 9 de dezembro de 2026, a Rockstar não confirmou nenhuma data para o computador.',
             'Enquanto isso, os trailers escondem muita coisa que passou batida. Aqui estão vinte curiosidades, do primeiro trailer vazado até o aviso sobre golpes de download falso.'],
      fontes=['gtascoop.com (guia dos trailers, site de fãs)', 'PC Gamer', 'Kotaku', 'IGN, Insider Gaming e GamingBolt (descrição do trailer de pré-download)', 'TudoCelular e NotebookCheck (sobre o PC)'],
      tags=['GTA 6', 'GTA 6 PC', 'trailer 3', 'Extended Look', 'pré-download'], rel=['gta-6-segredos-easter-eggs']),
 dict(slug='truques-do-google', roteiro=f'{CUR}/google_truques/roteiro_g3.py', data='2026-12-16', yt=None,
      capa=f'{BASE}/canal/miniatura_google.jpg', fotos=True,
      h1='Truques do Google que quase ninguém conhece: 20 segredos testados',
      seo='Truques do Google que quase ninguém conhece (20 segredos testados em 2026)',
      desc='20 truques e segredos do Google, todos testados em dezembro de 2026: cara ou coroa, dado, cronômetro, jogos, operadores de busca, Google Maps e o dinossauro do Chrome.',
      intro=['Você usa o Google todos os dias, mas provavelmente não conhece todos estes truques. Testamos cada um deles em 9 de dezembro de 2026, então tudo o que aparece aqui funciona hoje. O que não funciona mais também está na lista.',
             'É só abrir o Google e digitar o que está escrito em cada item.'],
      fontes=['Testes feitos pelo próprio canal no Google (dezembro de 2026)', 'Central de Ajuda do Google (operadores de pesquisa)', 'Blog do Google (história do dinossauro do Chrome)', 'Olhar Digital e Canaltech (recursos do Google Maps)'],
      tags=['Google', 'truques do Google', 'dicas de busca', 'Chrome', 'Google Maps'], rel=['gta-6-trailers-e-pc']),
]

def pt_data(iso):
    d = datetime.date.fromisoformat(iso); meses = 'janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split()
    return f'{d.day} de {meses[d.month-1]} de {d.year}'

IGNORA = re.compile(r'(segue o canal|Tchau|nos comentários|Conta aqui|Valeu, pessoal|joinha|sininho|like e se inscreve)', re.I)
def itens(L):
    """Agrupa as falas em itens: cada 'Número X.' abre um item; ficam as falas do Ricardo (e da Vanessa quando trazem fato)."""
    grupos = []
    for q, t, k in L:
        m = re.match(r'^Número [\wçãé]+\.\s*(.*)$', t)
        if m:
            grupos.append(dict(titulo=m.group(1).strip(), corpo=[], img=k))
        elif grupos and not IGNORA.search(t) and (q == 'R' or len(t) > 75):
            grupos[-1]['corpo'].append(t)
    return grupos

def webp(origem, destino, largura):
    if os.path.exists(destino) and os.path.getmtime(destino) >= os.path.getmtime(origem): return
    im = Image.open(origem).convert('RGB'); h = round(im.height * largura / im.width)
    im.resize((largura, h), Image.LANCZOS).save(destino, 'WEBP', quality=82)

os.makedirs(f'{AQUI}/img', exist_ok=True)
# imagens do site
b = Image.open(f'{BASE}/canal/banner_canal.jpg').convert('RGB').crop((507, 508, 2053, 931)); b.resize((1546, 423)).save(f'{AQUI}/img/banner.webp', 'WEBP', quality=84)
Image.open(f'{BASE}/canal/perfil_redondo.jpg').convert('RGB').resize((256, 256)).save(f'{AQUI}/img/perfil.webp', 'WEBP', quality=90)
Image.open(f'{BASE}/canal/perfil_canal.jpg').convert('RGB').resize((192, 192)).save(f'{AQUI}/favicon.png')
Image.open(f'{BASE}/canal/perfil_canal.jpg').convert('RGB').resize((600, 600)).save(f'{AQUI}/img/og-perfil.png')

visiveis = []
for p in POSTS:
    p['pub'] = datetime.date.fromisoformat(p['data']) <= HOJE
    if p['pub'] or PREVIA: visiveis.append(p)
mapa = {p['slug']: p for p in POSTS}

CSS = '''
:root{--fundo:#140a26;--card:#211238;--card2:#2c1a4b;--tinta:#f4eefc;--suave:#bfb1d8;--amarelo:#ffde32;--verde:#78ff6e;--roxo:#8d4bff;--borda:#3b2766}
*{box-sizing:border-box}html{background:var(--fundo)}
body{margin:0;font-family:"Trebuchet MS","Segoe UI",system-ui,sans-serif;background:var(--fundo);color:var(--tinta);line-height:1.65;font-size:17px}
a{color:var(--amarelo)}a:hover{color:var(--verde)}
.wrap{max-width:860px;margin:0 auto;padding:0 18px}
header.top{background:#0d0618;border-bottom:1px solid var(--borda)}
header.top .wrap{display:flex;align-items:center;gap:12px;padding:10px 18px}
header.top img{width:40px;height:40px;border-radius:50%}
header.top a.nome{color:var(--tinta);text-decoration:none;font-weight:800;font-size:18px}
header.top nav{margin-left:auto;display:flex;gap:16px;font-size:15px}
header.top nav a{color:var(--suave);text-decoration:none;font-weight:700}
.hero{background:#2a1050 center/cover no-repeat;aspect-ratio:1546/423;width:100%}
.hero img{width:100%;height:100%;object-fit:cover;display:block}
h1{font-size:clamp(26px,5vw,40px);line-height:1.15;margin:28px 0 10px}
h2{font-size:24px;margin:40px 0 8px;color:var(--amarelo)}
h3{font-size:20px;margin:30px 0 6px}
.meta{color:var(--suave);font-size:14px;margin-bottom:18px}
.lede{font-size:19px;color:var(--tinta)}
.video{display:block;color:var(--tinta);text-decoration:none;position:relative;aspect-ratio:16/9;margin:22px 0;border-radius:16px;overflow:hidden;background:#000;border:2px solid var(--borda)}
.video img{height:100%;position:absolute;inset:0;width:100%;height:100%;border:0;object-fit:cover}
.video .aviso{position:absolute;left:0;right:0;bottom:0;background:rgba(20,10,38,.88);padding:10px 14px;font-weight:700}
.video .play{position:absolute;left:50%;bottom:14px;transform:translateX(-50%);white-space:nowrap;background:#ff0033;color:#fff;font-weight:900;border-radius:999px;padding:11px 24px;box-shadow:0 4px 18px rgba(0,0,0,.5)}
.previa{background:#5b1d9c;border:2px dashed var(--amarelo);padding:10px 14px;border-radius:12px;margin:16px 0;font-weight:700}
.item{background:var(--card);border:1px solid var(--borda);border-radius:16px;padding:6px 20px 14px;margin:18px 0}
.item h3{margin-top:14px}.item h3 span{display:inline-block;background:var(--amarelo);color:#2a1050;border-radius:999px;min-width:34px;text-align:center;padding:0 8px;margin-right:8px;font-weight:900}
.item img{width:100%;height:auto;border-radius:12px;margin:8px 0 4px;display:block}
.item p{margin:8px 0}
ul.indice{columns:2;column-gap:28px;padding-left:20px}ul.indice li{margin:4px 0;break-inside:avoid}
.cta{background:var(--card2);border:2px solid var(--roxo);border-radius:16px;padding:18px 20px;margin:34px 0;text-align:center}
.cta a.btn{display:inline-block;background:var(--amarelo);color:#2a1050;font-weight:900;text-decoration:none;border-radius:999px;padding:11px 24px;margin-top:8px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;margin:18px 0}
.card{display:block;background:var(--card);border:1px solid var(--borda);border-radius:16px;overflow:hidden;text-decoration:none;color:var(--tinta)}
.card img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;display:block}
.card .t{padding:12px 14px 16px}.card b{display:block;line-height:1.3;margin-bottom:6px}.card span{color:var(--suave);font-size:14px}
.tags{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0}.tags span{background:var(--card2);border-radius:999px;padding:3px 12px;font-size:13px;color:var(--suave)}
footer{margin:60px 0 0;padding:26px 0 40px;border-top:1px solid var(--borda);color:var(--suave);font-size:14px}
.fontes li{margin:3px 0}
@media(max-width:620px){ul.indice{columns:1}header.top nav{display:none}}
'''
JSON = lambda o: '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + '</script>'

def pagina(titulo, desc, canon, corpo, ld=None, og_img=None, raiz=False):
    pre = '' if raiz else '../../'
    og = og_img or URL + 'img/og-perfil.png'
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#2a1050">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="pt-BR" href="{canon}">
<meta property="og:type" content="{'website' if raiz else 'article'}">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Conta Essa, Ricardo">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{pre}favicon.png" type="image/png">
{''.join(JSON(x) for x in (ld or []))}
<style>{CSS}</style>
</head>
<body>
<header class="top"><div class="wrap"><img src="{pre}img/perfil.webp" alt="Ricardo e Vanessa, do canal Conta Essa, Ricardo" width="40" height="40"><a class="nome" href="{pre or './'}">Conta Essa, Ricardo</a>
<nav><a href="{pre or './'}#posts">Artigos</a><a href="{CANAL}" target="_blank" rel="noopener">YouTube</a></nav></div></header>
{corpo}
<div class="wrap"><footer>© 2026 <a href="https://libraniumtech.com.br/" style="color:inherit">Libranium Tech</a> · Canal de fãs, sem ligação com as marcas citadas. As vozes dos vídeos são geradas por inteligência artificial. · <a href="{CANAL}" style="color:inherit" target="_blank" rel="noopener">Conta Essa, Ricardo no YouTube</a></footer></div>
</body></html>'''

def card(p, pre=''):
    quando = pt_data(p['data']) + ('' if p['pub'] else ' · estreia em breve')
    return f'<a class="card" href="{pre}{p["slug"]}/"><img loading="lazy" src="{pre}{p["slug"]}/capa.webp" alt="{e(p["h1"])}" width="640" height="360"><div class="t"><b>{e(p["h1"])}</b><span>{quando}</span></div></a>'

# ---------------------------------------------------------------- posts
os.makedirs(f'{AQUI}/artigos', exist_ok=True)
for p in visiveis:
    L = carrega(p['roteiro'], 'r_' + p['slug'].replace('-', '_')).L
    grupos = itens(L)
    d = f'{AQUI}/artigos/{p["slug"]}'; os.makedirs(d, exist_ok=True)
    webp(p['capa'], f'{d}/capa.webp', 1280)
    itens_html = []
    for i, g in enumerate(grupos, 1):
        im = ''
        arq = f'{CUR}/img/s_{g["img"]}.png'
        if p['fotos'] and os.path.exists(arq):
            webp(arq, f'{d}/i{i:02d}.webp', 800); im = f'<img loading="lazy" src="i{i:02d}.webp" alt="{e(re.sub(r"[.!?]+$", "", g["titulo"]))}" width="800" height="446">'
        tit = re.sub(r'[.!]+$', '', g['titulo'])
        itens_html.append(f'<section class="item" id="c{i}"><h3><span>{i}</span>{e(tit)}</h3>{im}' + ''.join(f'<p>{e(t)}</p>' for t in g['corpo']) + '</section>')
    indice = ''.join(f'<li><a href="#c{i}">{e(re.sub(r"[.!]+$", "", g["titulo"]))}</a></li>' for i, g in enumerate(grupos, 1))
    if p['yt'] and p['pub']:
        # nao toca no site: o clique abre o YouTube, onde a pessoa ja esta logada
        url = f'https://www.youtube.com/watch?v={p["yt"]}'
        video = (f'<a class="video" href="{url}" target="_blank" rel="noopener" aria-label="Assistir no YouTube">'
                 f'<img src="capa.webp" alt="{e(p["h1"])}"><span class="play">▶ Assistir no YouTube</span></a>')
        # antes das 18h do dia da estreia o video ainda esta privado: capa com aviso, sem link
        video += (f'<script>if(Date.now()<Date.parse("{p["data"]}T18:00:00-03:00")){{var v=document.querySelector(".video");v.removeAttribute("href");'
                  f'v.querySelector(".play").className="aviso";v.querySelector(".aviso").textContent="▶ O vídeo estreia hoje, às 18h, no canal Conta Essa, Ricardo."}}</script>')
    elif p['yt']:
        video = f'<div class="video"><img src="capa.webp" alt="{e(p["h1"])}"><div class="aviso">▶ O vídeo estreia em {pt_data(p["data"])}, às 18h, no canal Conta Essa, Ricardo.</div></div>'
    else:
        video = f'<div class="video"><img src="capa.webp" alt="{e(p["h1"])}"><div class="aviso">▶ O vídeo estreia em {pt_data(p["data"])}, às 18h, no canal Conta Essa, Ricardo.</div></div>'
    faixa = '' if p['pub'] else f'<div class="previa">PRÉVIA: este artigo só aparece no site no dia da estreia do vídeo ({pt_data(p["data"])}).</div>'
    rel = ''.join(card(mapa[s], '../') for s in p['rel'] if mapa[s] in visiveis)
    corpo = f'''<main class="wrap">
{faixa}<h1>{e(p["h1"])}</h1>
<div class="meta">Por Ricardo e Vanessa · {pt_data(p["data"])}</div>
<p class="lede">{e(p["intro"][0])}</p>
{video}
<p>{e(p["intro"][1])}</p>
<div class="tags">{''.join(f'<span>{e(t)}</span>' for t in p["tags"])}</div>
<h2>O que você vai ver</h2>
<ul class="indice">{indice}</ul>
{''.join(itens_html)}
<div class="cta"><b>Gostou?</b><br>Todo vídeo novo sai às segundas, quartas e sextas, às 18h.<br><a class="btn" href="{CANAL}?sub_confirmation=1" target="_blank" rel="noopener">Inscreva-se no canal</a></div>
<h2>Fontes</h2>
<ul class="fontes">{''.join(f'<li>{e(f)}</li>' for f in p["fontes"])}</ul>
<p class="meta">As informações foram conferidas na data de publicação e podem mudar com o tempo. Conteúdo de fãs, sem ligação com as empresas citadas.</p>
{('<h2>Veja também</h2><div class="cards">' + rel + '</div>') if rel else ''}
</main>'''
    canon = f'{URL}artigos/{p["slug"]}/'
    ld = [
     {"@context": "https://schema.org", "@type": "Article", "headline": p['h1'], "description": p['desc'], "inLanguage": "pt-BR", "datePublished": p['data'], "dateModified": HOJE.isoformat(),
      "image": f'{canon}capa.webp', "mainEntityOfPage": canon, "author": {"@type": "Person", "name": "Ricardo e Vanessa (Conta Essa, Ricardo)"},
      "publisher": {"@type": "Organization", "name": "Libranium Tech", "url": "https://libraniumtech.com.br/"}},
     {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Conta Essa, Ricardo", "item": URL}, {"@type": "ListItem", "position": 2, "name": p['h1'], "item": canon}]}]
    if p['yt'] and p['pub']:
        ld.append({"@context": "https://schema.org", "@type": "VideoObject", "name": p['seo'], "description": p['desc'], "thumbnailUrl": f'{canon}capa.webp', "uploadDate": p['data'],
                   "embedUrl": f'https://www.youtube.com/embed/{p["yt"]}', "contentUrl": f'https://youtu.be/{p["yt"]}', "inLanguage": "pt-BR"})
    open(f'{d}/index.html', 'w').write(pagina(p['seo'] + ' | Conta Essa, Ricardo', p['desc'], canon, corpo, ld, f'{canon}capa.webp'))

# ---------------------------------------------------------------- pagina inicial
for p in visiveis: p['_card'] = card(p, 'artigos/')
cards = ''.join(p['_card'] for p in sorted(visiveis, key=lambda x: x['data'], reverse=True))
corpo = f'''<div class="hero"><img src="img/banner.webp" alt="Conta Essa, Ricardo: Ricardo e Vanessa na sala gamer" width="1546" height="423"></div>
<main class="wrap">
<h1>Conta Essa, Ricardo</h1>
<p class="lede">Curiosidades do que o pessoal está procurando agora: filmes, games e tecnologia, em desenho animado e sem enrolação. Aqui você lê o resumo de cada vídeo do canal.</p>
<div class="cta"><b>Vídeo novo toda segunda, quarta e sexta, às 18h.</b><br><a class="btn" href="{CANAL}?sub_confirmation=1" target="_blank" rel="noopener">Ver o canal no YouTube</a></div>
<h2 id="posts">Artigos e vídeos</h2>
<div class="cards">{cards}</div>
<h2>Sobre o canal</h2>
<p>O Ricardo e a Vanessa contam as curiosidades que estão em alta na internet: lançamentos de filmes e games, truques de tecnologia e o que ninguém explicou direito. Cada vídeo parte do que as pessoas estão buscando agora, e este site guarda o texto completo para você ler no seu tempo ou conferir uma informação.</p>
<p>As vozes dos vídeos são geradas por inteligência artificial. Canal de fãs, sem ligação com as marcas citadas.</p>
</main>'''
ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": "Conta Essa, Ricardo", "url": URL, "inLanguage": "pt-BR"},
      {"@context": "https://schema.org", "@type": "Organization", "name": "Conta Essa, Ricardo", "url": URL, "logo": URL + 'img/og-perfil.png', "sameAs": [CANAL]},
      {"@context": "https://schema.org", "@type": "ItemList", "name": "Artigos do Conta Essa, Ricardo", "itemListElement": [
          {"@type": "ListItem", "position": i + 1, "url": f'{URL}artigos/{p["slug"]}/', "name": p['h1']} for i, p in enumerate(sorted(visiveis, key=lambda x: x['data'], reverse=True))]}]
open(f'{AQUI}/index.html', 'w').write(pagina('Conta Essa, Ricardo: curiosidades de filmes, games e tecnologia',
    'Curiosidades em alta explicadas em desenho animado: GTA 6, Vingadores, truques do Google e mais. Leia o resumo de cada vídeo do canal Conta Essa, Ricardo.', URL, corpo, ld, raiz=True))

# ---------------------------------------------------------------- sitemap e robots
urls = [(URL, HOJE.isoformat())] + [(f'{URL}artigos/{p["slug"]}/', p['data']) for p in visiveis if p['pub']]
open(f'{AQUI}/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{u}</loc><lastmod>{d}</lastmod></url>\n' for u, d in urls) + '</urlset>\n')
open(f'{AQUI}/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {URL}sitemap.xml\n')
print('posts:', [p['slug'] for p in visiveis], '| previa' if PREVIA else '')
