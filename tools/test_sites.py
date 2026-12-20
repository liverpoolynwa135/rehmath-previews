import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        errs=[]
        for slug in ["a2b","slades-florist","ubeauty-clinic"]:
            for w,h,tag in [(1280,800,"desk"),(390,844,"phone")]:
                pg = await b.new_page(viewport={"width":w,"height":h})
                pg.on("pageerror", lambda e: errs.append(str(e)))
                await pg.goto(f"file:///home/claude/sites4/{slug}/index.html")
                await pg.wait_for_timeout(1800)
                await pg.screenshot(path=f"q-{slug}-{tag}-0.png")
                if True:
                    for sid in [{"a2b":"s-boilers","slades-florist":"s-bouquets","ubeauty-clinic":"s-aesthetics"}[slug],"s-work","s-help","s-contact"]:
                        await pg.evaluate(f"document.getElementById('{sid}').scrollIntoView()")
                        await pg.wait_for_timeout(1500)
                        await pg.screenshot(path=f"q-{slug}-{tag}-{sid}.png")
                sw = await pg.evaluate("document.documentElement.scrollWidth")
                print(slug, tag, "scrollWidth", sw)
                await pg.close()
        print("errors:", errs)
        await b.close()
asyncio.run(main())
