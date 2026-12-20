# SPDX-License-Identifier: GPL-3.0-or-later
"""Recompute published measurements from the selected observations. No character mesh."""
import json
from pathlib import Path
d=json.loads(Path(__file__).with_name('readings.json').read_text(encoding='utf-8'))
def check(label,value,expected):
    if abs(value-expected)>.00501:raise ValueError((label,value,expected))
    print(label,round(value,3))
for name,want in [('本轮',403.08),('旧图三',400)]:
    p={k:y for image,k,y,error in d['marks'] if image==name}
    check(name,100*(p['下垂手指尖']-p['发顶'])/(p['颏底']-p['发顶']),want)
l=d['leg']
if len(l)!=23 or any(x[2]<=y[2] for x,y in zip(l,l[1:])):raise ValueError('leg order')
check('knee width',l[9][3],101.184)
check('calf width',max(row[3] for row in l[10:]),106.111)
old,w,_,rise,new,_,now,_,fixed,_,gap=d['neck']
check('rise mm',new-old,rise)
check('fixed height change mm',fixed-w,89.95)
check('tracked height change mm',now-w,.18)
check('design layer distance mm',(349-323)*232.26922/100,60.39)
print('OK')