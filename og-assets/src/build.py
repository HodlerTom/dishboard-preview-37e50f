import json, re, html, os
D = os.path.dirname(os.path.abspath(__file__))
WA = open(f'{D}/wa-path.txt').read().strip()[3:-1]
LOGO = open(f'{D}/logoB-1F2422.svg').read()
LOGO_W = open(f'{D}/logoB-white.svg').read()

BASE_CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1200px;height:630px;overflow:hidden}
body{font-family:'Geist',system-ui,sans-serif;-webkit-font-smoothing:antialiased;color:#1F2422}
.card{position:relative;width:1200px;height:630px;overflow:hidden;display:flex;flex-direction:column;align-items:center}
.logo{height:34px;display:flex}
.logo svg{height:100%;width:auto}
.t{font-weight:600;letter-spacing:-0.045em;line-height:1.02;text-align:center;text-wrap:balance}
.eyebrow{display:flex;align-items:center;gap:10px;font-size:20px;font-weight:500;letter-spacing:0.01em}
.dot{width:8px;height:8px;border-radius:50%;background:#2FAF6E}
.foot{position:absolute;bottom:44px;left:0;right:0;display:flex;justify-content:center;font-size:19px;font-weight:500;color:#6E7471;letter-spacing:0.005em}
.hl{color:#2FAF6E}
"""

def page(body, css, bg):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{BASE_CSS}{css}</style></head>
<body><div class="card" style="background:{bg}">{body}</div></body></html>"""

def wa_icon(size=22, bg='#25D366'):
    return f'<span style="width:{size}px;height:{size}px;border-radius:50%;background:{bg};display:flex;align-items:center;justify-content:center;flex:none"><svg viewBox="0 0 24 24" width="{int(size*0.62)}" height="{int(size*0.62)}"><path fill="#fff" d="{WA}"/></svg></span>'

def pin(size=44, color='#0F3D2E', inner='#8EE0B2'):
    return f'<svg width="{size}" height="{int(size*1.3)}" viewBox="0 0 40 52"><path d="M20 0C9 0 0 8.8 0 19.7 0 34.4 20 52 20 52s20-17.6 20-32.3C40 8.8 31 0 20 0z" fill="{color}"/><circle cx="20" cy="19.5" r="7.5" fill="{inner}"/></svg>'

def streets(color, opacity, side_mask=True):
    # stylised street map only in the side bands (outside the square crop), faded toward the centre
    def band(x0):
        r = [f"M{x0-20} 110 L{x0+300} 70", f"M{x0-20} 330 L{x0+300} 300", f"M{x0-20} 520 L{x0+300} 545",
             f"M{x0+90} -20 L{x0+130} 660", f"M{x0+220} -20 L{x0+200} 660"]
        m = [f"M{x0-20} 220 L{x0+300} 190", f"M{x0-20} 430 L{x0+300} 420", f"M{x0+30} -20 L{x0+45} 660"]
        return r, m
    r1,m1 = band(-10); r2,m2 = band(900)
    p = ''.join(f'<path d="{d}" stroke="{color}" stroke-width="18" stroke-linecap="round" fill="none"/>' for d in r1+r2)
    p += ''.join(f'<path d="{d}" stroke="{color}" stroke-width="8" stroke-linecap="round" fill="none"/>' for d in m1+m2)
    mask = """<defs><linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#fff"/><stop offset=".12" stop-color="#fff"/><stop offset=".25" stop-color="#fff" stop-opacity="0"/><stop offset=".75" stop-color="#fff" stop-opacity="0"/><stop offset=".88" stop-color="#fff"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="m"><rect width="1200" height="630" fill="url(#fade)"/></mask></defs>"""
    return f'<svg style="position:absolute;inset:0" width="1200" height="630">{mask}<g mask="url(#m)" opacity="{opacity}">{p}</g></svg>'

def title_size(text, sizes):
    n = len(text)
    for lim, s in sizes:
        if n <= lim: return s
    return sizes[-1][1]

OUT = {}

# ---------- 1. GENERAL ----------
def notif(who, when, text, extra=''):
    return f'''<div class="nt" style="{extra}">{wa_icon(34)}<div class="nb"><div class="nh"><b>{who}</b><span>{when}</span></div><p>{text}</p></div></div>'''

general_css = """
.nt{position:absolute;width:238px;display:flex;gap:11px;padding:14px 16px;border-radius:18px;background:rgba(255,255,255,.96);box-shadow:0 24px 50px -24px rgba(0,0,0,.55);color:#1F2422}
.nb{display:flex;flex-direction:column;gap:3px;min-width:0}
.nh{display:flex;justify-content:space-between;font-size:14px}.nh b{font-weight:600}.nh span{color:#9A9F9C}
.nt p{font-size:14px;line-height:1.35;color:#3d4441}
.glow{position:absolute;width:900px;height:520px;left:150px;top:120px;border-radius:50%;background:radial-gradient(closest-side,rgba(142,224,178,.20),rgba(142,224,178,0));}
"""
general = f"""
{streets('#ffffff', .045)}
<div class="glow"></div>
{notif('Dishboard','lun 9:02','Tu semana en Google: 11 reseñas nuevas, todas respondidas.','left:20px;top:116px;transform:rotate(-3deg)')}
{notif('Dishboard','vie 18:40','Cargamos la carta nueva en tu ficha de Google.','left:40px;top:438px;transform:rotate(2deg)')}
{notif('Dishboard','ahora','Actualizamos el horario del feriado en tu ficha.','right:20px;top:262px;transform:rotate(3deg)')}
<div class="logo" style="margin-top:58px;height:36px">{LOGO_W}</div>
<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:56px">
<div class="t" id="gt" style="font-size:68px;line-height:1.06;color:#fff;width:700px">Tu Google Maps<br><span style="color:#8EE0B2">en piloto automático.</span></div>
<div style="margin-top:32px;display:flex;align-items:center;gap:12px;font-size:24px;font-weight:500;color:rgba(255,255,255,.88);letter-spacing:-0.01em">{wa_icon(30)}Lo hacemos nosotros. Te avisamos por WhatsApp.</div>
</div>
"""
OUT['general'] = page(general, general_css, 'radial-gradient(120% 140% at 50% 0%,#14513C 0%,#0F3D2E 45%,#0B2E23 100%)')

# ---------- 2. GUIDE TEMPLATE ----------
guide_css = """
.chip{display:flex;align-items:center;gap:9px;padding:9px 16px 9px 14px;border-radius:999px;background:#E6F8EE;color:#0E5236;font-size:18px;font-weight:600;letter-spacing:.01em}
.rule{width:56px;height:5px;border-radius:3px;background:#2FAF6E}
"""
def guide(title, category):
    size = title_size(title, [(34,80),(48,72),(62,64),(999,56)])
    body = f"""
{streets('#E9E4DA', 1)}
<div style="position:absolute;left:150px;top:300px">{pin(40,'#2FAF6E','#E6F8EE')}</div>
<div style="position:absolute;right:170px;top:150px">{pin(34,'#0F3D2E','#8EE0B2')}</div>
<div class="logo" style="margin-top:58px">{LOGO}</div>
<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:30px;padding-bottom:40px">
  <div class="chip"><span class="dot"></span>Guía · {html.escape(category)}</div>
  <div class="t" style="font-size:{size}px;width:640px">{html.escape(title)}</div>
</div>
<div class="foot" style="bottom:42px">mydishboard.com/guias</div>
"""
    return page(body, guide_css, '#F7F5F1')

GUIDES = [
 ('guia-pedir-resenas', 'Cómo pedir reseñas en Google sin incomodar a tus clientes', 'Reseñas'),
 ('guia-posicionar-maps', 'Cómo posicionar tu restaurante en Google Maps', 'Google Maps'),
 ('guia-ia-google', 'Cuántas reseñas necesita tu restaurante para que la IA de Google lo recomiende', 'Google e IA'),
]
for k,t,c in GUIDES: OUT[k] = guide(t,c)

# ---------- 3a. DATA VARIANT ----------
data_css = """
.big{font-weight:600;letter-spacing:-0.06em;line-height:.86;color:#8EE0B2;font-feature-settings:'tnum'}
.lab{font-size:34px;font-weight:500;letter-spacing:-0.025em;line-height:1.18;color:#fff;text-align:center;text-wrap:balance}
.src{font-size:18px;color:rgba(255,255,255,.6);font-weight:500}
.bars{position:absolute;bottom:0;display:flex;align-items:flex-end;gap:10px;opacity:.09}
.bars i{display:block;width:26px;border-radius:6px 6px 0 0;background:#8EE0B2}
"""
def bars(heights, side):
    pos = 'left:60px' if side=='l' else 'right:60px'
    return f'<div class="bars" style="{pos}">' + ''.join(f'<i style="height:{h}px"></i>' for h in heights) + '</div>'
def data(eyebrow, big, label, src, hl=None):
    body = f"""
{bars([60,90,70,120,150,110,190,230],'l')}{bars([210,170,240,130,100,150,80,50],'r')}
<div class="logo" style="margin-top:58px;height:32px">{LOGO_W}</div>
<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:36px">
  <div class="eyebrow" style="color:#8EE0B2;font-size:19px"><span class="dot" style="background:#8EE0B2"></span>{eyebrow}</div>
  <div class="big" style="font-size:210px;margin-top:22px">{big}</div>
  <div class="lab" style="margin-top:26px;width:640px">{label}</div>
</div>
<div class="foot src" style="bottom:42px;color:rgba(255,255,255,.55)">{src}</div>
"""
    return page(body, data_css, 'radial-gradient(110% 130% at 50% 10%,#14513C 0%,#0F3D2E 50%,#0B2E23 100%)')
OUT['datos-caba'] = data('Datos · CABA', '93%', 'de las reseñas de Google quedó sin respuesta del dueño',
                         '1.057 de 1.134 reseñas · 30 locales · 90 días')
OUT['datos-costa'] = data('Datos · Costa Atlántica', '66%', 'de las reseñas del año llegó entre diciembre y febrero',
                          '769 de 1.166 reseñas · 45 locales')

# ---------- 3b. CITY VARIANT ----------
city_css = """
.city{font-weight:600;letter-spacing:-0.05em;line-height:.98;text-align:center;text-wrap:balance}
.sub{font-size:28px;font-weight:500;color:#6E7471;letter-spacing:-0.015em;text-align:center}
.sea{position:absolute;left:0;right:0;bottom:0;height:150px}
"""
def coast():
    return """<svg class="sea" viewBox="0 0 1200 150" preserveAspectRatio="none" width="1200" height="150">
<path d="M0 70 C150 40 260 95 420 72 C580 50 680 100 840 78 C980 58 1080 92 1200 70 L1200 150 L0 150Z" fill="#E6F8EE"/>
<path d="M0 100 C170 76 280 120 440 102 C600 84 720 126 880 106 C1010 90 1100 118 1200 100 L1200 150 L0 150Z" fill="#CDEFDC"/>
</svg>"""
def city(name, sub):
    size = title_size(re.sub('<[^>]+>','',name), [(14,100),(20,96),(999,82)])
    body = f"""
{streets('#E9E4DA', 1)}
{coast()}
<div class="logo" style="margin-top:58px">{LOGO}</div>
<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:96px">
  <div style="margin-bottom:20px">{pin(46,'#0F3D2E','#8EE0B2')}</div>
  <div class="city" style="font-size:{size}px;width:620px">{name}</div>
  <div class="sub" style="margin-top:22px">{sub}</div>
</div>
"""
    return page(body, city_css, '#F7F5F1')
OUT['ciudad-pinamar-carilo'] = city('Pinamar<br>y Cariló', 'Marketing gastronómico para la temporada')
OUT['ciudad-mar-del-plata'] = city('Mar del Plata', 'Marketing gastronómico, los doce meses')

# ---------- 4a. GESTION ----------
ges_css = """
.rv{position:absolute;width:250px;padding:16px 18px;border-radius:18px;background:#fff;border:1px solid #E6E1D8;box-shadow:0 18px 40px -22px rgba(31,36,34,.28);display:flex;flex-direction:column;gap:10px}
.rv .h{display:flex;align-items:center;gap:10px;font-size:15px;font-weight:600}
.av{width:30px;height:30px;border-radius:50%;display:flex;align-items:center;justify-content:center;color:#fff;font-size:13px;font-weight:600}
.st{color:#F2B33D;font-size:15px;letter-spacing:1px}
.rv p{font-size:13.5px;line-height:1.4;color:#6E7471}
.ok{align-self:flex-start;display:flex;align-items:center;gap:6px;font-size:13px;font-weight:600;color:#0E5236;background:#E6F8EE;padding:5px 10px;border-radius:999px}
"""
def review(name, init, color, stars, text, pos):
    s = '★'*stars + '<span style="color:#E6E1D8">' + '★'*(5-stars) + '</span>'
    return f'''<div class="rv" style="{pos}"><div class="h"><span class="av" style="background:{color}">{init}</span>{name}<span class="st" style="margin-left:auto">{s}</span></div><p>{text}</p><span class="ok">✓ Respondida</span></div>'''
ges = f"""
{review('Lucía M.','L','#2FAF6E',5,'Las mollejas, un espectáculo. Volvemos seguro.','left:34px;top:120px;transform:rotate(-4deg)')}
{review('Martín R.','M','#2A3C3F',3,'Rico, pero tardaron bastante con los platos.','left:52px;top:372px;transform:rotate(3deg);opacity:.85')}
{review('Sofi G.','S','#0E5236',5,'Atención de diez y el flan casero buenísimo.','right:38px;top:236px;transform:rotate(4deg)')}
<div class="logo" style="margin-top:58px">{LOGO}</div>
<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:40px">
  <div class="t" style="font-size:96px;width:640px">Tus reseñas,<br><span style="color:#2FAF6E">respondidas.</span></div>
  <div style="margin-top:32px;display:flex;align-items:center;gap:12px;font-size:25px;font-weight:500;color:#6E7471">Las escribimos con tu estilo, una por una.</div>
</div>
"""
OUT['gestion-resenas'] = page(ges, ges_css, '#F7F5F1')

# ---------- 4b. QR ----------
import qrcode
q = qrcode.QRCode(border=0, error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data('https://www.mydishboard.com'); q.make()
M = q.get_matrix(); n=len(M)
cells = ''.join(f'<rect x="{x}" y="{y}" width="1.02" height="1.02"/>' for y,row in enumerate(M) for x,v in enumerate(row) if v)
QR = f'<svg viewBox="0 0 {n} {n}" width="100%" height="100%" shape-rendering="crispEdges"><g fill="#1F2422">{cells}</g></svg>'
qr_css = """
.stand{position:absolute;width:186px;padding:18px 18px 14px;border-radius:22px;background:#fff;border:1px solid #E6E1D8;box-shadow:0 30px 60px -30px rgba(31,36,34,.35);display:flex;flex-direction:column;align-items:center;gap:14px}
.stand .q{width:150px;height:150px}
.stand .cap{font-size:13px;font-weight:600;color:#1F2422;text-align:center;line-height:1.25}
.stand .g{display:flex;gap:2px;color:#F2B33D;font-size:16px}
"""
def stand(pos):
    return f'<div class="stand" style="{pos}"><div class="q">{QR}</div><div class="cap">Dejanos tu opinión en Google</div><div class="g">★★★★★</div></div>'
qr = f"""
{stand('left:58px;top:150px;transform:rotate(-5deg)')}
{stand('right:58px;top:205px;transform:rotate(5deg)')}
<div class="logo" style="margin-top:58px">{LOGO}</div>
<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:40px">
  <div class="t" style="font-size:96px;width:620px">Un QR en<br><span style="color:#2FAF6E">cada mesa.</span></div>
  <div style="margin-top:32px;font-size:25px;font-weight:500;color:#6E7471">El cliente escanea y deja su opinión en Google.</div>
</div>
"""
OUT['qr-resenas'] = page(qr, qr_css, '#F7F5F1')

# ---------- 4c. CASO MIT ----------
mit_css = """
.big{font-weight:600;letter-spacing:-0.055em;line-height:.9;color:#fff;display:flex;align-items:center;gap:26px}
.big .a{color:rgba(255,255,255,.42)}
.arrow{color:#8EE0B2;font-weight:400}
.lab{font-size:30px;font-weight:500;color:#fff;letter-spacing:-0.02em}
.res{display:flex;align-items:center;gap:12px;padding:12px 22px;border-radius:999px;background:rgba(142,224,178,.12);border:1px solid rgba(142,224,178,.28);font-size:21px;font-weight:500;color:#DDF5E7}
"""
mit = f"""
{bars([50,40,60,45,70,90,130,250],'l')}{bars([250,200,170,140,120,90,70,50],'r')}
<div class="logo" style="margin-top:58px;height:32px">{LOGO_W}</div>
<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:34px">
  <div class="eyebrow" style="color:#8EE0B2;font-size:19px"><span class="dot" style="background:#8EE0B2"></span>Caso real · MIT Cariló</div>
  <div class="big" style="font-size:170px;margin-top:24px"><span class="a">15</span><span class="arrow" style="font-size:120px">→</span><span>101</span></div>
  <div class="lab" style="margin-top:20px">reseñas en Google Maps</div>
  <div class="res" style="margin-top:32px;flex-direction:column;gap:4px;border-radius:22px;padding:14px 26px"><span>Febrero: el doble de cubiertos que el año anterior</span><span style="font-size:16px;color:rgba(221,245,231,.6)">según los números del local</span></div>
</div>
"""
OUT['caso-mit-carilo'] = page(mit, mit_css + data_css.replace('.big','.xbig'), 'radial-gradient(110% 130% at 50% 10%,#14513C 0%,#0F3D2E 50%,#0B2E23 100%)')

os.makedirs(f'{D}/html', exist_ok=True)
for k,v in OUT.items(): open(f'{D}/html/{k}.html','w').write(v)
json.dump(list(OUT), open(f'{D}/html/index.json','w'))
print(len(OUT),'cards')
