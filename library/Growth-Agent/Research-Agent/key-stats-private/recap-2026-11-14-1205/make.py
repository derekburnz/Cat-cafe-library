import json,sys,html
UP='<b class=up>&#9650;</b>'; DN='<b class=dn>&#9660;</b>'; EQ='<b class=eq>&#9679;</b>'
CSS='''body{margin:0;background:#fbf4ea;font-family:"Fredoka","Nunito",Arial,sans-serif;color:#3b2a20;width:1080px}
.w{padding:36px 40px}h1{font-size:44px;margin:0 0 4px}.sub{font-size:20px;color:#7a6455;margin-bottom:22px}
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-bottom:22px}
.t{background:#fff;border-radius:18px;padding:16px 18px;box-shadow:0 2px 0 #e7d6c3}
.t .l{font-size:17px;color:#7a6455}.t .v{font-size:38px;font-weight:700;margin:2px 0}.t .c{font-size:17px}
h2{font-size:28px;margin:22px 0 10px}ul{margin:0;padding:0;list-style:none}
li{font-size:21px;line-height:1.35;background:#fff;border-radius:14px;padding:10px 16px;margin:0 0 8px;box-shadow:0 2px 0 #e7d6c3}
b.up{color:#2f9e44}b.dn{color:#d6453d}b.eq{color:#b08a2e}.up2{color:#2f9e44;font-weight:700}.dn2{color:#d6453d;font-weight:700}
table{width:100%;border-collapse:separate;border-spacing:0 6px;font-size:19px}td,th{padding:7px 10px;text-align:right;background:#fff}th{background:none;color:#7a6455;font-weight:600}
td:first-child,th:first-child{text-align:left;border-radius:10px 0 0 10px}td:last-child{border-radius:0 10px 10px 0}
.bar{display:inline-block;height:14px;background:#f2a65a;border-radius:7px;vertical-align:middle}
.foot{font-size:16px;color:#8d7868;margin-top:18px}'''
def tile(l,v,c): return f'<div class=t><div class=l>{l}</div><div class=v>{v}</div><div class=c>{c}</div></div>'
def page(title,sub,tiles,sections,foot):
    s=f'<html><head><meta charset=utf-8><style>{CSS}</style></head><body><div class=w><h1>{title}</h1><div class=sub>{sub}</div>'
    if tiles: s+='<div class=tiles>'+''.join(tile(*t) for t in tiles)+'</div>'
    for h,body in sections:
        s+=f'<h2>{h}</h2>'
        s+=body if isinstance(body,str) else '<ul>'+''.join(f'<li>{x}</li>' for x in body)+'</ul>'
    return s+f'<div class=foot>{foot}</div></div></body></html>'
