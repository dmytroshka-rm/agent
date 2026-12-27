import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import urllib.parse,os
base=ROOT+'/icons/package/assets/'
bold='check x plus minus caret-right caret-left caret-down arrow-left arrow-counter-clockwise dots-six-vertical magnifying-glass dots-three list squares-four arrow-right'.split()
fill='''file-zip folder eye-slash cloud-check camera clock timer sun sun-horizon fork-knife moon shower sock tooth t-shirt bowl-food washing-machine trash bed drop broom play pause lighthouse flame calendar-dots user house gear bell bell-slash lightning leaf coffee rocket tree sparkle lock shield-check download-simple phone chat-circle-text wind heart lifebuoy info star users plant envelope barbell sneaker-move image crown film-strip television moon-stars hourglass feather pause-circle wrench hand-tap cards check-circle cloud apple-logo google-logo eye globe archive briefcase music-note speaker-high vibrate list-checks sneaker
bathtub cooking-pot bowl-steam seal-check camera-slash pencil-simple calendar-x arrow-bend-up-right clock-counter-clockwise hand-heart wifi-slash person-simple-walk book-open-text question smiley user-circle-plus share-network bandaids first-aid door-open lightbulb mask-happy planet magic-wand cake thumbs-up arrows-clockwise calendar-check bed tote-simple'''.split()
out=[]
seen=set()
def add(name,style):
    if name in seen: return
    seen.add(name)
    s=open(f'{base}{style}/{name}-{style}.svg').read().replace('fill="currentColor"','fill="#000"')
    uri=("data:image/svg+xml,"+urllib.parse.quote(s,safe=' =:/"')).replace('"',"'")
    out.append(f'.i-{name}{{-webkit-mask-image:url("{uri}");mask-image:url("{uri}")}}')
for n in bold: add(n,'bold')
for n in fill: add(n,'fill')
css=open(ROOT+'/theme-base.css').read()+'\n'+'\n'.join(out)
open(ROOT+'/project/theme.css','w').write(css)
print(len(out),'icons',len(css),'bytes')
