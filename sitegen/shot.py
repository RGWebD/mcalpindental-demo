import asyncio,sys
from playwright.async_api import async_playwright
import http.server,threading,functools,socketserver
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
socketserver.TCPServer.allow_reuse_address=True
srv=socketserver.ThreadingTCPServer(('127.0.0.1',8961),functools.partial(Q,directory='/workspace/mcalpindental/site'));threading.Thread(target=srv.serve_forever,daemon=True).start()
tag=sys.argv[1]; pages=sys.argv[2].split(',')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,h in [(1440,900),(390,844)]:
            c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1)
            await c.add_init_script("try{sessionStorage.setItem('mcintro','1')}catch(e){}")
            pg=await c.new_page()
            for n in pages:
                await pg.goto(f'http://127.0.0.1:8961/{n}.html',wait_until='domcontentloaded'); await pg.wait_for_timeout(1200)
                H=await pg.evaluate('document.body.scrollHeight')
                for y in range(0,H,500): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(90)
                await pg.wait_for_timeout(2600); await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(500)
                await pg.screenshot(path=f'/workspace/mcalpindental/shots/{tag}_{n}_{w}.png',full_page=True)
                print(n,w,await pg.evaluate('document.body.scrollHeight'))
        await b.close()
asyncio.run(main())
