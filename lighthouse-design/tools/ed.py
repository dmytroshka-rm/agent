import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys; sys.path.insert(0,ROOT+'/gen')
import lib
P=ROOT+'/project/'
class Ed:
    def __init__(s,f): s.f=P+f; s.s=open(s.f).read()
    def r(s,a,b,n=1):
        assert s.s.count(a)==n,(s.f[-30:],a[:80],s.s.count(a)); s.s=s.s.replace(a,b); return s
    def logic(s,path,start='  constructor('):
        i=s.s.index(start, s.s.index('class Component')); j=s.s.index('</script>',i)
        s.s=s.s[:i]+open(path).read()+s.s[j:]; return s
    def save(s,inj=True):
        if inj: s.s=lib.inject(s.s)
        open(s.f,'w').write(s.s)
def addret(e, code):
    i=e.s.index('  renderVals() {'); j=e.s.index('return {', i)
    e.s=e.s[:j]+'return { '+code+', '+e.s[j+len('return {'):]
    return e
