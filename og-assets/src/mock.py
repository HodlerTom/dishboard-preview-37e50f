import base64
WA=open('wa-path.txt').read().strip()[3:-1]
def img(k): return 'data:image/png;base64,'+base64.b64encode(open(f'../{k}.png','rb').read()).decode()
CSS="""*{box-sizing:border-box;margin:0;padding:0}body{font-family:'Inter','Geist',system-ui,sans-serif;-webkit-font-smoothing:antialiased}"""
def wa_big(k,title,desc,url,time,text=''):
    return f'''<div class="msg"><div class="bub">
<div class="pv"><img src="{img(k)}"><div class="pt"><b>{title}</b><p>{desc}</p><span>mydishboard.com</span></div></div>
<div class="tx">{text}<a>{url}</a><i>{time} <svg width="17" height="11" viewBox="0 0 17 11"><path d="M11.07.66 5.4 7.6 3.3 5.5l-.9.9 3.06 3.06 6.5-7.9zM15.6.66 9.9 7.6l-.6-.6-.9.9 1.56 1.56 6.5-7.9z" fill="#53bdeb"/></svg></i></div></div></div>'''
def wa_small(k,title,desc,url,time):
    return f'''<div class="msg"><div class="bub">
<div class="pv sm"><div class="sq" style="background-image:url({img(k)})"></div><div class="pt"><b>{title}</b><p>{desc}</p><span>mydishboard.com</span></div></div>
<div class="tx"><a>{url}</a><i>{time} <svg width="17" height="11" viewBox="0 0 17 11"><path d="M11.07.66 5.4 7.6 3.3 5.5l-.9.9 3.06 3.06 6.5-7.9zM15.6.66 9.9 7.6l-.6-.6-.9.9 1.56 1.56 6.5-7.9z" fill="#53bdeb"/></svg></i></div></div></div>'''
wa=f"""<!doctype html><html><head><meta charset=utf-8><style>{CSS}
body{{width:440px;background:#EFEAE2}}
.top{{height:64px;background:#F0F2F5;display:flex;align-items:center;gap:12px;padding:0 16px;border-bottom:1px solid #e3e3e3}}
.av{{width:40px;height:40px;border-radius:50%;background:#0F3D2E;color:#8EE0B2;display:flex;align-items:center;justify-content:center;font-weight:700}}
.top b{{font-size:16px;color:#111b21;font-weight:600}}.top span{{display:block;font-size:13px;color:#667781}}
.chat{{padding:16px 14px 22px;display:flex;flex-direction:column;gap:10px}}
.day{{align-self:center;background:#fff;border-radius:8px;padding:5px 12px;font-size:12.5px;color:#54656f;box-shadow:0 1px .5px rgba(11,20,26,.13)}}
.msg{{display:flex;justify-content:flex-end}}
.bub{{width:330px;background:#D9FDD3;border-radius:8px 0 8px 8px;padding:4px;box-shadow:0 1px .5px rgba(11,20,26,.13)}}
.pv{{background:#D1F4CC;border-radius:6px;overflow:hidden}}
.pv img{{display:block;width:100%;aspect-ratio:1200/630}}
.pt{{padding:8px 10px 9px}}.pt b{{display:block;font-size:14px;color:#111b21;font-weight:600;line-height:1.3}}
.pt p{{font-size:13px;color:#667781;line-height:1.3;margin-top:2px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}}
.pt span{{display:block;font-size:12px;color:#8696a0;margin-top:3px}}
.pv.sm{{display:flex}}.pv.sm .sq{{width:96px;height:96px;align-self:center;flex:none;background-size:auto 100%;background-position:center}}
.pv.sm .pt{{padding:8px 10px}}
.tx{{padding:6px 6px 2px;font-size:14.2px;color:#111b21;line-height:1.35}}.tx a{{color:#027eb5;word-break:break-all}}
.tx i{{float:right;font-style:normal;font-size:11px;color:#667781;margin:8px 0 0 10px;display:flex;align-items:center;gap:3px}}
</style></head><body>
<div class="top"><div class="av">M</div><div><b>Martín · La Parrilla del Puerto</b><span>en línea</span></div></div>
<div class="chat"><div class="day">HOY</div>
{wa_big('general','Dishboard · Tu Google Maps en piloto automático','Respondemos tus reseñas y cuidamos tu ficha. Te enterás de todo por WhatsApp.','https://www.mydishboard.com','12:14','Mirá, esto es lo que te comentaba ')}
{wa_big('datos-caba','CABA: 93% de las reseñas de Google sin responder','En 30 locales gastronómicos de CABA con Diagnóstico Maps, 93% de las reseñas de los últimos 90 días quedó sin respuesta.','https://www.mydishboard.com/datos/resenas-sin-responder-caba','12:15')}
{wa_small('qr-resenas','QR de reseñas para restaurantes · Dishboard','Un QR en cada mesa. El cliente escanea y deja su opinión en Google.','https://www.mydishboard.com/qr-resenas-google-restaurantes','12:16')}
</div></body></html>"""
def xpost(k,text,url_title,time):
    return f'''<div class="post"><div class="av"><svg viewBox="0 0 40 40" width="40" height="40"><circle cx="20" cy="20" r="20" fill="#F7F5F1"/><circle cx="20" cy="20" r="11" fill="#fff" stroke="#1F2422" stroke-width="2.4"/><path d="M20 20 L20 9 A11 11 0 1 1 10.5 25.5Z" fill="#76dfa0"/></svg></div>
<div class="bd"><div class="hd"><b>Dishboard</b><span>@mydishboard · {time}</span></div><div class="tt">{text}</div>
<div class="card"><img src="{img(k)}"><span class="lab">{url_title}</span></div><div class="from">De mydishboard.com</div>
</div></div>'''
x=f"""<!doctype html><html><head><meta charset=utf-8><style>{CSS}
body{{width:600px;background:#fff;color:#0f1419}}
.post{{display:flex;gap:12px;padding:14px 16px;border-bottom:1px solid #eff3f4}}
.av{{flex:none}}.bd{{flex:1;min-width:0}}
.hd{{font-size:15px}}.hd b{{font-weight:700}}.hd span{{color:#536471;margin-left:4px}}
.tt{{font-size:15px;line-height:1.35;margin:2px 0 12px}}
.card{{position:relative;border:1px solid #cfd9de;border-radius:16px;overflow:hidden}}
.card img{{display:block;width:100%;aspect-ratio:1200/630}}
.lab{{position:absolute;left:12px;bottom:12px;background:rgba(0,0,0,.77);color:#fff;font-size:13px;padding:2px 6px;border-radius:4px;max-width:80%;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.from{{font-size:13px;color:#536471;margin-top:4px}}
.act{{display:flex;justify-content:space-between;max-width:420px;color:#536471;font-size:13px;margin-top:12px}}
</style></head><body>
{xpost('guia-pedir-resenas','Pedir la reseña es la parte que más incomoda. Armamos guiones para el salón, la barra, el delivery y WhatsApp.','Cómo pedir reseñas en Google sin incomodar a tus clientes','2 h')}
{xpost('caso-mit-carilo','Una parrilla de Cariló, de 15 a 101 reseñas en Google Maps. El caso completo:','MIT Cariló pasó de 15 a 101 reseñas en Google Maps','5 h')}
</body></html>"""
open('html/mock-whatsapp.html','w').write(wa); open('html/mock-x.html','w').write(x)
