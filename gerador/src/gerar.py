"""Gera as artes do Instagram AQN (identidade v2) como HTML 1080x1350 / 1080x1080.
Uso: python3 gerar.py  -> escreve src/*.html ; renderizar com Chrome headless (ver render.sh)."""
import os
D = os.path.dirname(os.path.abspath(__file__))

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');
:root{--navy:#0B1E29;--gold:#BFA775;--dgold:#8D6C30;--ivory:#F3F0E8;--areia:#F8F4EC;--gray:#52606A}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:'Plus Jakarta Sans',sans-serif;color:var(--navy);position:relative}
.sq,.sq body{height:1080px}
.areia{background:var(--areia);background-image:linear-gradient(rgba(11,30,41,.055) 1px,transparent 1px),linear-gradient(90deg,rgba(11,30,41,.055) 1px,transparent 1px);background-size:54px 54px}
.navy{background:var(--navy);color:var(--ivory)}
.kick{font-family:'JetBrains Mono',monospace;font-size:24px;letter-spacing:.16em;text-transform:uppercase;color:var(--dgold)}
.navy .kick,.photo .kick{color:var(--gold)}
h1{font-size:92px;line-height:1.02;font-weight:800;letter-spacing:-.03em}
h1 span{color:var(--dgold)} .navy h1 span,.photo h1 span{color:var(--gold)}
.lead{font-size:32px;line-height:1.4;color:var(--gray)}
.navy .lead,.photo .lead{color:rgba(243,240,232,.8)}
.logo{position:absolute;left:84px;top:78px;height:56px}
.foot{position:absolute;left:84px;right:84px;bottom:64px;display:flex;justify-content:space-between;align-items:center;font-family:'JetBrains Mono',monospace;font-size:20px;letter-spacing:.1em;color:var(--gray)}
.navy .foot,.photo .foot{color:#9aa6ad}
.foot img{height:34px}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:contrast(1.08) saturate(1.05)}
.sh{position:absolute;inset:0}
.tag{position:absolute;background:var(--navy);color:var(--ivory);padding:40px 44px 26px;font-family:'JetBrains Mono',monospace;font-size:22px;box-shadow:0 40px 80px -30px rgba(0,0,0,.6)}
.tag:after{content:"";position:absolute;right:36px;top:36px;width:22px;height:22px;border-radius:50%;border:4px solid var(--gold)}
.tag.lt{background:var(--ivory);color:var(--navy)}.tag.lt:after{border-color:var(--navy)}
.tag .h{color:var(--gold);letter-spacing:.06em;padding-bottom:22px;border-bottom:1px solid rgba(243,240,232,.16);display:flex;gap:28px;padding-right:50px}
.tag .h i{font-style:normal;color:#8a979f}
.tag.lt .h{color:var(--dgold);border-color:var(--navy)}
.tag dl{display:grid;grid-template-columns:auto 1fr}
.tag dt,.tag dd{padding:17px 0;border-bottom:1px solid rgba(243,240,232,.08)}
.tag.lt dt,.tag.lt dd{border-color:rgba(11,30,41,.14)}
.tag dt{color:#8a979f;font-size:19px;letter-spacing:.06em;padding-right:36px;padding-top:21px}
.tag.lt dt{color:var(--gray)}
.tag dd{text-align:right;font-family:'Plus Jakarta Sans',sans-serif;font-size:27px}
.tag dl>*:nth-last-child(-n+2){border:0}
.st{display:inline-block;background:var(--gold);color:var(--navy);font-family:'JetBrains Mono',monospace;font-weight:500;font-size:20px;letter-spacing:.06em;padding:4px 14px}
.st.o{background:transparent;color:var(--gold);border:2px solid var(--gold)}
.st.n{background:var(--navy);color:var(--gold)}
.sev{display:inline-flex;gap:6px;vertical-align:middle}.sev i{width:30px;height:10px;background:rgba(243,240,232,.15)}.sev i.on{background:var(--gold)}
.mk{position:absolute;border:4px solid var(--gold)}
.mk span{position:absolute;left:-4px;right:-4px;top:100%;background:var(--gold);color:var(--navy);font-family:'JetBrains Mono',monospace;font-size:19px;text-align:center;padding:9px 0;white-space:nowrap}
.flow{display:flex;align-items:center;gap:14px;font-size:21px}
.flow span{border:2px solid rgba(11,30,41,.3);padding:9px 16px}
.flow span.on{background:var(--navy);color:var(--ivory);border-color:var(--navy)}
.flow i{width:26px;height:2px;background:var(--dgold)}
"""

def page(body, cls='', sq=False):
    return f"""<!DOCTYPE html><html lang="pt-BR" class="{'sq' if sq else ''}"><head><meta charset="utf-8"><style>{CSS}</style></head>
<body class="{cls}">{body}</body></html>"""

def foot(n, dark=False):
    sym = 'simbolo-dourado.png'
    return f'<div class="foot"><span>@AQNSOLUTIONS</span><span>{n}/09</span><img src="../img/{sym}" alt=""></div>'

P = {}

# 01 (topo esq.) manifesto
P['post01'] = page(f"""
<img class="logo" src="../img/horizontal-azul.png" alt="">
<div style="position:absolute;left:84px;top:300px;width:900px">
  <p class="kick">Engenharia e tecnologia sob medida</p>
  <h1 style="margin-top:34px">Você traz o problema. <span>Nós construímos a solução.</span></h1>
  <p class="lead" style="margin-top:40px;width:820px">Engenharia de integridade e desenvolvimento de sistemas para operações offshore.</p>
</div>
<div class="flow" style="position:absolute;left:84px;bottom:150px"><span>Problema</span><i></i><span>Diagnóstico</span><i></i><span>Solução</span><i></i><span class="on">Resultado em campo</span></div>
{foot('01')}""", 'areia')

# 02 aerial + tag
P['post02'] = page(f"""
<img class="bg" src="../img/aerial.jpg" alt="">
<div class="sh" style="background:linear-gradient(180deg,rgba(11,30,41,.85) 0%,rgba(11,30,41,.2) 40%,rgba(11,30,41,.25) 60%,rgba(11,30,41,.9) 100%)"></div>
<div style="position:absolute;left:84px;top:110px;width:900px">
  <p class="kick">Do campo ao relatório</p>
  <h1 style="margin-top:28px;font-size:84px;color:var(--ivory)">Cada achado tem nome, dono e fim.</h1>
</div>
<div class="tag" style="right:84px;bottom:150px;width:600px"><div class="h"><span>TAG M04-P3-117</span><i>FPSO · TOPSIDE</i></div>
<dl><dt>ACHADO</dt><dd>Corrosão em ligação</dd><dt>CONFIRMADO</dt><dd>Inspetor · martelo</dd><dt>AÇÃO</dt><dd>Reparo a frio</dd><dt>STATUS</dt><dd><span class="st">FECHADA</span></dd></dl></div>
{foot('02')}""", 'photo navy')

# 03 portfólio
def card(cls, code, img, title, desc, st, top):
    pc = 'rgba(243,240,232,.72)' if cls == '' else 'var(--gray)'
    return f"""<div class="tag {cls}" style="left:84px;right:84px;top:{top}px;padding:30px 36px 20px"><div class="h"><span>{code}</span><i>PORTFÓLIO</i></div>
<div style="display:grid;grid-template-columns:230px 1fr;gap:28px;margin-top:18px;align-items:center"><img src="../img/{img}" style="width:230px;height:120px;object-fit:cover" alt="">
<div><p style="font-family:'Plus Jakarta Sans';font-size:34px;font-weight:800;line-height:1.1">{title}</p><p style="font-family:'Plus Jakarta Sans';font-size:22px;color:{pc};margin-top:10px;line-height:1.35">{desc}</p><p style="margin-top:14px">{st}</p></div></div></div>"""
P['post03'] = page(f"""
<div style="position:absolute;left:84px;top:84px;width:900px"><p class="kick">Portfólio</p><h1 style="margin-top:22px;font-size:66px">Soluções prontas e soluções que <span>construímos com você.</span></h1></div>
{card('', 'SOL-01', 'drone.jpg', 'DROPS inteligente', 'Drone, nosso agente TAGUS e severidade confirmada em campo.', '<span class="st o">EM OPERAÇÃO</span>', 330)}
{card('', 'SOL-02', 'reparo.jpg', 'Gestão de notas SAP', 'Triagem, duplicadas e agrupamento por acesso.', '<span class="st o">EM OPERAÇÃO</span>', 640)}
{card('lt', 'SOL-03', 'fpso.jpg', 'A solução que você ainda não tem', 'Você descreve o problema. Nós desenhamos, construímos e implantamos.', '<span class="st n">SOB MEDIDA</span>', 950)}
""".replace('src="../img/drone.jpg.jpg"', ''), 'areia')
P['post03'] = P['post03'].replace('../img/drone.jpg.jpg', '../img/drone.jpg').replace('../img/reparo.jpg.jpg', '../img/reparo.jpg').replace('../img/fpso.jpg.jpg', '../img/fpso.jpg')

# 04 DROPS drone
P['post04'] = page(f"""
<img class="bg" src="../img/drone.jpg" style="object-position:30% 50%" alt="">
<div class="sh" style="background:linear-gradient(180deg,rgba(11,30,41,.9) 0%,rgba(11,30,41,.3) 38%,rgba(11,30,41,0) 55%,rgba(11,30,41,.85) 100%)"></div>
<div style="position:absolute;left:84px;top:110px;width:900px"><p class="kick">SOL-01 · DROPS inteligente</p>
<h1 style="margin-top:28px;font-size:80px;color:var(--ivory)">Inspeção, registro e correção <span>na mesma campanha.</span></h1></div>
<div class="tag" style="right:84px;bottom:150px;width:600px"><div class="h"><span>CAMPANHA DROPS</span><i>TOPSIDE</i></div>
<dl><dt>MAPEAMENTO</dt><dd>Drone + agente TAGUS</dd><dt>SEVERIDADE</dt><dd>Confirmada em campo</dd><dt>CORREÇÃO</dt><dd>No mesmo acesso</dd><dt>STATUS</dt><dd><span class="st o">EM OPERAÇÃO</span></dd></dl></div>
{foot('04')}""", 'photo navy')

# 05 método
steps = [('01','Imersão','Entendemos o problema no contexto da unidade.'),('02','Diagnóstico','Dados, campo e causa, com relatório técnico.'),('03','Concepção','Solução desenhada com o seu time.'),('04','Piloto','Desenvolvimento e teste com escopo fechado.'),('05','Implantação','Operação, treinamento e sustentação.')]
rows = ''.join(f'<div style="display:grid;grid-template-columns:110px 1fr;gap:20px;border-top:3px solid {"var(--gold)" if i==0 else "var(--navy)"};padding:22px 0 20px"><span style="font-family:JetBrains Mono;font-size:44px;color:var(--dgold);line-height:1">{n}</span><div><p style="font-size:36px;font-weight:800">{t}</p><p style="font-size:25px;color:var(--gray);margin-top:4px">{d}</p></div></div>' for i,(n,t,d) in enumerate(steps))
P['post05'] = page(f"""
<div style="position:absolute;left:84px;top:84px;width:900px"><p class="kick">Como trabalhamos</p><h1 style="margin-top:22px;font-size:70px">Divisão por fases, <span>com entregável em cada uma.</span></h1></div>
<div style="position:absolute;left:84px;right:84px;top:420px">{rows}</div>
{foot('05')}""", 'areia')

# 06 agente
P['post06'] = page(f"""
<img class="bg" src="../img/insp.jpg" style="transform:scaleX(-1);object-position:40% 50%" alt="">
<div class="sh" style="background:linear-gradient(180deg,rgba(11,30,41,.92) 0%,rgba(11,30,41,.4) 34%,rgba(11,30,41,0) 50%,rgba(11,30,41,.6) 100%)"></div>
<div style="position:absolute;left:84px;top:110px;width:920px"><p class="kick">TAGUS · nosso agente inteligente</p>
<h1 style="margin-top:28px;font-size:76px;color:var(--ivory)">O agente aponta. <span>O inspetor confirma.</span></h1></div>
<div class="mk" style="left:600px;top:560px;width:300px;height:270px"><span>TAGUS · CORROSÃO · 0,87</span></div>
<p class="lead" style="position:absolute;left:84px;bottom:150px;width:860px">Cada foto de campo é analisada pelo TAGUS, nosso agente inteligente. A severidade só vale depois do teste físico em campo.</p>
{foot('06')}""", 'photo navy')

# 07 SAP
P['post07'] = page(f"""
<div style="position:absolute;left:84px;top:84px;width:900px"><p class="kick">SOL-02 · Gestão de notas SAP</p><h1 style="margin-top:22px;font-size:78px">800 notas abertas. <span>Por onde começar?</span></h1>
<p class="lead" style="margin-top:30px;width:860px">Triamos, eliminamos duplicadas e agrupamos por acesso, para cada mobilização fechar mais pendências.</p></div>
<div class="tag" style="left:84px;right:84px;bottom:150px"><div class="h"><span>DESAFIO RECEBIDO</span><i>SAP · PM</i></div>
<dl><dt>PROBLEMA</dt><dd>Backlog de notas sem prioridade</dd><dt>DIAGNÓSTICO</dt><dd>Semana 1</dd><dt>PILOTO</dt><dd>Semana 6</dd><dt>STATUS</dt><dd><span class="st o">EM ANDAMENTO</span></dd></dl></div>
<p style="position:absolute;left:84px;bottom:110px;font-family:JetBrains Mono;font-size:17px;color:var(--gray);letter-spacing:.06em">EXEMPLO ILUSTRATIVO · PRAZOS VARIAM POR ESCOPO</p>
{foot('07')}""", 'areia')

# 08 +20 anos
P['post08'] = page(f"""
<img class="bg" src="../img/reparo.jpg" alt="" style="opacity:.45">
<div class="sh" style="background:linear-gradient(180deg,rgba(11,30,41,.95),rgba(11,30,41,.55) 60%,rgba(11,30,41,.95))"></div>
<img class="logo" src="../img/horizontal-marfim.png" alt="">
<div style="position:absolute;left:84px;top:330px;width:920px">
  <p style="font-size:250px;font-weight:800;letter-spacing:-.05em;line-height:.9;color:var(--gold)">+20</p>
  <p style="font-size:64px;font-weight:800;letter-spacing:-.02em;line-height:1.05;margin-top:20px">anos de experiência offshore do nosso time.</p>
  <p class="lead" style="margin-top:34px;width:840px">Integridade estrutural, inspeção e manutenção em unidades de produção, agora com engenharia de software própria.</p>
</div>
{foot('08')}""", 'photo navy')

# 09 sob medida CTA
P['post09'] = page(f"""
<img class="logo" src="../img/horizontal-azul.png" alt="">
<div style="position:absolute;left:84px;top:260px;width:920px"><p class="kick">SOL-03 · Sob medida</p>
<h1 style="margin-top:28px;font-size:80px">A solução que a sua operação precisa <span>ainda não existe? Nós construímos.</span></h1></div>
<div class="tag lt" style="left:84px;right:84px;bottom:150px"><div class="h"><span>APRESENTE UM DESAFIO</span><i>AQNSOLUTIONS.COM</i></div>
<dl><dt>VOCÊ</dt><dd>Descreve o problema</dd><dt>NÓS</dt><dd>Diagnosticamos e propomos</dd><dt>CONTATO</dt><dd>Link na bio</dd></dl></div>
{foot('09')}""", 'areia')

# avatar e destaques (1080x1080)
P['avatar'] = page('<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center"><img src="../img/simbolo-dourado.png" style="height:520px" alt=""></div>', 'navy', sq=True)
for i, lab in enumerate(['SOLUÇÕES', 'MÉTODO', 'CAMPO', 'TAGUS', 'CONTATO'], 1):
    P[f'destaque{i}'] = page(f'''<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:50px">
<div style="width:420px;height:420px;border-radius:50%;border:6px solid var(--gold);display:flex;align-items:center;justify-content:center;position:relative">
<span style="font-family:JetBrains Mono;font-size:150px;color:var(--gold);line-height:1">0{i}</span>
<span style="position:absolute;right:70px;top:70px;width:34px;height:34px;border-radius:50%;border:5px solid var(--gold)"></span></div>
<span style="font-family:JetBrains Mono;font-size:56px;letter-spacing:.14em;color:var(--ivory)">{lab}</span></div>''', 'navy', sq=True)

for k, v in P.items():
    open(os.path.join(D, k + '.html'), 'w').write(v)
print(len(P), 'arquivos')
