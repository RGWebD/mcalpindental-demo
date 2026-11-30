import asyncio,sys,json,io,re
from collections import Counter
from playwright.async_api import async_playwright
import http.server,threading,functools,socketserver
from PIL import Image
import imagehash
BASEURL=sys.argv[1] if len(sys.argv)>1 else None
if not BASEURL:
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self,*a):pass
    socketserver.TCPServer.allow_reuse_address=True
    srv=socketserver.ThreadingTCPServer(('127.0.0.1',8962),functools.partial(Q,directory='/workspace/mcalpindental/site')); threading.Thread(target=srv.serve_forever,daemon=True).start()
    BASEURL='http://127.0.0.1:8962/'
LIVE=BASEURL.startswith('https')
PAGES=['index','services','dr-ryan-mcalpin','patients','reviews','contact']+(['404'] if LIVE else [])
fails=[]
def F(m): fails.append(m); print('FAIL',m)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,h in [(1440,900),(390,844)]:
            for rm in ['no-preference','reduce']:
                ctx=await b.new_context(viewport={'width':w,'height':h},reduced_motion=rm)
                await ctx.add_init_script("try{sessionStorage.setItem('mcintro','1')}catch(e){}")
                pg=await ctx.new_page(); errs=[]
                pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
                pg.on('pageerror',lambda e: errs.append(str(e)))
                for n in PAGES:
                    errs.clear()
                    url=BASEURL+(('' if n=='index' and LIVE else n+'.html') if n!='404' else 'no-such-page-xyz')
                    r=await pg.goto(url,wait_until='domcontentloaded' if n=='contact' else 'load',timeout=60000)
                    if n!='404' and r.status!=200: F(f'{n} status {r.status}')
                    H=await pg.evaluate('document.body.scrollHeight')
                    for y in range(0,H+900,450): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(50)
                    await pg.wait_for_timeout(2800)
                    res=await pg.evaluate('''()=>{
                      const W=document.documentElement.clientWidth,sw=document.documentElement.scrollWidth;
                      const broken=[...document.images].filter(i=>i.getAttribute('src')&&i.complete&&i.naturalWidth===0).map(i=>i.getAttribute('src'));
                      const hidden=[...document.querySelectorAll('[data-r],.hero h1 .ln>span')].filter(e=>parseFloat(getComputedStyle(e).opacity)<0.99||(e.matches('.ln>span')&&getComputedStyle(e).transform!=='none')).length;
                      const odo=[...document.querySelectorAll('[data-odo]')].map(e=>{const v=e.dataset.odo;const cols=[...e.querySelectorAll('.col')];if(!cols.length)return [v,e.textContent];let s='';let ci=0;for(const ch of v){if(/\\d/.test(ch)){const c=cols[ci++];const m=new DOMMatrix(getComputedStyle(c).transform);const fs=parseFloat(getComputedStyle(e).fontSize);s+=String(Math.round(-m.m42/fs))}else s+=ch}return [v,s]});
                      const ld=[...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>s.textContent);
                      const imgs=[...document.images].filter(i=>i.getAttribute('src')&&!/\\.svg/.test(i.src)).map(i=>i.currentSrc||i.src);
                      const t=[document.title,(document.querySelector('meta[name=description]')||{}).content,(document.querySelector('link[rel=canonical]')||{}).href];
                      const h1=document.querySelectorAll('h1').length;
                      const ring=[...document.querySelectorAll('body *')].filter(e=>{const s=getComputedStyle(e);return s.position==='fixed'&&s.pointerEvents==='none'&&s.borderRadius.includes('50%')}).length;
                      const ph=(document.body.innerText.match(/\\{[A-Z_]+\\}/g)||[]);
                      const offBtns=[...document.querySelectorAll('main .btn')].filter(b=>{const r=b.getBoundingClientRect();return r.width>0&&(r.right>W+1||r.left<-1)}).length;
                      return {W,sw,broken,hidden,odo,ld,imgs,t,h1,ring,ph,offBtns}}''')
                    tag=f'{n}@{w}/{rm}'
                    if res['sw']>res['W']: F(f'{tag} overflow {res["sw"]}>{res["W"]}')
                    if res['broken']: F(f'{tag} broken {res["broken"]}')
                    if res['hidden']: F(f'{tag} hidden after scroll {res["hidden"]}')
                    for want,got in res['odo']:
                        if want!=got: F(f'{tag} odometer {want}!={got}')
                    if res['h1']!=1: F(f'{tag} h1 count {res["h1"]}')
                    if res['ring']: F(f'{tag} possible cursor ring')
                    if res['ph']: F(f'{tag} placeholder leak {res["ph"]}')
                    if res['offBtns']: F(f'{tag} {res["offBtns"]} buttons outside viewport')
                    e2=[x for x in errs if not re.search(r'google|maps|gstatic|404',x,re.I)]
                    if e2: F(f'{tag} console {e2[:3]}')
                    for s in res['ld']:
                        try: json.loads(s)
                        except Exception as ex: F(f'{tag} bad json-ld {ex}')
                    if w==390 and rm=='no-preference' and n=='index':
                        await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(300); await pg.click('.burger'); await pg.wait_for_timeout(500)
                        vis=await pg.evaluate("getComputedStyle(document.querySelector('#mnav')).visibility")
                        if vis!='visible': F('mobile menu did not open')
                        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(400)
                    if n=='index' and rm=='no-preference':
                        await pg.hover('.dent .tooth:nth-of-type(8)') if w==1440 else await pg.click('.dent .tooth:nth-of-type(8)')
                        await pg.wait_for_timeout(300)
                        ok=await pg.evaluate("(()=>{const t=document.querySelector('.dent .tooth.on');return t&&t.dataset.n===document.querySelector('.dent .say h3').textContent})()")
                        if not ok: F(f'{tag} arch caption mismatch')
                        await pg.click('[data-breathe]'); await pg.wait_for_timeout(600)
                        cls=await pg.evaluate("document.querySelector('.orb').className")
                        if 'inhale' not in cls: F(f'{tag} breathe orb did not start')
                        await pg.click('[data-breathe]')
                    if n=='contact' and rm=='no-preference':
                        pins=await pg.evaluate("[...document.querySelectorAll('.pin .pl')].map(l=>{const r=l.getBoundingClientRect();return r.right<=innerWidth&&r.left>=0})")
                        if not all(pins): F(f'{tag} hotspot label off-screen {pins}')
                    if w==1440 and rm=='no-preference':
                        for u,c in Counter(res['imgs']).items():
                            if c>1: F(f'{n} duplicate image {u} x{c}')
                        hs=[]
                        for u in set(res['imgs']):
                            if 'lines' in u: continue
                            data=await (await pg.request.get(u)).body()
                            hs.append((u.split('/')[-1],imagehash.phash(Image.open(io.BytesIO(data)))))
                        for i in range(len(hs)):
                            for j in range(i+1,len(hs)):
                                if hs[i][1]-hs[j][1]<=12: F(f'{n} near-duplicate {hs[i][0]} {hs[j][0]} d={hs[i][1]-hs[j][1]}')
                        print(n,'imgs',len(hs),'H',H,'|',res['t'][0][:60],'| desc',len(res['t'][1] or ''),'|',res['t'][2])
                await ctx.close()
        await b.close()
asyncio.run(main())
print('FAILS',len(fails))
