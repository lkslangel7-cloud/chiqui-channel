import json,re,sys,html
import os; repo=os.path.dirname(os.path.abspath(__file__))+'/../../'
old={}
for f in ['episodes/songs_ep21_25/songs.json','episodes/songs_ep26_30/songs.json']:
  for s in json.load(open(repo+f))['songs']: old[s['id']]=s
new=json.load(open(sys.argv[1]))
EXTRA=", every verse uses exactly the same short melody, the chorus is one line sung three times then a tag line, call and response with kids choir"
def lines(t): return [l.strip() for l in t.split('\n') if l.strip() and not l.startswith('[')]
def main(l): return re.sub(r'\s*\(.*?\)','',l).strip()
def stats(t):
  L=[main(l) for l in lines(t)]
  from collections import Counter
  c=Counter(L); rep=sum(v for v in c.values() if v>1)
  top=c.most_common(1)[0]
  return dict(n=len(L),uniq=len(c),rep=round(100*rep/len(L)),top=top)
def lyr(t,hl):
  out=[]
  for l in t.split('\n'):
    if l.startswith('['):
      if l!='[End]': out.append(f'<div class=tag>{html.escape(l[1:-1])}</div>')
    elif l.strip():
      m=main(l); cls=' class=hit' if hl.get(m,0)>1 else ''
      out.append(f'<div{cls}>{html.escape(l)}</div>')
  return ''.join(out)
cards=[];tot=[]
for k,v in new.items():
  o=old[k]; so,sn=stats(o['lyrics']),stats(v['lyrics'])
  from collections import Counter
  co=Counter(main(l) for l in lines(o['lyrics'])); cn=Counter(main(l) for l in lines(v['lyrics']))
  style=re.sub(r'\d+ bpm',f"{v['bpm']} bpm",o['style'])+EXTRA
  tot.append((o['where'],o['title'],so['top'][1],sn['top'][1]))
  cards.append(f'''<section class=song id={k}>
<h2>{html.escape(o['where'])} · {html.escape(o['title'])}</h2>
<p class=note>{html.escape(v['note'])}</p>
<div class=bars>
<div class=bar><span>지금</span><i style="width:{so['rep']}%"></i><b>{so['rep']}%</b></div>
<div class=bar new><span>새 가사</span><i style="width:{sn['rep']}%"></i><b>{sn['rep']}%</b></div>
<small>반복되는 줄의 비율 · 제일 많이 부르는 줄: 지금 「{html.escape(so['top'][0])}」 {so['top'][1]}번 → 새 가사 「{html.escape(sn['top'][0])}」 {sn['top'][1]}번 · 빠르기 {v['bpm_old']}→{v['bpm']}bpm</small>
</div>
<div class=cols><div class=col><h3>지금 가사</h3>{lyr(o['lyrics'],co)}</div>
<div class="col n"><h3>새 가사</h3>{lyr(v['lyrics'],cn)}</div></div>
<details><summary>Suno에 넣을 글 (복사)</summary>
<p class=lab>Style</p><pre id=s_{k}>{html.escape(style)}</pre><button data-t=s_{k}>Style 복사</button>
<p class=lab>Lyrics</p><pre id=l_{k}>{html.escape(v['lyrics'])}</pre><button data-t=l_{k}>Lyrics 복사</button>
</details></section>''')
avg_o=round(sum(t[2] for t in tot)/len(tot),1); avg_n=round(sum(t[3] for t in tot)/len(tot),1)
nav=''.join(f'<a href="#{k}">{html.escape(old[k]["where"].split(" ")[0])}</a>' for k in new)
page=open(sys.argv[2]).read().replace('%NAV%',nav).replace('%CARDS%',''.join(cards)).replace('%AO%',str(avg_o)).replace('%AN%',str(avg_n))
open(sys.argv[3],'w').write(page)
print(avg_o,avg_n,[t for t in tot])
