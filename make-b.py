# Regenerates b/index.html (layout B) from index.html. Run after editing index.html:  python3 make-b.py
import os
d=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(d,'index.html'),encoding='utf-8').read()
assert s.count('<head>')==1
s=s.replace('<head>','<head><script>window.LAYOUT="B"</script>',1)
os.makedirs(os.path.join(d,'b'),exist_ok=True)
open(os.path.join(d,'b','index.html'),'w',encoding='utf-8').write(s)
print('b/index.html updated')
