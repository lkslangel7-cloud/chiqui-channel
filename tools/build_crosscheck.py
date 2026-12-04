"""한국어-스페인어 대조표 docs/spanish_crosscheck.xlsx (사용자 교차 확인용). prompts/spanish.json을 고치면 다시 돌린다."""
import json, openpyxl
from openpyxl.styles import Font, Alignment, PatternFill
sp=json.load(open('prompts/spanish.json',encoding='utf-8'))
WHO={'chiqui':'치키','roro':'로로','torong':'토롱','pio':'피오','bau':'바우 할아버지','narr':'내레이션','all':'모두'}
def sec(t):
    out=[];cur=''
    for l in t.splitlines():
        l=l.strip()
        if not l: continue
        if l.startswith('['): cur=l.strip('[]'); continue
        out.append((cur,l))
    return out
wb=openpyxl.Workbook(); ws=wb.active; ws.title='한국어-스페인어'
ws.append(['화','구분','파트/역할','영상 시각','한국어','스페인어 (Español)','확인 메모'])
ko1=open('episodes/ep01/lyrics_ko.md',encoding='utf-8').read().split('```')
for name,ko,es in [('오프닝',ko1[1],sp['songs']['opening']),('엔딩',ko1[5],sp['songs']['ending'])]:
    for (pk,k),(pe,e) in zip(sec(ko),sec(es)): ws.append(['공통',f'노래 · {name}',pk,'',k,e,''])
for n in list(range(1,20))+[25]:
    ep=f'ep{n:02d}'; d=f'episodes/{ep}'
    ko=open(f'{d}/lyrics_ko.md',encoding='utf-8').read().split('```'); kob=ko[3] if n==1 else ko[1]
    o=json.load(open(f"{d}/{'edit_order_sting.json' if n>=11 else 'edit_order.json'}",encoding='utf-8')); no=20 if n==25 else n
    lo=20 if n<=10 else 3
    caps=[c for c in o['captions'] if lo<=c['at']<o['length']-25]
    ks,es=sec(kob),sec(sp['songs'][ep]); assert len(ks)==len(es)==20==len(caps),(ep,len(caps))
    rows=[(caps[i]['at'],[f'{no}화',f'노래 · {sp["titles"][ep]}',pk,f"{int(caps[i]['at']//60)}:{caps[i]['at']%60:04.1f}",k,e,'']) for i,((pk,k),(pe,e)) in enumerate(zip(ks,es))]
    for l in o['lines']:
        key=l['audio'].split('/')[-1][:-4]; t=l['at']
        rows.append((t,[f'{no}화','대사',WHO.get(key.split('_')[1],key),f'{int(t//60)}:{t%60:04.1f}',l['text'],sp['lines'][ep][key],'']))
    for _,r in sorted(rows,key=lambda x:x[0]): ws.append(r)
for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='E8772E')
for col,w in zip('ABCDEFG',[6,24,14,9,38,44,24]): ws.column_dimensions[col].width=w
for row in ws.iter_rows(min_row=2):
    for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
    if row[1].value.startswith('대사'):
        for c in row: c.fill=PatternFill('solid',fgColor='FFF4E8')
ws.freeze_panes='A2'; ws.auto_filter.ref=ws.dimensions
g=wb.create_sheet('표기 규칙')
for r in [['한국어','스페인어','비고'],['치키 / 로로 / 토롱 / 피오','Chiqui / Roro / Torong / Pío','피오는 두 음절로 읽히게 Pío'],['바우 할아버지','Abuelo Bau',''],['쿵쿵 쾅!','¡Pum, pum, pam!','시리즈 후렴 첫 줄'],['치키치키 출발!','¡Chiqui Chiqui, vamos!','시리즈 끝 줄'],['크앙! / 쭈욱~ / 슝~','¡Graaa! / ¡Estiiira! / ¡Fiuuu!','효과음'],['와아~','¡Oooh!','¡Guau!는 강아지 소리와 같아 안 씀'],['저기 있다','¡Ahí está!',''],['허허','Jo, jo','바우 웃음'],['안녕! (끝인사)','¡Adiós!',''],['사과·촛불 세기','Una, dos, tres…','여성형'],['말투','중남미 공통 스페인어, 2~6세','']]: g.append(r)
for col,w in zip('ABC',[26,34,30]): g.column_dimensions[col].width=w
for c in g[1]: c.font=Font(bold=True)
wb.save('docs/spanish_crosscheck.xlsx'); print(ws.max_row-1,'rows')
