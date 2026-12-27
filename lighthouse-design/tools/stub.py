import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import glob,re,json,subprocess,os,html
P=ROOT+'/project'
CTXS=[{}, {'task':'eat','from':'now','ep':'1','editor':'new','acct':'welcome'}, {'task':'shower','from':'task','ep':'final','editor':'edit','acct':'profile','counted':{'eat':'13:41','water':'13:41','air':'13:41'}}, {'task':'bogus','ep':'9'}, {'first':True,'chosen':['socks','eat'],'notif':'later','serialReset':True}, {'yday':'patching','day':'легкий день','sub':'expired','notif':False,'pauseNext':True,'pauseEnd':'29 грудня','archived':{'dishes':True},'added':{'c1':{'title':'Полити квіти','low':'полити квіти','mins':2,'days':[1,0,1,0,1,0,0],'mo':'any','icon':'i-drop','steps':[]}}}, {'yday':'missed','day':'пауза','plan':'month','acct':'out','world':'space','companion':1,'sub':'trial','trialPlan':'month'}]
out=[]
for f in sorted(glob.glob(P+'/*.dc.html')):
    s=open(f).read()
    m=re.search(r"<script type=\"text/x-dc\" data-dc-script data-props='(.*?)'>(.*?)</script>",s,re.S)
    if not m: continue
    props=json.loads(html.unescape(m.group(1))); code=m.group(2)
    tpl=s[s.index('<x-dc>'):s.index('</x-dc>')]
    loopvars=set(re.findall(r'as="(\w+)"',tpl))
    holes=sorted({h.split('.')[0] for h in re.findall(r'\{\{\s*([\w.]+)\s*\}\}',tpl)}-loopvars-{'true','false'})
    combos=[{}]
    for k,v in props.items():
        if k!='$preview' and isinstance(v,dict) and v.get('options'):
            combos+= [{k:o} for o in v['options']]
    imp=re.findall(r'<dc-import name="(\w+)"((?:\s+[\w-]+="[^"]*")*)',tpl)
    for _,attrs in imp:
        combos.append({a:b for a,b in re.findall(r'([\w-]+)="([^"]*)"',attrs) if not a.startswith('hint')})
    js='''
const store={}; global.sessionStorage={getItem:k=>k in store?store[k]:null,setItem:(k,v)=>{store[k]=String(v)}}; global.localStorage=global.sessionStorage;
global.navigator={vibrate:()=>{}}; global.setTimeout=()=>0; global.clearTimeout=()=>{}; global.setInterval=()=>0; global.clearInterval=()=>{};
global.document={activeElement:null,querySelector:()=>null,getElementById:()=>null};
class DCLogic{constructor(p){this.props=p||{};this.state={}} setState(o){this.state=Object.assign({},this.state,typeof o==='function'?o(this.state):o)}}
'''+code+'''
const HOLES=%s, COMBOS=%s, CTXS=%s; const errs=[];
for (const ctx of CTXS) for (const pr of COMBOS) {
  store['lh.ctx']=JSON.stringify(ctx);
  try { const c=new Component(pr); if(c.componentDidMount) c.componentDidMount();
    for (let round=0; round<3; round++) {
      const v=c.renderVals();
      for (const h of HOLES) if(!(h in v)) errs.push('missing '+h+' '+JSON.stringify(pr)+JSON.stringify(ctx));
      const fns=[]; const walk=(o,d)=>{ if(d>3||!o) return; for(const k in o){ const x=o[k]; if(typeof x==='function') fns.push([k,x]); else if(Array.isArray(x)) x.forEach(y=>walk(y,d+1)); else if(typeof x==='object') walk(x,d+1);} };
      walk(v,0);
      for (const [k,fn] of fns) { try { fn({detail:0,preventDefault(){},stopPropagation(){},target:{value:'x'},currentTarget:{}}); } catch(e){ errs.push('fn '+k+': '+e.message); } }
      for (const h of HOLES) { const x=v[h]; if (x===undefined) continue; if (typeof x==='string' && /undefined|NaN/.test(x)) errs.push('bad '+h+'='+x+' '+JSON.stringify(ctx)); }
    }
  } catch(e) { errs.push('crash '+e.message+' '+JSON.stringify(pr)+JSON.stringify(ctx)); }
}
console.log(JSON.stringify([...new Set(errs)].slice(0,8)));
'''%(json.dumps(holes),json.dumps(combos),json.dumps(CTXS))
    open(ROOT+'/tools/run.js','w').write(js)
    r=subprocess.run(['bash','-c','cd / && HOME=/ NODE_OPTIONS= NODE_PATH= NODE_COMPILE_CACHE= NODE_DISABLE_COMPILE_CACHE=1 /opt/node22/bin/node ' + ROOT + '/tools/run.js'],capture_output=True,text=True)
    res=r.stdout.strip() or r.stderr.strip()[:300]
    if res!='[]': print(os.path.basename(f),res)
print('checked')
