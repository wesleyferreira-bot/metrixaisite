#!/usr/bin/env python3
"""Gera as páginas estáticas do site ai.metrixconsultoria.com a partir de _build/pages + _build/partials.

Uso:  python3 _build/build.py
As páginas geradas são HTML puro (o servidor não roda build). Edite o conteúdo em _build/pages/,
o cabeçalho/rodapé em _build/partials/ e rode de novo. Não edite os index.html gerados à mão."""
import json, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
B = ROOT / "_build"
V = datetime.datetime.now().strftime("%Y%m%d%H%M")
FAVICON = (B / "partials/_favicon.txt").read_text().strip()
HEAD = (B / "partials/head.html").read_text()
FOOT = (B / "partials/footer.html").read_text()
OG_BASE = "https://orxznqmpelrtciiqltfz.supabase.co/storage/v1/object/public/site-publico/og/"

INTERESSES = [("sdr_ia", "Atendimento com IA (WhatsApp, Instagram e ligação)"), ("departamento_ia", "Implementação de IA na empresa"),
              ("workshop", "Workshop de IA — 29 e 30/01"), ("suporte", "Já sou cliente — suporte")]

ESTIMATIVA_NOTA = ("Estimativas da Metrix com base em referências de mercado (custo médio de um atendente com encargos e "
                   "parâmetros comuns de mídia e operação). Não são resultados auditados; os números do cliente estão indicados como tal.")

def _logo(n, alt):
    return f'<img src="/assets/brands/{n}.svg" alt="{alt}" width="22" height="22">'

PHONE_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
CRM_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="#0E9F8E" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="9" r="3.2"/><path d="M3.5 19a5.5 5.5 0 0 1 11 0"/><path d="M16 7h5M16 11h5M17 15h4"/></svg>'
ERP_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="#6D3AED" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="3"/><path d="M3 9h18M8 13h3M8 16h6"/></svg>'

FONTES = [(_logo("whatsapp","WhatsApp"),"WhatsApp"),(_logo("instagram","Instagram"),"Instagram"),(PHONE_SVG,"Telefone"),
          (CRM_SVG,"CRM"),(ERP_SVG,"ERP"),(_logo("googlesheets","Planilhas"),"Planilhas"),
          (_logo("googlecalendar","Agenda"),"Agenda"),(_logo("meta","Meta Ads"),"Meta Ads"),(_logo("google","Google"),"Google")]
IAS = [("claude","Claude","Anthropic"),("openai","ChatGPT","OpenAI"),("gemini","Gemini","Google"),("grok","Grok","xAI"),("deepseek","DeepSeek","DeepSeek")]

HUB_OUT = {
  "home": ["Atende e vende 24 horas","Dashboards e alertas","Rotinas no automático","Time que sabe usar IA"],
  "at":   ["Responde em segundos","Qualifica e agenda","Proposta, contrato e pagamento","CRM atualizado sozinho"],
  "impl": ["Dashboard com IA","Alerta antes do prejuízo","Rotinas no automático","Custo por canal e por venda"],
  "ws":   ["Agente no WhatsApp","Dashboard com IA","Automações","Criativos e anúncios com IA"],
}
HUB_TIT = {
  "home": ("Como funciona","Sua empresa e as melhores IAs, conectadas na Metrix"),
  "at":   ("Como funciona","Seus canais e as IAs, conectados num agente só"),
  "impl": ("Como funciona","Tudo da sua empresa conectado num centro com IA"),
  "ws":   ("O que você aprende a montar","O mesmo centro de IA que a Metrix monta para as empresas"),
}

def hub(v):
    eb, tit = HUB_TIT[v]
    fontes = "".join(f'<li>{ic}<span>{n}</span></li>' for ic, n in FONTES)
    ias = "".join(f'<li><img src="/assets/brands/{f}.svg" alt="" width="22" height="22"><span>{n}</span></li>' for f, n, _ in IAS)
    outs = "".join(f'<li><i aria-hidden="true">✓</i>{o}</li>' for o in HUB_OUT[v])
    return f'''  <section class="section" id="como-conecta">
    <div class="section__head reveal">
      <span class="eyebrow">{eb}</span>
      <h2 class="section__title">{tit}</h2>
    </div>
    <div class="mx-hub reveal" aria-label="Sua empresa e as IAs conectadas na Metrix, gerando a sua operação com IA">
      <div class="mx-hub__side mx-hub__side--l"><small>Sua empresa</small><ul>{fontes}</ul></div>
      <div class="mx-hub__core"><div class="mx-hub__orb"><img src="/assets/logo.svg" alt="Metrix" width="46" height="48"></div><b>Metrix</b><span>o cérebro do seu negócio</span></div>
      <div class="mx-hub__side mx-hub__side--r"><small>IAs conectadas</small><ul>{ias}</ul></div>
      <div class="mx-hub__base"><small>Sua operação com IA</small><ul>{outs}</ul><p>Mais rápida, mais barata e com mais performance.</p></div>
    </div>
  </section>'''

def cases(titulo="Cases reais, números de verdade."):
    return f'''  <section class="section" id="cases">
    <div class="section__head reveal">
      <span class="eyebrow">Cases</span>
      <h2 class="section__title">{titulo}</h2>
      <p class="section__lead">Operações que rodam hoje com a Metrix. Por confidencialidade, não divulgamos o nome das empresas.</p>
    </div>

    <article class="mx-case6 mx-case6--big reveal">
      <figure class="mx-case6__img"><img src="/assets/img/varejo.jpg" alt="Loja de varejo" width="1000" height="600"><span class="mx-case6__tag">Varejo · Atendimento com IA</span></figure>
      <div class="mx-case6__body">
        <h3>A IA assumiu o atendimento de 35 pessoas</h3>
        <div class="mx-case6__nums">
          <div><b>20 mil</b><span>leads por mês</span></div>
          <div><b>48%</b><span>agendam</span></div>
          <div><b>45%</b><span>comparecem</span></div>
          <div><b>60%</b><span>compram</span></div>
        </div>
        <div class="mx-case6__gain"><div><small>Economia estimada</small><b>R$ 1,6 mi/ano</b></div><div><small>Produtividade</small><b>2.600 vendas/mês</b></div></div>
      </div>
    </article>

    <div class="mx-case6__grid">
      <article class="mx-case6 reveal">
        <figure class="mx-case6__img"><img src="/assets/img/lojas.jpg" alt="Rede de lojas" width="1000" height="600"><span class="mx-case6__tag">Rede de lojas · Implementação</span></figure>
        <div class="mx-case6__body"><h3>Do anúncio ao estoque numa tela só</h3>
          <ul class="mx-case6__list"><li>Custo do lead e da venda por canal, criativo e público</li><li>Marketing, financeiro, estoque e logística juntos</li></ul>
          <div class="mx-case6__gain"><div><small>Verba realocada</small><b>10% a 20%</b></div><div><small>Relatórios a menos</small><b>30h/semana</b></div></div></div>
      </article>
      <article class="mx-case6 reveal">
        <figure class="mx-case6__img mx-case6__img--ill mx-ill--taxi"><svg viewBox="0 0 64 64" aria-hidden="true"><rect x="10" y="26" width="44" height="18" rx="6" fill="#F5C542"/><path d="M18 26l5-9h18l5 9" fill="#F5C542"/><rect x="25" y="12" width="14" height="6" rx="2" fill="#fff"/><circle cx="20" cy="45" r="5" fill="#0B1029"/><circle cx="44" cy="45" r="5" fill="#0B1029"/><rect x="24" y="20" width="16" height="6" rx="1.5" fill="#BFD5FF"/></svg><span class="mx-case6__tag">Táxi · Voz + WhatsApp</span></figure>
        <div class="mx-case6__body"><h3>A IA atende a ligação e despacha a corrida</h3>
          <ul class="mx-case6__list"><li>Atende, gera a corrida e manda o link de acompanhamento</li><li>Cancelamento e ajuda pelo WhatsApp</li></ul>
          <div class="mx-case6__gain"><div><small>Economia estimada</small><b>R$ 25 a 40 mil/mês</b></div><div><small>Fila de espera</small><b>zero, 24h</b></div></div></div>
      </article>
    </div>

    <div class="mx-case6__grid mx-case6__grid--3">
      <article class="mx-case6 mx-case6--sm reveal"><figure class="mx-case6__img mx-case6__img--ill mx-ill--clin"><svg viewBox="0 0 64 64" aria-hidden="true"><rect x="14" y="10" width="36" height="44" rx="6" fill="#fff"/><rect x="26" y="20" width="12" height="4" rx="2" fill="#E5484D"/><rect x="30" y="16" width="4" height="12" rx="2" fill="#E5484D"/><path d="M22 36h20M22 42h14" stroke="#9AA4C2" stroke-width="3" stroke-linecap="round"/></svg><span class="mx-case6__tag">Clínica</span></figure><div class="mx-case6__body"><h3>Anamnese gerada sozinha</h3><p>WhatsApp ligado ao sistema da clínica, de ponta a ponta.</p></div></article>
      <article class="mx-case6 mx-case6--sm reveal"><figure class="mx-case6__img mx-case6__img--ill mx-ill--med"><svg viewBox="0 0 64 64" aria-hidden="true"><path d="M32 54s-18-10-18-24a10 10 0 0 1 18-6 10 10 0 0 1 18 6c0 14-18 24-18 24z" fill="#fff"/><path d="M20 32h7l3-6 4 12 3-6h7" stroke="#0E9F8E" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="mx-case6__tag">Medicina do trabalho</span></figure><div class="mx-case6__body"><h3>Atendimento e equipe integrados</h3><p>WhatsApp, gestão e CRM no mesmo fluxo.</p></div></article>
      <article class="mx-case6 mx-case6--sm reveal"><figure class="mx-case6__img"><img src="/assets/img/construtora.jpg" alt="Obra de construtora" width="1000" height="600"><span class="mx-case6__tag">Construtora</span></figure><div class="mx-case6__body"><h3>Custo de obra mais rápido</h3><p>Fechamento e custos de cada obra no automático.</p></div></article>
    </div>
    <p class="mx-small mx-center reveal" style="margin-top:18px">{ESTIMATIVA_NOTA}</p>
  </section>'''

PROVEDORES = '''  <section class="section" id="provedores">
    <div class="section__head reveal">
      <span class="eyebrow">Provedores de IA</span>
      <h2 class="section__title">As IAs que utilizamos nos projetos</h2>
      <p class="section__lead">Usamos a melhor IA para cada tarefa. O consumo é contratado no nome da sua empresa.</p>
    </div>
    <ul class="mx-ias reveal">''' + "".join(f'<li><img src="/assets/brands/{f}.svg" alt="" width="40" height="40"><b>{n}</b><span>{c}</span></li>' for f, n, c in IAS) + '''</ul>
  </section>'''

def contato(interesse, pagina, titulo, texto, volume=False):
    opts = "\n".join(f'            <option value="{v}"{" selected" if v == interesse else ""}>{r}</option>' for v, r in INTERESSES)
    vol = ""
    if volume:
        vol = '''        <label class="mx-field"><span>Atendimentos por mês no WhatsApp <em>(opcional)</em></span>
          <select class="mx-select" name="volume"><option value="">Selecione</option><option>Até 300</option><option>300 a 1.000</option><option>1.000 a 5.000</option><option>Mais de 5.000</option></select>
        </label>
'''
    return f'''  <section class="section" id="contato">
    <div class="mx-contact">
      <div class="reveal">
        <span class="eyebrow">Fale com a gente</span>
        <h2 class="section__title">{titulo}</h2>
        <p class="section__lead">{texto}</p>
        <ul class="mx-list mx-list--light" style="margin-top:22px">
          <li>Resposta em segundos pelo WhatsApp, 24 horas</li>
          <li>Diagnóstico sem compromisso</li>
          <li>Seus dados usados só para este contato</li>
        </ul>
        <div class="mx-actions" style="margin-top:26px">
          <a class="btn btn--wa" href="#contato" data-mx-wa="{interesse}" data-mx-origem="contato"><i class="mx-ic mx-ic--wa" aria-hidden="true"></i>Chamar no WhatsApp</a>
        </div>
      </div>
      <div class="mx-form-card reveal">
        <h3>Prefere que a gente chame você?</h3>
        <p class="mx-small">Leva 30 segundos. A conversa continua no WhatsApp.</p>
        <form class="mx-form" data-mx-form="{pagina}" novalidate>
          <label class="mx-field">Sobre o que você quer falar?
            <select class="mx-select" name="interesse" required>
{opts}
            </select>
          </label>
          <div class="mx-row">
            <label class="mx-field">Nome<input class="mx-input" name="nome" autocomplete="name" required /></label>
            <label class="mx-field">Empresa<input class="mx-input" name="empresa" autocomplete="organization" /></label>
          </div>
          <div class="mx-row">
            <label class="mx-field">WhatsApp com DDD<input class="mx-input" name="whatsapp" inputmode="tel" autocomplete="tel" placeholder="(11) 90000-0000" required /></label>
            <label class="mx-field"><span>E-mail <em>(opcional)</em></span><input class="mx-input" name="email" type="email" autocomplete="email" /></label>
          </div>
{vol}          <label class="mx-field"><span>Mensagem <em>(opcional)</em></span><textarea class="mx-textarea" name="mensagem" rows="3" placeholder="Conte rapidamente o que você precisa"></textarea></label>
          <div class="mx-hp" aria-hidden="true"><label>Não preencha<input name="website" tabindex="-1" autocomplete="off" /></label></div>
          <button class="btn btn--primary" type="submit">Enviar e abrir o WhatsApp</button>
          <div class="mx-form__msg" role="status" aria-live="polite"></div>
          <p class="mx-small">Seus dados são usados só para este contato. <a href="/privacidade.html">Política de privacidade</a>.</p>
        </form>
      </div>
    </div>
  </section>'''

ORG = {"@context": "https://schema.org", "@type": "Organization", "name": "Metrix AI — Metrix Consultoria",
       "url": "https://ai.metrixconsultoria.com/", "description": "Atendimento com IA, Implementação de IA e Workshop de IA para empresas.",
       "address": {"@type": "PostalAddress", "streetAddress": "Alameda Terracota, 185, sala 708", "addressLocality": "São Caetano do Sul",
                   "addressRegion": "SP", "postalCode": "09531-190", "addressCountry": "BR"}}
EVENT = {"@context": "https://schema.org", "@type": "Event", "name": "Workshop de IA — Metrix",
         "description": "Workshop presencial de 2 dias: agente de atendimento com IA, IA conectada aos sistemas da empresa, dashboards, automações e marketing com IA.",
         "startDate": "2027-01-29T09:00:00-03:00", "endDate": "2027-01-30T18:00:00-03:00",
         "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled",
         "location": {"@type": "Place", "name": "São Caetano do Sul/SP",
                      "address": {"@type": "PostalAddress", "streetAddress": "Alameda Terracota", "addressLocality": "São Caetano do Sul",
                                  "addressRegion": "SP", "addressCountry": "BR"}},
         "image": [OG_BASE + "workshop.jpg"],
         "organizer": {"@type": "Organization", "name": "Metrix AI", "url": "https://ai.metrixconsultoria.com/"},
         "offers": {"@type": "Offer", "url": "https://ai.metrixconsultoria.com/workshop-ia/", "price": "2999.99", "priceCurrency": "BRL",
                    "availability": "https://schema.org/InStock", "validFrom": "2026-12-14T00:00:00-03:00"}}

REDIRECTS = [("sdr-ia/index.html", "/atendimento-ia/"), ("departamento-de-ia/index.html", "/implementacao-ia/"),
             ("academy/index.html", "/workshop-ia/")]

PAGES = [
    dict(src="home.html", out="index.html", page="home", interesse="sdr_ia", path="/",
         title="Metrix AI — Atendimento com IA, Implementação de IA e Workshop de IA",
         og="IA que atende, vende e faz a sua empresa andar sozinha",
         desc="Agente de IA que atende, agenda e vende no WhatsApp, no Instagram e por ligação. Plataforma de IA por área da empresa, entregue em até 6 meses. E o Workshop de IA de 29 e 30 de janeiro.",
         img="home.jpg", jsonld=ORG, cases=True,
         contato=("sdr_ia", "home", "Vamos colocar a IA para trabalhar na sua empresa?", "Conte o que você precisa. Se quiser, converse agora com a nossa IA no WhatsApp: é o mesmo tipo de atendimento que os seus clientes vão ter.", True)),
    dict(src="atendimento.html", out="atendimento-ia/index.html", page="atendimento-ia", interesse="sdr_ia", path="/atendimento-ia/", cur="AT", cases=True,
         title="Atendimento com IA no WhatsApp, Instagram e ligação | Metrix AI",
         og="Um agente de IA que atende, agenda e vende por você",
         desc="A Metrix cria o agente de IA da sua empresa no WhatsApp, no Instagram e por ligação. 3 modelos: atende e qualifica (R$ 5.500), atende e agenda (R$ 6.500) ou atende e vende (R$ 9.800), em até 12x.",
         img="sdr.jpg",
         contato=("sdr_ia", "atendimento-ia", "Quer ver o agente funcionando no seu caso?", "Converse com a nossa IA agora ou deixe seus dados que o nosso time chama você.", True)),
    dict(src="implementacao.html", out="implementacao-ia/index.html", page="implementacao-ia", interesse="departamento_ia", path="/implementacao-ia/", cur="IMPL", cases=True,
         title="Implementação de IA na sua empresa | Metrix AI",
         og="Uma plataforma de IA que mostra tudo e resolve antes de virar problema",
         desc="A Metrix desenvolve a plataforma de IA da sua empresa: sistemas conectados, dashboards, alertas e automações por área, além de marketing com IA. Entregue em até 6 meses. A partir de R$ 18.500.",
         img="departamento.jpg",
         contato=("departamento_ia", "implementacao-ia", "Por onde começar na sua empresa?", "Conte como funciona a sua operação hoje. O nosso time mostra qual área dá mais retorno primeiro.", False)),
    dict(src="workshop.html", out="workshop-ia/index.html", page="workshop", interesse="workshop", path="/workshop-ia/", cur="WS",
         title="Workshop de IA — 29 e 30 de janeiro | Metrix AI",
         og="Workshop de IA — 29 e 30 de janeiro, presencial",
         desc="2 dias presenciais para aprender a fazer o que a Metrix faz para as empresas: agente de atendimento com IA, IA conectada aos sistemas, dashboards, automações e marketing com IA. 80 vagas. R$ 2.999,99.",
         img="workshop.jpg", jsonld=EVENT,
         contato=("workshop", "workshop", "Garanta a sua vaga no workshop", "Deixe seus dados e o nosso time confirma a sua inscrição e o pagamento pelo WhatsApp. São 80 vagas.", False)),
    dict(src="obrigado.html", out="workshop-ia/obrigado/index.html", page="workshop-obrigado", interesse="workshop", path="/workshop-ia/obrigado/",
         title="Inscrição no Workshop de IA | Metrix AI", og="Workshop de IA",
         desc="Confirmação da inscrição no Workshop de IA.", img="workshop.jpg", robots="noindex", contato=None, contato_href="/#contato"),
    dict(src="api-oficial.html", out="api-oficial/index.html", page="api-oficial", interesse="sdr_ia", path="/api-oficial/",
         title="API Oficial do WhatsApp para empresas | Metrix AI",
         og="API oficial do WhatsApp configurada para a sua empresa",
         desc="Número da sua empresa na API oficial do WhatsApp, configurado pela Metrix: conta na Meta, modelos, vários atendentes e IA opcional.",
         img="sdr.jpg",
         contato=("sdr_ia", "api-oficial", "Pronto para ter um WhatsApp oficial?", "Fale com um especialista e entenda o melhor caminho para o seu número.", True)),
]

REDIRECT_HTML = '''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8" /><title>Metrix AI</title>
<meta name="robots" content="noindex" />
<link rel="canonical" href="https://ai.metrixconsultoria.com{dest}" />
<script>location.replace("{dest}" + location.search + location.hash);</script>
<meta http-equiv="refresh" content="0; url={dest}" />
</head><body><p>Esta página mudou de endereço: <a href="{dest}">continue aqui</a>.</p></body></html>
'''

def build():
    for p in PAGES:
        body = (B / "pages" / p["src"]).read_text()
        body = body.replace("{{CASES_BLOCK}}", cases() if p.get("cases") else "")
        body = body.replace("{{PROVEDORES_BLOCK}}", PROVEDORES)
        for _v in HUB_OUT:
            body = body.replace("{{HUB_%s}}" % _v.upper(), hub(_v))
        if p.get("contato"):
            body = body.replace("{{CONTATO_BLOCK}}", contato(*p["contato"]))
        else:
            body = body.replace("{{CONTATO_BLOCK}}", "")
        cur = p.get("cur", "")
        head = HEAD
        rep = {
            "{{TITLE}}": p["title"], "{{DESC}}": p["desc"], "{{PATH}}": p["path"], "{{OG_TITLE}}": p["og"],
            "{{OG_IMAGE}}": f'<meta property="og:image" content="{OG_BASE}{p["img"]}" />\n<meta property="og:image:width" content="1200" />\n<meta property="og:image:height" content="630" />\n',
            "{{ROBOTS}}": '<meta name="robots" content="noindex" />\n' if p.get("robots") else "",
            "{{FAVICON}}": FAVICON, "{{V}}": V, "{{PAGE}}": p["page"], "{{INTERESSE}}": p["interesse"],
            "{{CUR_AT}}": ' aria-current="page"' if cur == "AT" else "",
            "{{CUR_IMPL}}": ' aria-current="page"' if cur == "IMPL" else "",
            "{{CUR_WS}}": ' aria-current="page"' if cur == "WS" else "",
            "{{CONTATO}}": p.get("contato_href", "#contato"),
            "{{JSONLD}}": ('<script type="application/ld+json">' + json.dumps(p["jsonld"], ensure_ascii=False) + "</script>\n") if p.get("jsonld") else "",
        }
        for k, v in rep.items():
            head = head.replace(k, v)
        foot = FOOT.replace("{{V}}", V)
        html = head + "\n" + body + "\n" + foot
        assert "{{" not in html, (p["out"], html[html.index("{{"):html.index("{{") + 40])
        out = ROOT / p["out"]
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html)
        print(f"ok {p['out']:40s} {len(html):>7} bytes")
    for out, dest in REDIRECTS:
        o = ROOT / out
        o.parent.mkdir(parents=True, exist_ok=True)
        o.write_text(REDIRECT_HTML.format(dest=dest))
        print(f"ok {out:40s} -> {dest}")
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p in PAGES:
        if p.get("robots"): continue
        sitemap.append(f"  <url><loc>https://ai.metrixconsultoria.com{p['path']}</loc></url>")
    sitemap.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sitemap) + "\n")
    (ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\nDisallow: /_build/\nDisallow: /workshop-ia/obrigado/\nSitemap: https://ai.metrixconsultoria.com/sitemap.xml\n")
    print("ok sitemap.xml robots.txt")

if __name__ == "__main__":
    build()
