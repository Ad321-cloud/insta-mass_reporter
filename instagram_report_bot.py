import asyncio
import random
import sys
import argparse
import nodriver as uc

async def human_like_actions(page):
    """Simulate human mouse movements and scrolling."""
    print("Simulating human movements to build credibility...")
    
    # Get typical viewport size
    width = await page.evaluate("window.innerWidth")
    height = await page.evaluate("window.innerHeight")
    
    # Random slow cursor movements
    for _ in range(3):
        x = random.randint(0, int(width))
        y = random.randint(0, int(height))
        await page.mouse_move(x, y)
        await asyncio.sleep(random.uniform(0.5, 1.5))
    
    # Natural scroll down and up
    print("Scrolling to simulate reading...")
    await page.scroll_down(random.randint(100, 300))
    await asyncio.sleep(random.uniform(1, 2))
    await page.scroll_up(random.randint(50, 150))
    await asyncio.sleep(random.uniform(1, 2))

async def main():
    parser = argparse.ArgumentParser(description="Instagram Report Bot")
    parser.add_argument("url", help="Target Instagram URL (post or profile)")
    parser.add_argument("--proxy", help="Optional proxy string (e.g., ip:port)", default=None)
    
    # Check if run without arguments
    if len(sys.argv) < 2:
        parser.print_help()
        print("\nExample: python instagram_report_bot.py https://www.instagram.com/p/SHORTCODE/ --proxy 77.103.240.3:80")
        return
        
    args = parser.parse_args()
    target_url = args.url
    
    print("Starting the Instagram Report Bot...")
    
    browser_args = ["--disable-blink-features=AutomationControlled"]
    if args.proxy:
        print(f"Connecting through proxy: {args.proxy}")
        browser_args.append(f"--proxy-server={args.proxy}")
    
    # Start browser with a persistent profile directory to keep login sessions and cookies.
    # This lowers the chance of CAPTCHAs on subsequent runs.
    browser = await uc.start(
        headless=False,
        user_data_dir="ig_profile",
        args=browser_args
    )
    
    # 1. Login Handling
    print("\nGoing to Instagram to check login status...")
    page = await browser.get("https://www.instagram.com/")
    
    # Wait to see if we're redirected to login or already home
    await asyncio.sleep(5)
    
    print("\n--- MANUAL INTERVENTION CHECK ---")
    print("Please check the open browser window.")
    print("If you are NOT logged in, please log in now. Your session will be saved for future runs.")
    print("If you see a CAPTCHA or 'Confirm it's you' screen, please complete it.")
    input("Press Enter in this terminal ONCE you are logged in and on the homepage...")
    
    # 2. Navigation to Target
    print(f"\nNavigating to target URL: {target_url}")
    page = await browser.get(target_url)
    
    print("Waiting for page to fully load...")
    await asyncio.sleep(5)
    
    # 3. Simulate Human Behavior
    await human_like_actions(page)
    
    # 4. Starting the Reporting Logic
    print("\n--- STARTING REPORT FLOW ---")
    
    try:
        # Step A: Find the Options ("...") button
        print("Attempting to find the 'More options' or '...' button...")
        
        # In modern React apps, sometimes `select` on complex SVGs fails or the icon is deeply nested.
        # We try to look for the svg by aria-label.
        options_button = await page.select('svg[aria-label="More options"]')
        
        if options_button:
            print("Found 'More options' icon. Clicking it...")
            await options_button.click()
        else:
            print("[Warning] Could not find 'More options' button automatically.")
            print("Please click the '...' options button manually in the browser.")
            input("Press Enter after clicking the '...' options button...")
            
        await asyncio.sleep(2)
        
        # Step B: Click 'Report'
        print("Looking for the 'Report' button in the menu...")
        report_button = await page.find(text="Report", timeout=3)
        
        if report_button:
            print("Found 'Report'. Clicking it...")
            await report_button.click()
        else:
            print("[Warning] Could not find the text 'Report'. Please click it manually if visible.")
            input("Press Enter after clicking 'Report'...")
        
        await asyncio.sleep(3)
        
        # Step C: Select a Reason
        # We use a preset reason for demonstration. This can be parameterized.
        reason_text = "Spam" 
        print(f"Looking for reason '{reason_text}'...")
        reason_button = await page.find(text=reason_text, timeout=3)
        
        if reason_button:
            print(f"Found '{reason_text}'. Clicking it...")
            await reason_button.click()
        else:
            print(f"[Warning] Could not find '{reason_text}' automatically.")
            print("Please select the reason manually.")
            input("Press Enter after selecting the reason...")
            
        await asyncio.sleep(2)
        
        # Step D: Submit / Next
        print("Attempting to submit...")
        submit_button = await page.find(text="Submit", timeout=2)
        if submit_button:
            await submit_button.click()
            print("Clicked Submit.")
        else:
            # Sometimes it's a 'Next' button before Submit
            next_button = await page.find(text="Next", timeout=2)
            if next_button:
                await next_button.click()
                print("Clicked Next.")
            else:
                print("Could not find Submit or Next automatically.")
                print("Please complete the final steps manually.")
                input("Press Enter once the report is fully submitted...")
                
        print("\n=> Report flow finished successfully!")
        
    except Exception as e:
        print(f"\n[ERROR] An unexpected error occurred: {e}")
        print("This could be due to unexpected UI changes, missing elements, or an automated block.")
        print("You can manually complete the process in the opened browser window.")
        input("Press Enter here when you are done to close the browser...")

    print("\nClosing browser in 3 seconds...")
    await asyncio.sleep(3)
    browser.stop()
    print("Goodbye.")

if __name__ == "__main__":
    asyncio.run(main())
