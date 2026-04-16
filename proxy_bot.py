import asyncio
import nodriver as uc

async def main():
    print("Starting the browser with a proxy...")
    
    # --- PROXY CONFIGURATION ---
    # REPLACE THIS with your actual proxy information.
    # Format: "ip_address:port" or "ip_address:port:username:password"
    proxy_string = "77.103.240.3"  # <-- IMPORTANT: CHANGE THIS TO A WORKING PROXY
    
    print(f"Attempting to connect through proxy: {proxy_string}")
    
    try:
        # Start browser with proxy argument
        browser = await uc.start(
            headless=False,
            args=[
                "--disable-blink-features=AutomationControlled",
                f"--proxy-server={proxy_string}"
            ]
        )
        
        # Test the IP address
        print("Visiting httpbin.org to check our IP...")
        page = await browser.get("https://httpbin.org/ip")
        
        # Wait a moment for the page to load and keep it open for review
        print("Review the browser window to see if the IP matches your proxy.")
        await asyncio.sleep(10)
        
        print("Closing browser.")
        browser.stop()
        
    except Exception as e:
        print(f"An error occurred: {e}")
        print("Check if the proxy is active and reachable.")

if __name__ == "__main__":
    asyncio.run(main())
