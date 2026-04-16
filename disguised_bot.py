import asyncio
import random
import nodriver as uc

async def main():
    print("Starting the advanced disguised browser...")
    
    # Define random screen resolutions
    resolutions = [
        (1920, 1080),
        (1366, 768),
        (1536, 864),
        (1440, 900),
        (1280, 720)
    ]
    width, height = random.choice(resolutions)
    
    # Random user agents
    user_agents = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/120.0",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:109.0) Gecko/20100101 Firefox/120.0"
    ]
    user_agent = random.choice(user_agents)
    
    # Start the browser with custom arguments
    browser = await uc.start(
        headless=False,
        args=[
            "--disable-blink-features=AutomationControlled",
            f"--window-size={width},{height}",
            f"--user-agent={user_agent}"
        ]
    )
    
    # Open the test page
    print("Opening test page to check fingerprint...")
    page = await browser.get("https://bot.sannysoft.com/")
    
    # Wait to see the results
    print("Waiting 10 seconds to check results...")
    await asyncio.sleep(10)
    
    print("Closing browser.")
    browser.stop()

if __name__ == "__main__":
    asyncio.run(main())