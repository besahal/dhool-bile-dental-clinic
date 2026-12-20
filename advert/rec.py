import sys,asyncio
from playwright.async_api import async_playwright
FPS=30;DUR=20.5
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':1080,'height':1920})
    await pg.goto('file:///tmp/vid/v.html');await pg.wait_for_timeout(800)
    n=int(FPS*DUR)
    for f in range(n):
      t=f*1000/FPS
      await pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={t}}})")
      await pg.screenshot(path=f'/tmp/vid/fr/{f:04d}.jpg',type='jpeg',quality=92)
    await b.close()
asyncio.run(main())
