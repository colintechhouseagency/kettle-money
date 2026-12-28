#!/usr/bin/env python3
"""Run after build.py and before every push. Exits with an error if anything is wrong."""
import glob, json, os, re, subprocess, sys
C = json.load(open('site.json')); bad = []
pages = sorted(glob.glob('dist/*.html')); titles = {}; descs = {}
for f in pages:
    h = open(f, encoding='utf-8').read(); n = os.path.basename(f)[:-5]
    if '{{' in h: bad.append((n, 'unfilled {{value}}'))
    if h.count('<h1') != 1: bad.append((n, 'needs exactly one h1'))
    t = re.search(r'<title>(.*?)</title>', h).group(1); d = re.search(r'name="description" content="(.*?)"', h).group(1)
    for v, seen, what in ((t, titles, 'title'), (d, descs, 'description')):
        if v in seen: bad.append((n, f'duplicate {what} with {seen[v]}'))
        seen[v] = n
    if C['domain'] and 'noindex' in h: bad.append((n, 'noindex on a live page'))
    for l in re.findall(r'href="(/[^"#]*)', h):
        if l != '/' and not (os.path.exists('dist' + l + '.html') or os.path.exists('dist' + l)): bad.append((n, 'broken link ' + l))
    for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S): json.loads(j)
js = '''const K=require("./src/calc.js"),a=require("assert"),n=(x,y)=>a(Math.abs(x-y)<1,x+" vs "+y);
n(K.pmt(280000,3,300),1327.79);n(K.payoff(15000,22.36,500).interest,7174.07);n(K.loan(15000,11.9,3,5).cost,3852.58);
a(K.payoff(1000,36,20)===null);a(K.refi({balance:3e5,rate:8,yearsLeft:28,newRate:7.21,newTerm:30,costPct:3}).trueBE===47);n(K.heloc(30000,8.5,5,500,2).cost,8574.52);
const u=K.util([[2400,3000],[900,6000],[0,0]]);n(u.pct,36.67);a(u.to(30)===600&&u.to(10)===2400&&u.card===1);a(K.util([[5,0]])===null);
a(K.fund(9000,500,300,0).months===29);a(K.fund(9000,500,0,0)===null);a(K.life({income:60000,years:15,debts:220000,education:50000,final:15000,savings:40000,coverage:60000}).gap===1085000)'''
if subprocess.run(['node', '-e', js]).returncode: bad.append(('calc.js', 'math test failed'))
for b in bad: print('FAIL', *b)
print(len(pages), 'pages checked,', len(bad), 'problems'); sys.exit(bool(bad))
