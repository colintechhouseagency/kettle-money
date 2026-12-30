#!/usr/bin/env python3
"""Builds the Kettle Money site into dist/. Run: python3 build.py
Set domain, contact_email and mailing_address in site.json before launch.
While domain is empty, every page carries noindex and no sitemap is written."""
import datetime, json, os, re, shutil, html
from nums import pmt, payoff, order
C=json.load(open('site.json')); OUT='dist'
LAUNCH='2026-12-27'
PUB=lambda P:P.get('published',LAUNCH)
UPD=lambda P:P.get('updated',PUB(P))
def nice(iso): d=datetime.date.fromisoformat(iso); return f'{d:%B} {d.day}, {d.year}'
DATES={}
usd=lambda n:('-' if n<0 else '')+'${:,.0f}'.format(abs(n))
LOGO='<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M8 13h16l2 13H6z" fill="currentColor"/><path d="M11 13c0-3 2-5 5-5s5 2 5 5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M24 17l5-3" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/><circle cx="16" cy="7" r="1.8" fill="#ffc533"/></svg>'
S={ # sources
'cons':('CFPB: What to know about consolidating credit card debt','https://www.consumerfinance.gov/ask-cfpb/what-do-i-need-to-know-if-im-thinking-about-consolidating-my-credit-card-debt-en-1861/'),
'g19':('Federal Reserve: Consumer Credit (G.19), released December 7, 2026','https://www.federalreserve.gov/releases/g19/current/'),
'ftche':('FTC: Home equity loans and home equity lines of credit','https://consumer.ftc.gov/articles/home-equity-loans-and-home-equity-lines-credit'),
'heloc':('CFPB: What is a home equity line of credit?','https://www.consumerfinance.gov/ask-cfpb/what-is-a-heloc-en-107/'),
'irs':('IRS: Publication 936, Home Mortgage Interest Deduction','https://www.irs.gov/publications/p936'),
'fedrefi':('Federal Reserve: A Consumer’s Guide to Mortgage Refinancings','https://www.federalreserve.gov/pubs/refinancings'),
'pmms':('Freddie Mac: Primary Mortgage Market Survey','https://www.freddiemac.com/pmms'),
'terms':('CFPB: Credit card key terms','https://www.consumerfinance.gov/consumer-tools/credit-cards/answers/key-terms/'),
'intro':('CFPB: How long can I keep a low introductory rate?','https://www.consumerfinance.gov/ask-cfpb/what-is-a-credit-card-en-15/'),
'ftcdebt':('FTC: How to get out of debt','https://consumer.ftc.gov/articles/how-get-out-debt'),
'cfpbdebt':('CFPB: How to reduce your debt','https://www.consumerfinance.gov/about-us/blog/how-reduce-your-debt'),
'couns':('CFPB: Credit counseling, debt settlement, consolidation and credit repair compared','https://www.consumerfinance.gov/ask-cfpb/what-is-debt-settlement-en-1449/'),
'preq':('Experian: Prequalified vs. preapproved','https://www.experian.com/blogs/ask-experian/pre-approved-vs-pre-qualified-whats-the-difference/'),
}
NAV=[('index.html#calculators','Calculators'),('index.html#guides','Guides'),('about.html','About'),('how-we-make-money.html','How we make money')]
mail=lambda:f'<a href="mailto:{C["contact_email"]}">{C["contact_email"]}</a>' if C['contact_email'] else ''
def shell(slug,title,desc,body,calc='',ld=None,search=''):
    d=C['domain'].rstrip('/')
    head=f'<link rel="canonical" href="{d}/{"" if slug=="index" else slug}">' if d else '<meta name="robots" content="noindex">'
    nav=''.join(f'<a href="{h}"{" aria-current=page" if h==slug+".html" else ""}>{t}</a>' for h,t in NAV)
    addr=' · '.join(x for x in (html.escape(C['mailing_address']),mail()) if x)
    lds=f'<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>' if ld else ''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
{f'<meta name="claude:search" content="{search}">' if search else ''}
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
{head}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css">
{lds}
</head>
<body{f' data-calc="{calc}"' if calc else ''}>
<a class="skip" href="#main">Skip to content</a>
<header class="wrap top"><a class="brand" href="index.html">{LOGO}Kettle Money</a><nav aria-label="Main">{nav}</nav></header>
<main id="main">{body}</main>
<footer><div class="wrap">
<nav aria-label="Footer"><a href="credit.html">Credit</a><a href="savings.html">Savings</a><a href="insurance.html">Insurance</a><a href="about.html">About</a><a href="how-we-make-money.html">How we make money</a><a href="privacy.html">Privacy</a></nav>
<p>Kettle Money is not a lender, broker, insurance agency or financial advisor. We don’t make loans, sell insurance, take applications or decide who gets approved. Everything here is general education, not advice about your situation.</p>
<p>Calculator results are estimates based on the numbers you enter. They are not loan offers.</p>
<p>© 2026 Kettle Money{' · '+addr if addr else ''}</p>
</div></footer>
{'<script src="calc.js"></script>' if calc else ''}
</body>
</html>'''
def field(i,label,mn,mx,st,v,pre='',suf='',note=''):
    return f'''<div class="f"><div class="t"><label for="{i}">{label}</label><div class="box">{f'<span>{pre}</span>' if pre else ''}<input id="{i}" type="number" inputmode="decimal" min="{mn}" max="{mx}" step="any" value="{v}">{f'<span>{suf}</span>' if suf else ''}</div></div><input type="range" min="{mn}" max="{mx}" step="{st}" value="{v}" aria-label="{label}, slider">{f'<small>{note}</small>' if note else ''}</div>'''
def bar(n,label,alt=''):
    return f'<div class="bar"><div class="t"><span id="l{n}">{label}</span><b id="i{n}">–</b></div><div class="track"><div class="fill{alt}" id="f{n}"></div></div></div>'
def tbl(head,rows):
    c=lambda t,x,i:f'<{t}{" class=n" if i else ""}>{x}</{t}>'
    return '<div class="scroll"><table><thead><tr>'+''.join(c('th',h,i) for i,h in enumerate(head))+'</tr></thead><tbody>'+''.join('<tr>'+''.join(c('td',x,i) for i,x in enumerate(r))+'</tr>' for r in rows)+'</tbody></table></div>'
def trycalc(text,href,label): return f'<div class="try"><p>{text}</p><a class="btn" href="{href}">{label}</a></div>'
def srcs(keys): return '<section class="src"><h2>Sources</h2><ul>'+''.join(f'<li><a href="{S[k][1]}">{S[k][0]}</a></li>' for k in keys)+'</ul></section>'

# ---------- worked examples ----------
N={}
m,i=payoff(15000,22.36,500); N.update(cm=m,ci=usd(i))
Lb=15000/.95
for n in (36,60):
    p=pmt(Lb,11.9,n); N[f'lp{n}']=usd(p); N[f'lc{n}']=usd(p*n-15000)
N.update(lb=usd(Lb),save36=usd(i-(pmt(Lb,11.9,36)*36-15000)))
o=pmt(280000,3,300); r=pmt(310000,7.21,360); h=pmt(30000,8.5,120); pl=pmt(30000,11.9,60)
N.update(oi=usd(o*300-280000),op=usd(o),rp=usd(r),ri=usd(r*360-310000),hp=usd(h),hi=usd(h*120-30000),ht=usd(o+h),hti=usd(o*300-280000+h*120-30000),plp=usd(pl),pli=usd(pl*60-30000),plt=usd(o+pl),plti=usd(o*300-280000+pl*60-30000),rdiff=usd(r*360-310000-(o*300-280000+h*120-30000)))
N.update(io8=usd(200),io10=usd(250),rp8=usd(pmt(30000,8,120)),rp10=usd(pmt(30000,10,120)))
a=pmt(300000,8,336);b=pmt(300000,7.21,360);c=pmt(300000,7.75,360)
N.update(ra=usd(a),rb=usd(b),rs=usd(a-b),rbe=-(-9000//(a-b)).__int__() if False else int(-(-9000//(a-b))),rc=usd(c),rcs=usd(a-c),rcbe=int(-(-9000//(a-c))),ria=usd(a*336-300000),rib=usd(b*360-300000),ric=usd(c*360-300000),rcx=usd(c*360-a*336))
q=pmt(8000/.95,11.9,24); left=8240-300*15; lm,li=payoff(left,22.36,300); km,ki=payoff(8000,22.36,300)
N.update(btq=usd(q),btc=usd(q*24-8000),btm=usd(8240/15),btl=usd(left),btx=usd(240+li),btxm=15+lm,ki=usd(ki),km=km)
D=[('Store card',1200,18,40),('Card B',4500,27,135),('Card C',7300,21,180)]
sm,si,sl=order(D,600,lambda x:x['b']); am,ai,al=order(D,600,lambda x:-x['a'])
sl=dict(sl);al=dict(al)
N.update(sm=sm,si=usd(si),am=am,ai=usd(ai),sd=usd(si-ai),s1=sl['Store card'],s2=sl['Card B'],a1=min(al.values()))

exec(open('src/content.py',encoding='utf-8').read())   # PAGES, home(), etc.
exec(open('src/pillars.py',encoding='utf-8').read())   # credit, savings, insurance

def fill(t):
    def f(m):
        return str(N[m.group(1)])
    return re.sub(r'\{\{(\w+)\}\}',f,t)
for P in ARTICLES+CALCS+PLAIN+HUBS: DATES[P['slug']]=UPD(P)
DATES['']=max(DATES.values())
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT)
def write(slug,s):
    s=fill(s)
    if C['domain']:  # Cloudflare Pages serves /page, not /page.html, so link straight to that
        s=re.sub(r'href="index\.html','href="/',s); s=re.sub(r'href="([\w-]+)\.html',r'href="/\1',s)
    open(f'{OUT}/{slug}.html','w',encoding='utf-8').write(s)
def crumb(P,anchor,label):
    h=next((h for h in HUBS if h['slug']==P.get('hub')),None)
    return f'<a href="{h["slug"]}.html">{h["name"]}</a>' if h else f'<a href="index.html#{anchor}">{label}</a>'
ORG={"@type":"Organization","name":"Kettle Money"}
for P in ARTICLES:
    body=f'''<article class="wrap"><div class="art"><p class="crumb"><a href="index.html">Home</a> / {crumb(P,'guides','Guides')}</p>
<h1>{P['h1']}</h1><p class="by">By the Kettle Money Editorial Team · Last updated {nice(UPD(P))}</p>
<div class="short"><h2>The short answer</h2><p>{P['short']}</p></div>{P['body']}{srcs(P['src'])}</div></article>'''
    write(P['slug'],shell(P['slug'],P['title'],P['desc'],body,ld={"@context":"https://schema.org","@type":"Article","headline":P['h1'],"description":P['desc'],"datePublished":PUB(P),"dateModified":UPD(P),"author":ORG,"publisher":ORG}))
for P in CALCS:
    body=f'''<div class="wrap calcpage"><p class="crumb"><a href="index.html">Home</a> / {crumb(P,'calculators','Calculators')}</p><h1>{P['h1']}</h1><p class="lead" style="margin-bottom:0">{P['lead']}</p>
<section class="calc" aria-label="{P['h1']}"><div>{P['fields']}</div><div aria-live="polite"><div class="big"><div>{P['k']}</div><div class="v" id="v">–</div><p id="p"></p></div>{P['bars']}<p class="say" id="say"></p>{P.get('extra','')}<p class="note">{P['note']}</p></div></section></div>
<article class="wrap"><div class="art">{P['body']}{srcs(P['src'])}</div></article>'''
    write(P['slug'],shell(P['slug'],P['title'],P['desc'],body,calc=P['calc'],ld={"@context":"https://schema.org","@type":"WebApplication","name":P['h1'],"applicationCategory":"FinanceApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"description":P['desc']}))
for P in HUBS:
    calcs=''.join(trycalc(c['desc'],c['slug']+'.html','Open the calculator') for c in CALCS if c.get('hub')==P['slug'])
    items=''.join(card(a['slug'],a['h1'],a['desc']) for a in ARTICLES if a.get('hub')==P['slug'])
    body=f'''<article class="wrap"><div class="art"><p class="crumb"><a href="index.html">Home</a> / {P['name']}</p><h1>{P['h1']}</h1><p class="by">By the Kettle Money Editorial Team · Last updated {nice(UPD(P))}</p><p>{P['lead']}</p>{calcs}<h2>Guides</h2>{items}{P['body']}{srcs(P['src'])}</div></article>'''
    write(P['slug'],shell(P['slug'],P['title'],P['desc'],body,ld={"@context":"https://schema.org","@type":"CollectionPage","name":P['h1'],"description":P['desc'],"dateModified":UPD(P),"publisher":ORG}))
for P in PLAIN:
    write(P['slug'],shell(P['slug'],P['title'],P['desc'],f'<article class="wrap"><div class="art"><h1>{P["h1"]}</h1><p class="by">Last updated {nice(UPD(P))}</p>{P["body"]}</div></article>'))
write('index',shell('index','Kettle Money: clear answers on paying off debt','Free calculators and plain-English guides on personal loans, HELOCs and refinancing, so you can pick the cheapest safe way to pay off debt.',home(),calc='home',ld={"@context":"https://schema.org","@type":"WebSite","name":"Kettle Money"},search='A personal finance website about paying off debt, credit, savings and insurance, with six working calculators and plain-English guides. The home page shows a teal enamel kettle that fills with interest as you move sliders. Also described as a debt payoff calculator or NerdWallet-style money guide site.'))
for f in ('style.css','calc.js','favicon.svg'): shutil.copy(f'src/{f}',OUT)
if C['domain']:
    d=C['domain'].rstrip('/')
    slugs=['']+sorted(f[:-5] for f in os.listdir(OUT) if f.endswith('.html') and f!='index.html')
    open(f'{OUT}/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{d}/{s}</loc><lastmod>{DATES.get(s,LAUNCH)}</lastmod></url>' for s in slugs)+'</urlset>')
    open(f'{OUT}/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {d}/sitemap.xml\n')
for k in ('domain','contact_email','mailing_address'):
    if not C[k]: print('Before launch, fill in site.json:',k)
print(len([f for f in os.listdir(OUT) if f.endswith('.html')]),'pages built')
