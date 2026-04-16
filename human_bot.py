import asyncio
import random
import nodriver as uc

async def human_like_actions(page):
    """Simulate human mouse movements and scrolling."""
    print("Simulating human movements...")
    
    # Get viewport size correctly
    width = await page.evaluate("window.innerWidth")
    height = await page.evaluate("window.innerHeight")
    
    # Move mouse to random positions
    for _ in range(3):
        x = random.randint(0, int(width))
        y = random.randint(0, int(height))
        
        print(f"Moving mouse to ({x}, {y})")
        await page.mouse_move(x, y)
        await asyncio.sleep(random.uniform(0.5, 2.0))
    
    # Scroll down the page a bit
    print("Scrolling down the page...")
    await page.scroll_down(random.randint(200, 500))
    await asyncio.sleep(random.uniform(1, 3))

async def main():
    print("Starting the human-like browser...")
    
    # Correct browser initialization for nodriver
    browser = await uc.start(
        headless=False,
        args=["--disable-blink-features=AutomationControlled"]
    )
    
    print("Going to Instagram...")
    page = await browser.get("https://www.instagram.com/accounts/login/")
    
    print("Waiting for the page to load...")
    await asyncio.sleep(random.uniform(3, 5))
    
    # Run human-like actions
    await human_like_actions(page)
    
    print("Waiting a bit more before closing...")
    await asyncio.sleep(5)
    
    print("All done. Closing.")
    # Correct way to close browser in nodriver (sync method)
    browser.stop()

if __name__ == "__main__":
    asyncio.run(main())
