import os, re
src = open('/home/user/aqn-social/gerador/src/gerar.py').read()
ns = {'__file__': '/home/user/aqn-social/gerador/src/gerar.py'}
exec(src.split("P = {}")[0], ns)
page = ns['page']
OUT = '/home/user/aqn-social/gerador/src'
def foot(lbl):
    return f'<div class="foot"><span>@AQNSOLUTIONS</span><span>{lbl}</span><img src="../img/simbolo-dourado.png" alt=""></div>'
P = {}
P['drops'] = page(f"""
<img class="logo" src="../img/horizontal-azul.png" alt="">
<div style="position:absolute;left:84px;top:250px;width:920px"><p class="kick">Educação técnica · DROPS</p>
<h1 style="margin-top:28px;font-size:78px">Todo objeto que cai já foi <span>um achado em aberto.</span></h1>
<p class="lead" style="margin-top:30px;width:860px">DROPS é o programa de prevenção de queda de objetos em altura. Ele separa dois tipos de queda:</p></div>
<div class="tag" style="left:84px;right:84px;bottom:150px"><div class="h"><span>DROPS · GLOSSÁRIO</span><i>TOPSIDE</i></div>
<dl><dt>ESTÁTICA</dt><dd>Cai sozinho: corrosão, vibração, fixação</dd><dt>DINÂMICA</dt><dd>Cai por impacto ou operação</dd><dt>PREVENÇÃO</dt><dd>Inspeção + fixação secundária</dd><dt>STATUS</dt><dd><span class="st">FECHAR NO CAMPO</span></dd></dl></div>
{foot('EDUCAÇÃO TÉCNICA')}""", 'areia')
P['embarque'] = page(f"""
<img class="bg" src="../img/corda.jpg" alt="">
<div class="sh" style="background:linear-gradient(180deg,rgba(11,30,41,.92) 0%,rgba(11,30,41,.35) 38%,rgba(11,30,41,.1) 55%,rgba(11,30,41,.9) 100%)"></div>
<div style="position:absolute;left:84px;top:110px;width:920px"><p class="kick">Campo e bastidores</p>
<h1 style="margin-top:28px;font-size:80px;color:var(--ivory)">A campanha começa <span>antes do embarque.</span></h1></div>
<div class="tag" style="right:84px;bottom:150px;width:660px"><div class="h"><span>PRÉ-EMBARQUE</span><i>CHECKLIST</i></div>
<dl><dt>ROTA</dt><dd>Áreas agrupadas por acesso</dd><dt>NOTAS</dt><dd>Pendências da área no escopo</dd><dt>KIT</dt><dd>Material de reparo a bordo</dd><dt>STATUS</dt><dd><span class="st o">PRONTO P/ EMBARQUE</span></dd></dl></div>
{foot('CAMPO')}""", 'photo navy')
items = [('01','Fixação sem trava secundária','Parafuso, grampo ou suporte sem contrapino, arame ou cabo de segurança.'),('02','Corrosão em suporte','Luminárias, bandejas e caixas presas a estruturas que perderam seção.'),('03','Item temporário esquecido','Ferramenta, abraçadeira ou proteção deixada em altura após um serviço.')]
rows = ''.join(f'<div style="display:grid;grid-template-columns:110px 1fr;gap:20px;border-top:3px solid {"var(--gold)" if i==0 else "var(--navy)"};padding:26px 0 24px"><span style="font-family:JetBrains Mono;font-size:44px;color:var(--dgold);line-height:1">{n}</span><div><p style="font-size:38px;font-weight:800">{t}</p><p style="font-size:26px;color:var(--gray);margin-top:6px;line-height:1.35">{d}</p></div></div>' for i,(n,t,d) in enumerate(items))
P['achados'] = page(f"""
<div style="position:absolute;left:84px;top:84px;width:920px"><p class="kick">Educação técnica · DROPS</p><h1 style="margin-top:22px;font-size:72px">3 achados DROPS <span>comuns no topside.</span></h1></div>
<div style="position:absolute;left:84px;right:84px;top:400px">{rows}</div>
<p style="position:absolute;left:84px;bottom:130px;font-size:28px;font-weight:600">Achado registrado é achado que pode ser fechado.</p>
{foot('EDUCAÇÃO TÉCNICA')}""", 'areia')
for k, v in P.items():
    open(os.path.join(OUT, f'sem_{k}.html'), 'w').write(v)
