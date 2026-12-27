def pmt(P,a,n):
    r=a/1200
    return P/n if r==0 else P*r/(1-(1+r)**-n)
def payoff(B,a,p):
    r=a/1200;m=0;i=0
    while B>.005:
        x=B*r;i+=x
        if p<=x: return None
        B=B+x-min(p,B+x);m+=1
    return m,i
def bal(P,a,n,k):
    r=a/1200;p=pmt(P,a,n)
    return P*(1+r)**k-p*((1+r)**k-1)/r
def order(debts,total,key):
    d=[dict(b=b,a=a,m=m,n=n) for n,b,a,m in debts];mo=0;it=0;log=[]
    while any(x['b']>.005 for x in d):
        mo+=1;left=total
        for x in d:
            if x['b']>.005: i=x['b']*x['a']/1200;x['b']+=i;it+=i
        for x in d:
            if x['b']>.005: q=min(x['m'],x['b']);x['b']-=q;left-=q
        for x in sorted([x for x in d if x['b']>.005],key=key):
            q=min(left,x['b']);x['b']-=q;left-=q
        for x in d:
            if x['b']<=.005 and x['n'] not in [l[0] for l in log]: log.append((x['n'],mo))
    return mo,it,log
