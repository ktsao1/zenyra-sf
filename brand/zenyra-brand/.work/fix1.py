p="mk-refined.js";s=open(p).read()
a='''card:T(`url(kvC-dark.png) center/120%`,`<div style="position:relative;width:360px;height:227px;box-shadow:0 30px 60px -20px rgb(0 0 0/.55);border-radius:15px">${card(3,360)}</div>`),'''
assert a in s
s=s.replace(a,'''card:T("#d9c6a3",`<div style="position:relative;width:360px;height:227px">${card(3,360)}</div>`),''')
b='''family:T("#f6f4ee",`<div style="position:relative;width:480px;height:205px">${tiers.map((_,i)=>card(i,250,`left:${i*46}px;top:${i*9}px;filter:drop-shadow(0 6px 14px rgb(2 19 19/.18))`)).join("")}</div>`),'''
assert b in s
s=s.replace(b,'''family:T("#f6f4ee",`<div style="position:relative;width:492px;height:204px">${tiers.map((_,i)=>card(i,156,`left:${(i%3)*168}px;top:${Math.floor(i/3)*108}px`)).join("")}</div>`),''')
s=s.replace('tiles.post=T("#7fcecd"','tiles.post=T("#d9c6a3"')
s=s.replace('box-sizing:border-box;box-shadow:0 20px 40px -18px rgb(2 19 19/.4)"','box-sizing:border-box"')
open(p,"w").write(s)
