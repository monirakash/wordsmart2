import json,re,glob
r=json.load(open('/home/claude/work/grouped.json'))
G={}
for x in r: G.setdefault(x['group'],[]).append(x['word'])
def stem(w):
    lw=w.lower()
    if ' ' in lw: return lw
    s=re.sub(r'(e|y)$','',lw)
    return s if len(s)>=3 else lw
stories={}
txt=''.join(open(f).read() for f in sorted(glob.glob('/home/claude/work/st*.txt')))
for blk in re.split(r'^### ',txt,flags=re.M)[1:]:
    head,body=blk.split('\n',1)
    g,title=[s.strip() for s in head.split('|',1)]
    body=body.strip(); m=re.search(r'^Moral:\s*(.+)$',body,flags=re.M)
    moral=m.group(1).strip(); story=body[:m.start()].strip()
    stories[int(g)]={'title':title,'story':story,'moral':moral}
for g,s in sorted(stories.items()):
    marks=[m.lower() for m in re.findall(r'\[\[(.+?)\]\]',s['story'])]
    missing=[w for w in G[g] if not any(m.startswith(stem(w)) or m==w.lower() for m in marks)]
    extra=[m for m in marks if not any(m.startswith(stem(w)) for w in G[g])]
    wc=len(s['story'].split())
    if missing or extra: print(g,'MISSING',missing,'EXTRA',extra)
print('stories',len(stories),'checked')
json.dump(stories,open('/home/claude/work/stories.json','w'),ensure_ascii=False,indent=1)
