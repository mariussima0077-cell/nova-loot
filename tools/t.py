import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        try: b=await p.chromium.launch()
        except Exception: b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page(viewport={'width':360,'height':760},device_scale_factor=2)
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
        await pg.route('**/fonts.*/**',lambda r:r.abort())
        await pg.goto('file:///home/claude/game/out/index.html')
        await pg.wait_for_timeout(2500)
        await pg.screenshot(path='s0.png'); await pg.click('#load'); await pg.wait_for_timeout(700); await pg.click('#spd')
        for i in range(12):
            await pg.click('#crate'); await pg.wait_for_timeout(900)
            if await pg.locator('#modal.show #mE').count():
                if i==8:
                    await pg.screenshot(path='s_modal.png')
                await pg.click('#mE'); await pg.wait_for_timeout(100)
        await pg.wait_for_timeout(1500)
        await pg.screenshot(path='s1.png')
        await pg.wait_for_timeout(9000)
        await pg.screenshot(path='s2.png')
        await pg.evaluate("__game.S().stage=24;__game.B.wave=4;__game.S().gear.blaster={s:'blaster',r:5,l:9,v:9999};__game.S().gear.helmet={s:'helmet',r:4,l:9,v:99999};__game.S().gear.core={s:'core',r:3,l:9,v:99999};__game.B.en=null;__game.B.mode='advance'"); await pg.wait_for_timeout(2600); await pg.screenshot(path='s4.png'); await pg.wait_for_timeout(700); await pg.screenshot(path='s5.png'); await pg.click('#crate'); await pg.wait_for_timeout(250); await pg.screenshot(path='s7.png'); await pg.wait_for_timeout(700)
        if await pg.locator('#modal.show #mE').count(): await pg.screenshot(path='s_modal.png'); await pg.click('#mE'); await pg.wait_for_timeout(200)
        await pg.click('#bc'); await pg.wait_for_timeout(400); await pg.screenshot(path='s3.png'); await pg.click('#mX'); await pg.click('#nh'); await pg.wait_for_timeout(400); await pg.screenshot(path='s6.png'); await pg.click('#mX'); await pg.click('#ns'); await pg.wait_for_timeout(400); await pg.screenshot(path='s8.png'); await pg.evaluate("__game.S().gems=1000"); await pg.click('#m10'); await pg.wait_for_timeout(300); await pg.click('#mY'); await pg.wait_for_timeout(900); await pg.screenshot(path='s9.png'); await pg.click('#mK'); await pg.wait_for_timeout(400); await pg.screenshot(path='s10.png')
        print(await pg.evaluate("JSON.stringify({st:__game.S().stage,lvl:__game.S().lvl,gold:__game.S().gold,keys:__game.S().keys,mode:__game.B.mode,wave:__game.B.wave})"))
        print('ERR',[e for e in errs if 'fonts' not in e and 'ERR_' not in e][:5], len(errs))
        await b.close()
asyncio.run(main())
