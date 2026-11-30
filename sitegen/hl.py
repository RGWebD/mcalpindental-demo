import asyncio
from playwright.async_api import async_playwright
import http.server,threading,functools,socketserver
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
socketserver.TCPServer.allow_reuse_address=True
srv=socketserver.ThreadingTCPServer(('127.0.0.1',8963),functools.partial(Q,directory='/workspace/mcalpindental/site'));threading.Thread(target=srv.serve_forever,daemon=True).start()
U='http://127.0.0.1:8963/'; S='/workspace/mcalpindental/shots/'
async def sect(pg,sel,path,pad=40):
    H=await pg.evaluate('document.body.scrollHeight')
    for y in range(0,H,500): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(60)
    y=await pg.evaluate(f"document.querySelector('{sel}').getBoundingClientRect().top+scrollY")
    await pg.evaluate(f'scrollTo(0,{y}-{pad})'); await pg.wait_for_timeout(2600)
    await pg.screenshot(path=path)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=await b.new_context(viewport={'width':1440,'height':900}); pg=await c.new_page()
        await pg.goto(U+'index.html'); await pg.wait_for_timeout(1500); await pg.screenshot(path=S+'hl_intro_1440.png')
        await pg.wait_for_timeout(2600); await pg.screenshot(path=S+'final_home_hero_1440.png')
        await sect(pg,'.arch-sec',S+'hl_arch_1440.png',0)
        await pg.goto(U+'patients.html'); await sect(pg,'.cmp',S+'hl_compare_1440.png',120)
        c2=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2); await c2.add_init_script("sessionStorage.setItem('mcintro','1')"); m=await c2.new_page()
        await m.goto(U+'index.html'); await m.wait_for_timeout(2500); await m.screenshot(path=S+'final_home_hero_390.png')
        await m.goto(U+'contact.html',wait_until='domcontentloaded'); await sect(m,'.hs',S+'hl_hotspot_390.png',90)
        await b.close()
asyncio.run(main())
