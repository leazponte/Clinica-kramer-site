#!/usr/bin/env python3
"""Gera as páginas HTML do site em public/.

Uso: python3 scripts/build.py
Cabeçalho, rodapé e ícones ficam aqui, num só lugar; cada página é uma função.
Os arquivos gerados em public/ são o site final (estático) publicado na Cloudflare.
"""
from pathlib import Path
from urllib.parse import quote

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "public"

# ---------------------------------------------------------------- Dados da clínica
# PRÉVIA: horários, formato e duração da consulta são EXEMPLOS a confirmar com a clínica.
CLINICA = {
    "nome": "Clínica Kramer Saúde Integrada",
    "whatsapp": "5521985173159",
    "whatsapp_exibir": "(21) 98517-3159",
    "endereco": "Estrada Santa Rosa, Teresópolis, RJ",
    "cep": "25995-287",
    "instagram_clinica": "kramersaudeintegrada",
    "instagram_dra": "dra.lorena_kramer",
    "rt": "Dra. Lorena Kramer",
    "crm": "CRM 0108761-4",
    "url": "",  # domínio definitivo: preencher no lançamento
}
MSG_WHATS = "Olá! Vim pelo site e gostaria de agendar uma consulta com a Dra. Lorena."
LINK_WHATS = f"https://wa.me/{CLINICA['whatsapp']}?text={quote(MSG_WHATS)}"
MAPA = "https://www.google.com/maps?q=" + quote("Estrada Santa Rosa, Teresópolis - RJ, 25995-287") + "&output=embed"
MAPA_LINK = "https://www.google.com/maps/search/?api=1&query=" + quote("Estrada Santa Rosa, Teresópolis - RJ, 25995-287")

# ---------------------------------------------------------------- Ícones (traço)
def icone(nome, extra=""):
    p = {
        "whats": '<path fill="currentColor" stroke="none" d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21c5.46 0 9.91-4.45 9.91-9.91C21.95 6.45 17.5 2 12.04 2Zm0 18.15a8.2 8.2 0 0 1-4.19-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.23 8.23 0 0 1-1.26-4.38c0-4.54 3.7-8.24 8.24-8.24 4.54 0 8.23 3.7 8.23 8.24 0 4.54-3.69 8.24-8.23 8.24Zm4.52-6.16c-.25-.12-1.47-.72-1.69-.81-.23-.08-.39-.12-.56.13-.16.24-.64.8-.78.97-.15.17-.29.19-.54.06-.25-.12-1.05-.39-1.99-1.23-.74-.66-1.23-1.47-1.38-1.72-.14-.25-.01-.38.11-.5.11-.11.25-.29.37-.43.13-.15.17-.25.25-.42.08-.16.04-.31-.02-.43-.06-.12-.56-1.34-.76-1.84-.2-.48-.41-.42-.56-.43h-.48c-.17 0-.43.06-.66.31-.22.25-.86.85-.86 2.07 0 1.22.89 2.4 1.01 2.56.12.17 1.75 2.67 4.23 3.74.59.26 1.05.41 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.67-1.18.21-.58.21-1.07.15-1.18-.06-.1-.22-.16-.47-.28Z"/>',
        "agenda": '<rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4M8 14h2M14 14h2M8 17h2"/>',
        "local": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/>',
        "relogio": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
        "seta": '<path d="M5 12h14M13 6l6 6-6 6"/>',
        "menu": '<path d="M4 8h16M4 16h16"/>',
        "insta": '<rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".6" fill="currentColor"/>',
        "video": '<rect x="3" y="6.5" width="12.5" height="11" rx="2"/><path d="m15.5 10.5 5.5-3v9l-5.5-3"/>',
        "fone": '<path d="M6.6 3.5h2.6l1.4 4-2 1.3a11 11 0 0 0 6.6 6.6l1.3-2 4 1.4v2.6a2 2 0 0 1-2 2A16.6 16.6 0 0 1 4.6 5.5a2 2 0 0 1 2-2Z"/>',
        # áreas de cuidado
        "equilibrio": '<path d="M12 4v16M6 20h12"/><path d="M4 9h16"/><path d="m6.5 9-3 6a3 3 0 0 0 6 0l-3-6ZM17.5 9l-3 6a3 3 0 0 0 6 0l-3-6Z"/>',
        "mente": '<path d="M12 20.5s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.6a4.3 4.3 0 0 1 7.5 2.7c0 5.6-7.5 10.2-7.5 10.2Z"/><path d="M9 12.5h1.8l1-2 1.6 4 1-2H16"/>',
        "familia": '<path d="M4 11 12 4l8 7"/><path d="M6 9.5V20h12V9.5"/><path d="M12 17.5s-3-1.8-3-3.9a1.6 1.6 0 0 1 3-.8 1.6 1.6 0 0 1 3 .8c0 2.1-3 3.9-3 3.9Z"/>',
        "folha": '<path d="M5 19c0-8 5-13 14-14-1 9-6 14-14 14Z"/><path d="M5 19 13 11"/>',
        "escuta": '<path d="M7 9a5 5 0 1 1 10 0c0 2.5-1.5 3.4-2.6 4.6-.8.9-.9 1.9-.9 2.9A3 3 0 0 1 8 17"/><path d="M10 9.2a2 2 0 1 1 4 0"/>',
        "plano": '<path d="M8 4h8l3 3v13H5V4h3"/><path d="M8.5 11.5l2 2 4-4M8.5 17h7"/>',
        "sono": '<path d="M19 14.5A7.5 7.5 0 0 1 9.5 5a7.5 7.5 0 1 0 9.5 9.5Z"/>',
        "prato": '<circle cx="12" cy="12" r="7.5"/><circle cx="12" cy="12" r="4"/>',
        "movimento": '<circle cx="14" cy="4.5" r="1.7"/><path d="m9 21 2.5-6 2.5 2.5V21M7 11l3-3.5 3.5 1 2.5 3.5 2.5 1"/><path d="m11.5 15-1-4.5"/>',
        "rotina": '<path d="M20 12a8 8 0 1 1-2.3-5.7"/><path d="M20 4.5V8h-3.5"/><path d="M12 8v4l2.5 1.5"/>',
        "aspas": '<path fill="currentColor" stroke="none" d="M4 19v-6.5C4 8.4 6.3 5.6 10 5l.8 1.7C8.6 7.5 7.6 9 7.5 11H10v8H4Zm10 0v-6.5c0-4.1 2.3-6.9 6-7.5l.8 1.7c-2.2.8-3.2 2.3-3.3 4.3H20v8h-6Z"/>',
    }[nome]
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"{extra}>{p}</svg>')

# ---------------------------------------------------------------- Especialidades
AREAS = [
    {
        "chave": "emagrecimento", "nome": "Emagrecimento", "icone": "equilibrio",
        "curta": "Acompanhamento médico do peso que olha além da balança: fome, ansiedade, sono e rotina, com um plano possível para a sua vida.",
        "intro": "Emagrecer não é só uma questão de força de vontade. O peso conversa com o sono, com o estresse, com os hormônios, com a história de cada pessoa. Aqui, o cuidado começa entendendo o que está por trás da fome e dos hábitos, para construir com você um caminho que caiba na sua rotina e se sustente com o tempo.",
        "para_quem": [
            "Quem já tentou muitas dietas e sente que sempre volta ao ponto de partida",
            "Quem percebe a comida ligada à ansiedade, ao cansaço ou às emoções",
            "Quem quer cuidar do peso com acompanhamento médico próximo",
            "Quem tem condições associadas, como pré-diabetes ou pressão alta",
        ],
        "como": [
            "Consulta longa, com escuta da sua história e dos seus hábitos",
            "Avaliação clínica e, quando indicado, pedido de exames",
            "Plano individual de alimentação, movimento, sono e rotina",
            "Retornos para ajustar o plano junto com você",
        ],
    },
    {
        "chave": "saude-mental", "nome": "Saúde mental e psiquiatria", "icone": "mente",
        "curta": "Atendimento em psiquiatria e cuidado médico para as emoções, com escuta sem julgamento e acompanhamento próximo.",
        "intro": "Ansiedade, tristeza persistente, insônia, sensação de esgotamento: o sofrimento emocional também é assunto de saúde, e merece ser tratado com seriedade e delicadeza. Na Kramer, o atendimento em psiquiatria é feito pela Dra. Lorena, pós-graduada em Psiquiatria pelo Hospital Israelita Albert Einstein. A consulta é um espaço seguro para falar do que você sente, entender o que está acontecendo e decidir, juntos, os próximos passos do cuidado.",
        "para_quem": [
            "Quem convive com ansiedade, preocupação constante ou crises",
            "Quem sente desânimo, tristeza ou cansaço que não passam",
            "Quem tem dificuldade para dormir ou acorda sem descanso",
            "Quem percebe que as emoções estão afetando o corpo e a rotina",
        ],
        "como": [
            "Escuta cuidadosa, no seu tempo e sem julgamentos",
            "Avaliação clínica integral, de corpo e mente",
            "Avaliação psiquiátrica e plano de cuidado, com tratamento medicamentoso quando indicado",
            "Encaminhamento para psicoterapia e outros profissionais, se indicado",
        ],
    },
    {
        "chave": "medicina-integrativa", "nome": "Medicina integrativa e de família", "icone": "familia",
        "curta": "Uma médica de referência para você e sua família, que conecta corpo, mente e estilo de vida ao longo do tempo.",
        "intro": "A medicina de família cuida da pessoa inteira, em todas as fases da vida, e não de um órgão isolado. Somada ao olhar integrativo, ela considera alimentação, sono, movimento, relações e propósito como parte da saúde. É ter alguém que conhece a sua história e acompanha você de perto, da prevenção ao cuidado de condições crônicas.",
        "para_quem": [
            "Quem procura uma médica de confiança para acompanhar a saúde ao longo dos anos",
            "Quem quer fazer check-up e prevenção com orientação individual",
            "Quem convive com condições crônicas e busca um cuidado contínuo",
            "Quem deseja um olhar que integre corpo, mente e estilo de vida",
        ],
        "como": [
            "Consulta de avaliação completa da sua saúde e da sua história",
            "Organização de exames, medicações e cuidados preventivos",
            "Orientações práticas de estilo de vida, no seu ritmo",
            "Acompanhamento contínuo, com retornos programados",
        ],
    },
]

# ---------------------------------------------------------------- Partes comuns
PAGINAS = [
    ("index.html", "Início"),
    ("especialidades.html", "Especialidades"),
    ("equipe.html", "Equipe"),
    ("sobre.html", "Sobre"),
    ("contato.html", "Contato"),
]


def cabeca(titulo, descricao, caminho):
    url = CLINICA["url"] + ("/" if caminho == "index.html" else "/" + caminho.replace(".html", ""))
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{descricao}">
<meta name="theme-color" content="#363E2F">
<!-- PRÉVIA: remover a linha abaixo no lançamento para o Google indexar o site -->
<meta name="robots" content="noindex, nofollow">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="{CLINICA['nome']}">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{descricao}">
<meta property="og:image" content="/assets/img/og-kramer.jpg">
<link rel="icon" type="image/png" href="/assets/img/favicon.png">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600&amp;family=Tenor+Sans&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/site.css">
<script defer src="/assets/js/site.js"></script>
</head>
<body>
<a class="pular" href="#conteudo">Pular para o conteúdo</a>
"""


def topo(atual):
    links = "".join(
        f'<a href="/{"" if arq == "index.html" else arq.replace(".html", "")}"'
        f'{" aria-current=\"page\"" if arq == atual else ""}>{nome}</a>'
        for arq, nome in PAGINAS
    )
    return f"""<header class="topo">
<div class="container topo__barra">
<a class="marca" href="/" aria-label="Kramer Saúde Integrada, página inicial">
<img class="marca__mono" src="/assets/img/monograma.png" alt="" width="237" height="207">
<img class="marca__nome" src="/assets/img/wordmark.png" alt="Kramer Saúde Integrada" width="675" height="176">
</a>
<nav class="menu" id="menu" aria-label="Principal">{links}</nav>
<div class="topo__acoes">
<a class="botao botao--contorno" href="{LINK_WHATS}" target="_blank" rel="noopener">{icone("whats")}WhatsApp</a>
<a class="botao botao--primario" href="/contato#agendar">Agendar consulta</a>
<button class="menu-botao" type="button" aria-controls="menu" aria-expanded="false" aria-label="Abrir menu">{icone("menu")}</button>
</div>
</div>
</header>
<main id="conteudo">
"""


def rodape():
    c = CLINICA
    return f"""</main>
<footer class="rodape">
<img class="marca-dagua" src="/assets/img/monograma-claro.png" alt="" style="right:-80px;bottom:-60px;width:460px">
<div class="container">
<div class="rodape__grade">
<div>
<img class="rodape__logo" src="/assets/img/logo-kramer-claro.png" alt="Kramer Saúde Integrada" width="750" height="487">
<p>Emagrecimento, saúde mental, psiquiatria e medicina integrativa em Teresópolis, com atendimento presencial e por telemedicina.</p>
<div class="redes">
<a href="https://www.instagram.com/{c['instagram_clinica']}/" target="_blank" rel="noopener" aria-label="Instagram da clínica">{icone("insta")}</a>
<a href="{LINK_WHATS}" target="_blank" rel="noopener" aria-label="WhatsApp da clínica">{icone("whats")}</a>
</div>
</div>
<div>
<h4>Navegue</h4>
<ul>
<li><a href="/">Início</a></li>
<li><a href="/especialidades">Especialidades</a></li>
<li><a href="/equipe">Equipe</a></li>
<li><a href="/sobre">Sobre</a></li>
<li><a href="/contato">Contato e agendamento</a></li>
</ul>
</div>
<div>
<h4>Contato</h4>
<ul>
<li><a href="{LINK_WHATS}" target="_blank" rel="noopener">WhatsApp {c['whatsapp_exibir']}</a></li>
<li><a href="https://www.instagram.com/{c['instagram_clinica']}/" target="_blank" rel="noopener">@{c['instagram_clinica']}</a></li>
<li><a href="https://www.instagram.com/{c['instagram_dra']}/" target="_blank" rel="noopener">@{c['instagram_dra']}</a></li>
<li><a href="{MAPA_LINK}" target="_blank" rel="noopener">{c['endereco']}<br>CEP {c['cep']}</a></li>
</ul>
</div>
<div>
<h4>Horários</h4>
<ul>
<li>Segunda a sexta<br>8h às 18h</li>
<li>Sábado<br>8h às 12h</li>
<li>Presencial e telemedicina</li>
</ul>
</div>
</div>
<div class="rodape__base">
<span class="rodape__rt">Responsável técnica: {c['rt']}, {c['crm']}</span>
<span>© <span data-ano>2026</span> {c['nome']}. Este site tem caráter informativo e não substitui a consulta médica.</span>
</div>
</div>
</footer>
<a class="whats-flutuante" href="{LINK_WHATS}" target="_blank" rel="noopener" aria-label="Conversar no WhatsApp">{icone("whats")}<span>Fale conosco</span></a>
</body>
</html>
"""


def botoes_agendar(claro=False):
    if claro:
        return f"""<div class="botoes">
<a class="botao botao--claro" href="/contato#agendar">{icone("agenda")}Agendar online</a>
<a class="botao botao--contorno-claro" href="{LINK_WHATS}" target="_blank" rel="noopener">{icone("whats")}Falar no WhatsApp</a>
</div>"""
    return f"""<div class="botoes">
<a class="botao botao--primario" href="/contato#agendar">{icone("agenda")}Agendar online</a>
<a class="botao botao--contorno" href="{LINK_WHATS}" target="_blank" rel="noopener">{icone("whats")}Falar no WhatsApp</a>
</div>"""


def chamada_final(titulo="Seu cuidado começa com <em>uma conversa</em>."):
    return f"""<section class="secao secao--terracota">
<img class="marca-dagua" src="/assets/img/monograma-claro.png" alt="" style="left:-90px;top:-70px;width:420px;opacity:.1">
<div class="container chamada revelar">
<div style="display:flex;flex-direction:column;gap:18px">
<span class="rotulo rotulo--claro">Agende sua consulta</span>
<h2 class="titulo-secao" style="color:var(--linho)">{titulo.replace('<em>', '<em style="font-style:normal;color:var(--areia)">')}</h2>
<p style="color:rgba(244,241,234,.88);max-width:52ch">Presencial em Teresópolis ou por telemedicina. Escolha o melhor dia e horário e a nossa equipe confirma pelo WhatsApp.</p>
</div>
{botoes_agendar(claro=True)}
</div>
</section>
"""


def topo_pagina(rotulo, titulo, lead, trilha):
    return f"""<section class="pagina-topo">
<img class="marca-dagua" src="/assets/img/monograma.png" alt="" style="right:-60px;top:40px;width:420px;opacity:.05">
<div class="container pagina-topo__grade">
<div class="revelar">
<nav class="trilha" aria-label="Você está em"><a href="/">Início</a><span aria-hidden="true">/</span><span>{trilha}</span></nav>
<h1>{titulo}</h1>
<p class="lead">{lead}</p>
</div>
<div class="revelar" style="display:flex;justify-content:flex-end"><span class="rotulo">{rotulo}</span></div>
</div>
</section>
"""

# ---------------------------------------------------------------- Páginas

def pagina_inicio():
    cartoes = "".join(f"""<a class="cartao revelar" href="/especialidades#{a['chave']}">
<span class="cartao__icone">{icone(a['icone'])}</span>
<span class="numero">0{i + 1}</span>
<h3>{a['nome']}</h3>
<p>{a['curta']}</p>
<span class="link-seta">Saiba mais {icone("seta")}</span>
</a>""" for i, a in enumerate(AREAS))

    faq = [
        ("Como é a primeira consulta?", "É uma consulta longa, de cerca de 60 minutos, para conhecer a sua história, seus hábitos e o que você busca. Ao final, você sai com um plano de cuidado construído junto com a médica."),
        ("Vocês atendem por telemedicina?", "Sim. Você pode escolher entre a consulta presencial, em Teresópolis, ou por vídeo, de onde estiver. Basta indicar a preferência no agendamento."),
        ("Preciso levar algum exame?", "Se você tiver exames recentes, leve ou envie na consulta. Não é obrigatório: quando for preciso, a médica pede os exames adequados para o seu caso."),
        ("Como funciona o agendamento online?", "Você escolhe a área de cuidado, o formato e o melhor dia e período. A mensagem chega pronta no WhatsApp da clínica e a nossa equipe confirma o horário com você."),
        ("O acompanhamento de emagrecimento usa remédios?", "Cada plano é individual. O foco está em alimentação, sono, movimento, emoções e rotina. O uso de medicação é avaliado com critério, apenas quando houver indicação médica."),
    ]
    faq_html = "".join(f"<details><summary>{p}</summary><p>{r}</p></details>" for p, r in faq)

    return cabeca(
        "Clínica Kramer Saúde Integrada | Emagrecimento e saúde mental em Teresópolis",
        "Emagrecimento, saúde mental, psiquiatria e medicina integrativa com a Dra. Lorena Kramer em Teresópolis, RJ. Consultas presenciais e por telemedicina. Agende online.",
        "index.html",
    ) + topo("index.html") + f"""
<section class="hero">
<div class="container hero__grade">
<div class="hero__texto revelar">
<span class="rotulo">Saúde integrada · Teresópolis, RJ</span>
<h1>Emagrecimento e saúde mental com <em>cuidado integrado</em></h1>
<p class="lead">Na Kramer, cada consulta começa ouvindo a sua história. A Dra. Lorena Kramer une a medicina de família a um olhar integrativo para cuidar do seu peso, das suas emoções e da sua rotina, sem julgamentos.</p>
{botoes_agendar()}
<div class="hero__info">
<span>{icone("local")}Santa Rosa, Teresópolis</span>
<span>{icone("video")}Presencial e telemedicina</span>
</div>
</div>
<div class="hero__midia revelar">
<div class="hero__moldura" aria-hidden="true"></div>
<div class="hero__arco"><img src="/assets/img/dra-lorena-1.jpg" alt="Dra. Lorena Kramer sentada em um sofá claro, sorrindo, no consultório da clínica" width="1066" height="1600" fetchpriority="high"></div>
<div class="hero__selo">
<img src="/assets/img/monograma.png" alt="" width="237" height="207">
<div><strong>Dra. Lorena Kramer</strong><span>Responsável técnica · {CLINICA['crm']}</span></div>
</div>
</div>
</div>
</section>

<section class="faixa" aria-label="Diferenciais">
<div class="container faixa__grade">
<div class="faixa__item">{icone("escuta")}<div><h3>Formação sólida</h3><p>Medicina de Família e Comunidade pela UNIFESP e pós-graduação em Psiquiatria no Albert Einstein (SP).</p></div></div>
<div class="faixa__item">{icone("folha")}<div><h3>Corpo e mente juntos</h3><p>Emagrecimento e saúde emocional tratados na mesma conversa, com tempo para ouvir.</p></div></div>
<div class="faixa__item">{icone("agenda")}<div><h3>Agendamento simples</h3><p>Online ou pelo WhatsApp {CLINICA['whatsapp_exibir']}, presencial ou por vídeo.</p></div></div>
</div>
</section>

<section class="secao">
<div class="container">
<div class="cabecalho-secao cabecalho-secao--linha revelar">
<div>
<span class="rotulo">Áreas de cuidado</span>
<h2 class="titulo-secao">Caminhos de cuidado para <em>cada fase</em> da sua vida</h2>
</div>
<a class="link-seta" href="/especialidades">Ver todas as especialidades {icone("seta")}</a>
</div>
<div class="cartoes">{cartoes}</div>
</div>
</section>

<section class="secao secao--areia">
<div class="container medica">
<div class="medica__fotos revelar">
<img class="principal" src="/assets/img/dra-lorena-retrato.jpg" alt="Dra. Lorena Kramer sorrindo, de terninho claro, sentada em um sofá" width="899" height="1350" loading="lazy">
<img class="secundaria" src="/assets/img/dra-lorena-2.jpg" alt="Dra. Lorena Kramer sorrindo, ao lado de plantas" width="444" height="665" loading="lazy">
</div>
<div class="medica__texto revelar">
<span class="rotulo">Conheça a médica</span>
<h2>Dra. Lorena Kramer</h2>
<p class="lead">Médica com formação em Medicina de Família e Comunidade, Lorena acredita em um cuidado que começa pela escuta. Na Kramer, ela reúne a ciência da medicina de família e o olhar integrativo para acompanhar cada pessoa por inteiro, com proximidade e sem pressa.</p>
<ul class="credenciais">
<li><span>Formação</span><span>Medicina de Família e Comunidade, UNIFESP</span></li>
<li><span>Pós-graduação</span><span>Psiquiatria, Hospital Israelita Albert Einstein (SP)</span></li>
<li><span>Registro</span><span>{CLINICA['crm']} · Responsável técnica</span></li>
</ul>
<div class="botoes">
<a class="botao botao--primario" href="/contato?especialidade=emagrecimento#agendar">Agendar com a Dra. Lorena</a>
<a class="link-seta" href="/equipe" style="padding:14px 8px">Ler a biografia {icone("seta")}</a>
</div>
</div>
</div>
</section>

<section class="secao secao--escura">
<img class="marca-dagua" src="/assets/img/monograma-claro.png" alt="" style="right:-100px;top:-40px">
<div class="container" style="position:relative;z-index:1">
<div class="cabecalho-secao revelar">
<span class="rotulo rotulo--claro">Primeira consulta</span>
<h2 class="titulo-secao">Como funciona, <em>em três passos</em></h2>
</div>
<div class="passos revelar">
<div class="passo"><span class="passo__num">01</span><h3>Agende</h3><p>Escolha a área de cuidado, o formato e o melhor dia, pelo site ou pelo WhatsApp. A equipe confirma o horário com você.</p></div>
<div class="passo"><span class="passo__num">02</span><h3>Converse</h3><p>Uma consulta de cerca de 60 minutos para ouvir a sua história, entender sua rotina e avaliar sua saúde de forma completa.</p></div>
<div class="passo"><span class="passo__num">03</span><h3>Siga com um plano</h3><p>Você sai com um plano possível e individual, e conta com retornos para ajustarmos o caminho juntos.</p></div>
</div>
</div>
</section>

<section class="secao secao--branca">
<div class="container citacao revelar">
<span class="citacao__aspas">{icone("aspas")}</span>
<blockquote>Todo excesso esconde uma falta.</blockquote>
<p>Nem todo comportamento precisa de julgamento: alguns precisam de compreensão, acolhimento e cuidado. É assim que olhamos para o peso, para as emoções e para a rotina de quem chega até nós.</p>
<a class="link-seta" href="/sobre">Conheça a nossa abordagem {icone("seta")}</a>
</div>
</section>

<section class="secao">
<div class="container faq">
<div class="cabecalho-secao revelar" style="margin-bottom:0">
<span class="rotulo">Dúvidas frequentes</span>
<h2 class="titulo-secao">Antes de <em>marcar</em></h2>
<p class="lead">Não encontrou sua dúvida? Fale com a gente pelo WhatsApp, respondemos com carinho.</p>
<a class="link-seta" href="{LINK_WHATS}" target="_blank" rel="noopener">Perguntar no WhatsApp {icone("seta")}</a>
</div>
<div class="faq__lista revelar">{faq_html}</div>
</div>
</section>
""" + chamada_final() + rodape()


def pagina_especialidades():
    indice = "".join(f'<a href="#{a["chave"]}">{a["nome"]}</a>' for a in AREAS)
    blocos = ""
    for i, a in enumerate(AREAS):
        pq = "".join(f"<li>{x}</li>" for x in a["para_quem"])
        como = "".join(f"<li>{x}</li>" for x in a["como"])
        blocos += f"""<article class="especialidade" id="{a['chave']}">
<div class="especialidade__lado revelar">
<span class="cartao__icone">{icone(a['icone'])}</span>
<span class="numero">0{i + 1} / 03</span>
<h2>{a['nome']}</h2>
<p style="color:var(--oliva-claro)">{a['curta']}</p>
<div class="botoes"><a class="botao botao--primario" href="/contato?especialidade={a['chave']}#agendar">{icone("agenda")}Agendar consulta</a></div>
</div>
<div class="especialidade__corpo revelar">
<p>{a['intro']}</p>
<div class="bloco-info">
<div><h3>Para quem é</h3><ul class="lista-check">{pq}</ul></div>
<div><h3>Como é o cuidado</h3><ul class="lista-check">{como}</ul></div>
</div>
<div class="bloco-info">
<div><h3>Formato</h3><p class="nota" style="font-size:15px">Primeira consulta de cerca de 60 minutos, presencial em Teresópolis ou por telemedicina.</p></div>
<div><h3>Com quem</h3><p class="nota" style="font-size:15px">Dra. Lorena Kramer, {CLINICA['crm']}. <a href="/equipe">Conheça a médica</a>.</p></div>
</div>
</div>
</article>"""
    return cabeca(
        "Especialidades | Clínica Kramer Saúde Integrada",
        "Emagrecimento, saúde mental e psiquiatria, medicina integrativa e de família em Teresópolis, RJ. Conheça cada área de cuidado da Clínica Kramer.",
        "especialidades.html",
    ) + topo("especialidades.html") + topo_pagina(
        "Especialidades",
        "Caminhos de cuidado para <em>cada fase</em> da sua vida",
        "Três áreas que conversam entre si. Porque o peso, as emoções e a rotina fazem parte da mesma história, e é assim que cuidamos de você.",
        "Especialidades",
    ).replace("</p>\n</div>\n<div class=\"revelar\"", f"</p>\n<div class=\"indice\">{indice}</div>\n</div>\n<div class=\"revelar\"", 1) + f"""
<section class="secao" style="padding-top:clamp(24px,4vw,48px)">
<div class="container">{blocos}</div>
</section>
<section class="secao secao--areia">
<div class="container">
<div class="cabecalho-secao cabecalho-secao--centro revelar">
<span class="rotulo">Olhar integrativo</span>
<h2 class="titulo-secao">O que faz parte <em>da conversa</em></h2>
<p class="lead">Em todas as áreas, olhamos para os pilares que sustentam a saúde no dia a dia.</p>
</div>
<div class="pilares revelar">
<div class="pilar">{icone("prato")}<h3>Alimentação</h3><p>Comer bem sem regras impossíveis.</p></div>
<div class="pilar">{icone("sono")}<h3>Sono</h3><p>Descanso que recupera corpo e mente.</p></div>
<div class="pilar">{icone("movimento")}<h3>Movimento</h3><p>Atividade física possível para você.</p></div>
<div class="pilar">{icone("mente")}<h3>Emoções</h3><p>Ansiedade, estresse e autocuidado.</p></div>
<div class="pilar">{icone("rotina")}<h3>Rotina</h3><p>Pequenas mudanças que se sustentam.</p></div>
</div>
</div>
</section>
""" + chamada_final() + rodape()


def pagina_equipe():
    return cabeca(
        "Equipe | Dra. Lorena Kramer | Clínica Kramer Saúde Integrada",
        "Conheça a Dra. Lorena Kramer, responsável técnica da Clínica Kramer Saúde Integrada em Teresópolis. Formação em Medicina de Família e Comunidade pela UNIFESP e pós-graduação em Psiquiatria pelo Albert Einstein.",
        "equipe.html",
    ) + topo("equipe.html") + topo_pagina(
        "Equipe",
        "Quem cuida de <em>você</em>",
        "Um cuidado próximo começa por saber quem está do outro lado. Conheça quem recebe você na Kramer.",
        "Equipe",
    ) + f"""
<section class="secao" style="padding-top:clamp(24px,4vw,48px)">
<div class="container perfil">
<div class="perfil__foto revelar">
<img src="/assets/img/dra-lorena-1.jpg" alt="Dra. Lorena Kramer sentada, sorrindo, em ambiente claro com plantas" width="1066" height="1600">
</div>
<div class="perfil__corpo revelar">
<span class="rotulo">Responsável técnica</span>
<h2>Dra. Lorena Kramer</h2>
<p class="perfil__cargo">Médica · {CLINICA['crm']}</p>
<div class="perfil__bio">
<p>Sou médica com formação em Medicina de Família e Comunidade pela UNIFESP e pós-graduada em Psiquiatria pelo Hospital Israelita Albert Einstein, em São Paulo. Escolhi a medicina de família porque acredito em cuidar da pessoa inteira, e não apenas de um sintoma.</p>
<p>No consultório, percebi que o peso e as emoções quase sempre caminham juntos. Por isso fundei a Kramer: um lugar onde há tempo para ouvir, onde ninguém é julgado e onde cada plano de cuidado é construído junto com quem está sendo cuidado.</p>
<p>Meu trabalho une a ciência da medicina a um olhar integrativo, que inclui alimentação, sono, movimento, emoções e rotina. O objetivo é sempre o mesmo: um caminho possível, sustentável e feito para a sua vida.</p>
</div>
<ul class="credenciais">
<li><span>Formação</span><span>Medicina de Família e Comunidade, UNIFESP</span></li>
<li><span>Pós-graduação</span><span>Psiquiatria, Hospital Israelita Albert Einstein (SP)</span></li>
<li><span>Áreas</span><span>Emagrecimento, saúde mental e psiquiatria, medicina integrativa e de família</span></li>
<li><span>Registro</span><span>{CLINICA['crm']}</span></li>
</ul>
<div class="botoes">
<a class="botao botao--primario" href="/contato#agendar">{icone("agenda")}Agendar com a Dra. Lorena</a>
<a class="botao botao--contorno" href="https://www.instagram.com/{CLINICA['instagram_dra']}/" target="_blank" rel="noopener">{icone("insta")}@{CLINICA['instagram_dra']}</a>
</div>
</div>
</div>
</section>
<section class="secao secao--areia">
<div class="container">
<div class="cabecalho-secao revelar">
<span class="rotulo">Em consultório</span>
<h2 class="titulo-secao">Um espaço pensado para <em>acolher</em></h2>
</div>
<div class="galeria revelar">
<img src="/assets/img/dra-lorena-jaleco.jpg" alt="Dra. Lorena Kramer de jaleco branco, em pé" width="381" height="572" loading="lazy">
<img src="/assets/img/dra-lorena-2.jpg" alt="Dra. Lorena Kramer sentada no consultório, ao lado de plantas" width="444" height="665" loading="lazy">
<img src="/assets/img/dra-lorena-retrato.jpg" alt="Dra. Lorena Kramer sorrindo, de terninho claro, sentada em um sofá" width="899" height="1350" loading="lazy">
</div>
</div>
</section>
""" + chamada_final("Vamos marcar <em>sua conversa</em>?") + rodape()


def pagina_sobre():
    return cabeca(
        "Sobre | Clínica Kramer Saúde Integrada",
        "Saúde integrada é olhar para o todo. Conheça a história, a missão e os valores da Clínica Kramer em Teresópolis, RJ.",
        "sobre.html",
    ) + topo("sobre.html") + topo_pagina(
        "Sobre a Kramer",
        "Saúde integrada é <em>olhar para o todo</em>",
        "A Kramer nasceu da vontade de oferecer um cuidado em que você é ouvido de verdade.",
        "Sobre",
    ) + f"""
<section class="secao" style="padding-top:clamp(24px,4vw,48px)">
<div class="container dupla">
<img class="revelar" src="/assets/img/porta-marca.jpg" alt="Porta de madeira da clínica com plaquinha terracota da Kramer Saúde Integrada" width="957" height="718" loading="lazy">
<div class="dupla__texto revelar">
<span class="rotulo">Nossa história</span>
<h2 class="titulo-secao">Um consultório tranquilo, com a precisão de <em>uma clínica séria</em></h2>
<p>Acreditamos que todo excesso esconde uma falta. Por isso, peso, emoções, sono, alimentação e rotina fazem parte da mesma conversa. Em vez de respostas prontas, oferecemos tempo, escuta e um plano construído junto com você.</p>
<p>Em Santa Rosa, Teresópolis, criamos um ambiente sereno e acolhedor, onde a ciência médica e o cuidado humano andam lado a lado. E, para quem está longe, a telemedicina leva esse mesmo cuidado até você.</p>
</div>
</div>
</section>
<section class="secao secao--escura">
<img class="marca-dagua" src="/assets/img/monograma-claro.png" alt="" style="left:-120px;bottom:-80px">
<div class="container" style="position:relative;z-index:1">
<div class="cabecalho-secao revelar">
<span class="rotulo rotulo--claro">Missão</span>
<h2 class="titulo-secao">Cuidar de pessoas por inteiro, <em>com ciência e acolhimento</em>, para que encontrem um caminho de saúde possível e duradouro.</h2>
</div>
<div class="valores revelar">
<div class="valor"><span class="numero">01</span><h3>Acolhimento</h3><p>Falamos com a pessoa, não com o "paciente". Cada história é ouvida com respeito.</p></div>
<div class="valor"><span class="numero">02</span><h3>Segurança</h3><p>Condutas embasadas e claras, sem promessas de cura nem atalhos.</p></div>
<div class="valor"><span class="numero">03</span><h3>Serenidade</h3><p>Tempo para conversar, ritmo calmo e um ambiente pensado para o bem-estar.</p></div>
<div class="valor"><span class="numero">04</span><h3>Integração</h3><p>Corpo, mente e rotina na mesma conversa, porque é assim que a vida acontece.</p></div>
</div>
</div>
</section>
<section class="secao">
<div class="container dupla">
<div class="dupla__texto revelar">
<span class="rotulo">Nossa identidade</span>
<h2 class="titulo-secao">Duas letras que <em>se encontram</em></h2>
<p>O monograma KK, espelhado e entrelaçado, traduz o que fazemos: unir partes que costumam ser tratadas separadas. O terracota fala de terra, calor e acolhimento; o verde-oliva, de equilíbrio e natureza.</p>
<a class="link-seta" href="/especialidades">Conheça as especialidades {icone("seta")}</a>
</div>
<img class="revelar" src="/assets/img/chaveiro-marca.jpg" alt="Chaveiro terracota com o logotipo Kramer Saúde Integrada" width="778" height="619" loading="lazy">
</div>
</section>
""" + chamada_final() + rodape()


def pagina_contato():
    opcoes = "".join(f'<option value="{a["nome"]}" data-chave="{a["chave"]}">{a["nome"]}</option>' for a in AREAS)
    return cabeca(
        "Contato e agendamento | Clínica Kramer Saúde Integrada",
        "Agende sua consulta online ou pelo WhatsApp (21) 98517-3159. Clínica Kramer Saúde Integrada, Estrada Santa Rosa, Teresópolis, RJ.",
        "contato.html",
    ) + topo("contato.html") + topo_pagina(
        "Contato",
        "Vamos marcar <em>sua conversa</em>?",
        "Preencha o pedido de agendamento: a mensagem chega pronta no WhatsApp da clínica e a nossa equipe confirma o horário com você.",
        "Contato e agendamento",
    ) + f"""
<section class="secao" style="padding-top:clamp(16px,3vw,32px)">
<div class="container contato">
<form class="formulario revelar" id="form-agendamento" novalidate>
<div id="agendar" style="scroll-margin-top:120px;display:flex;flex-direction:column;gap:10px">
<span class="rotulo">Agendamento online</span>
<h2>Pedido de consulta</h2>
</div>
<div class="campos">
<div class="campo"><label for="nome">Nome completo</label><input id="nome" name="nome" type="text" autocomplete="name" required></div>
<div class="campo"><label for="telefone">WhatsApp com DDD</label><input id="telefone" name="telefone" type="tel" inputmode="tel" autocomplete="tel" placeholder="(21) 90000-0000" required></div>
<div class="campo campo--inteiro"><label for="especialidade">Área de cuidado</label>
<select id="especialidade" name="especialidade">{opcoes}<option value="Ainda não sei, quero orientação" data-chave="orientacao">Ainda não sei, quero orientação</option></select></div>
<div class="campo campo--inteiro"><fieldset><legend>Formato</legend><div class="opcoes">
<label class="opcao"><input type="radio" name="modalidade" value="Presencial em Teresópolis" checked><span>Presencial</span></label>
<label class="opcao"><input type="radio" name="modalidade" value="Telemedicina (vídeo)"><span>Telemedicina</span></label>
</div></fieldset></div>
<div class="campo"><label for="data">Melhor dia</label><input id="data" name="data" type="date" required></div>
<div class="campo"><fieldset><legend>Período</legend><div class="opcoes">
<label class="opcao"><input type="radio" name="periodo" value="Manhã" checked><span>Manhã</span></label>
<label class="opcao"><input type="radio" name="periodo" value="Tarde"><span>Tarde</span></label>
</div></fieldset></div>
<div class="campo campo--inteiro"><label for="mensagem">Conte um pouco o que você busca (opcional)</label><textarea id="mensagem" name="mensagem" maxlength="600"></textarea></div>
</div>
<label class="consentimento"><input type="checkbox" name="aceite" id="aceite"><span>Autorizo a Clínica Kramer a entrar em contato comigo pelo WhatsApp para confirmar o agendamento. Meus dados não serão usados para outros fins.</span></label>
<p class="erro" role="alert" aria-live="polite"></p>
<div class="botoes"><button class="botao botao--primario" type="submit">{icone("whats")}Enviar pedido pelo WhatsApp</button></div>
<p class="nota sucesso" hidden>Pronto! Sua mensagem está pronta. Se o WhatsApp não abriu sozinho, <a href="{LINK_WHATS}" target="_blank" rel="noopener">toque aqui para enviar</a>.</p>
<p class="nota">Seu horário só fica reservado depois da confirmação da equipe. Em caso de urgência ou emergência, procure o pronto-atendimento mais próximo ou ligue 192.</p>
</form>
<aside class="contato__lado revelar">
<div class="info-cartao">
<img class="marca-dagua" src="/assets/img/monograma-claro.png" alt="" style="right:-60px;bottom:-50px;width:240px;opacity:.08">
<h3>Fale com a gente</h3>
<div class="info-linha">{icone("whats")}<div><strong>WhatsApp</strong><a href="{LINK_WHATS}" target="_blank" rel="noopener">{CLINICA['whatsapp_exibir']}</a></div></div>
<div class="info-linha">{icone("local")}<div><strong>Endereço</strong>{CLINICA['endereco']}<br>CEP {CLINICA['cep']}<br><a href="{MAPA_LINK}" target="_blank" rel="noopener">Abrir no mapa</a></div></div>
<div class="info-linha">{icone("insta")}<div><strong>Instagram</strong><a href="https://www.instagram.com/{CLINICA['instagram_clinica']}/" target="_blank" rel="noopener">@{CLINICA['instagram_clinica']}</a><br><a href="https://www.instagram.com/{CLINICA['instagram_dra']}/" target="_blank" rel="noopener">@{CLINICA['instagram_dra']}</a></div></div>
<div class="info-linha">{icone("relogio")}<div style="width:100%"><strong>Horários</strong>
<table class="horarios"><tbody>
<tr><td>Segunda a sexta</td><td>8h às 18h</td></tr>
<tr><td>Sábado</td><td>8h às 12h</td></tr>
<tr><td>Domingo e feriados</td><td>Fechado</td></tr>
</tbody></table></div></div>
</div>
<div class="mapa"><iframe src="{MAPA}" title="Mapa da localização da Clínica Kramer em Teresópolis" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
</aside>
</div>
</section>
""" + rodape()


def pagina_404():
    return cabeca("Página não encontrada | Clínica Kramer", "Página não encontrada.", "404.html") + topo("") + topo_pagina(
        "Erro 404", "Esta página <em>não existe</em>", "O endereço pode ter mudado. Volte ao início ou fale com a gente pelo WhatsApp.", "Página não encontrada"
    ) + f"""<section class="secao" style="padding-top:0"><div class="container">{botoes_agendar()}</div></section>""" + rodape()


def main():
    paginas = {
        "index.html": pagina_inicio(),
        "especialidades.html": pagina_especialidades(),
        "equipe.html": pagina_equipe(),
        "sobre.html": pagina_sobre(),
        "contato.html": pagina_contato(),
        "404.html": pagina_404(),
    }
    for nome, html in paginas.items():
        (SAIDA / nome).write_text(html, encoding="utf-8")
        print("gerado", nome, len(html), "bytes")


if __name__ == "__main__":
    main()
