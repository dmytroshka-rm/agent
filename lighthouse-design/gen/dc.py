import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json
HEAD='''<!doctype html>
<html lang="uk">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Onest:wght@400;500;600;700&amp;family=Unbounded:wght@500;600;700&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="./theme.css">
<style>
{css}
</style>
</helmet>
{markup}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props}'>
{js}
</script>
</body>
</html>
'''
NOJS='class Component extends DCLogic {\n  renderVals() { return {}; }\n}'
def write(name,title,markup,js=NOJS,css='',props=None,w=390,h=844):
    p={"$preview":{"width":w,"height":h}}
    if props: p.update(props)
    open(ROOT+'/project/'+name,'w').write(HEAD.format(title=title,css=css.strip(),markup=markup.strip(),js=js.strip(),props=json.dumps(p,ensure_ascii=False)))
    print('wrote',name)
LH_CSS='''
.lh{position:relative;width:112px;height:178px;flex:none}
.lh .tower{position:absolute;left:30px;bottom:22px;width:52px;height:112px;background:#E4E9F2;clip-path:polygon(22% 0,78% 0,100% 100%,0 100%)}
.lh .band{position:absolute;left:0;right:0;height:10px;background:#3A5288}
.lh .gallery{position:absolute;left:30px;bottom:132px;width:52px;height:8px;border-radius:3px;background:#E4E9F2}
.lh .lantern{position:absolute;left:39px;bottom:140px;width:34px;height:24px;border-radius:6px 6px 2px 2px;background:#2E4372;border:3px solid #E4E9F2;display:flex;align-items:center;justify-content:center}
.lh .roof{position:absolute;left:36px;bottom:162px;width:40px;height:14px;background:#E4E9F2;clip-path:polygon(50% 0,100% 100%,0 100%)}
.lh .lamp{width:14px;height:14px;border-radius:7px;background:#4A5F8E}
.lh .lamp.on{background:var(--beam);box-shadow:0 0 12px 6px rgba(255,201,60,.6)}
.lh .win{position:absolute;left:50px;width:12px;height:16px;border-radius:6px 6px 2px 2px;background:#2E4372}
.lh .win.on{background:var(--beam);box-shadow:0 0 10px 3px rgba(255,201,60,.55)}
.lh .ray{position:absolute;bottom:136px;left:56px;width:260px;height:70px;background:linear-gradient(90deg,rgba(255,201,60,.6),rgba(255,201,60,0));clip-path:polygon(0 46%,100% 0,100% 100%,0 54%);transform-origin:0 50%}
.lh .ray.l{left:auto;right:56px;transform-origin:100% 50%;background:linear-gradient(270deg,rgba(255,201,60,.6),rgba(255,201,60,0));clip-path:polygon(100% 46%,0 0,0 100%,100% 54%)}
.lh .sea{position:absolute;left:-60px;right:-60px;bottom:0;height:30px;background:radial-gradient(28px 10px at 20px 4px,#2E4372 98%,transparent) 0 0/48px 12px repeat-x,#243760}
'''
def lighthouse(w1='on',w2='on',w3='on',lamp='on',rays=True,style=''):
    r='<span class="ray"></span><span class="ray l"></span>' if rays else ''
    return f'''<div class="lh" aria-hidden="true" style="{style}">{r}<span class="sea"></span><span class="tower"><span class="band" style="top: 24px"></span><span class="band" style="top: 64px"></span></span><span class="win {w3}" style="bottom: 112px"></span><span class="win {w2}" style="bottom: 76px"></span><span class="win {w1}" style="bottom: 38px"></span><span class="gallery"></span><span class="lantern"><span class="lamp {lamp}"></span></span><span class="roof"></span></div>'''
def steps(n,total=8):
    return '<div class="steps" aria-hidden="true">'+''.join(f'<span class="{"on" if i<n else ""}"></span>' for i in range(total))+'</div>'
def top_onb(n,back):
    return f'''<div class="row" style="gap: 8px; padding: 8px 20px 0 8px; min-height: 64px"><a href="{back}" class="icon-btn" aria-label="Назад"><span class="ic i-arrow-left"></span></a><div class="row grow" role="img" aria-label="Крок {n} з 8">{steps(n)}</div></div>'''
