import asyncio
import random
import sys
import argparse
import nodriver as uc

async def human_like_actions(page):
    """Simulate human mouse movements and scrolling."""
    try:
        width = await page.evaluate("window.innerWidth")
        height = await page.evaluate("window.innerHeight")
        
        for _ in range(2):
            x = random.randint(0, int(width))
            y = random.randint(0, int(height))
            await page.mouse_move(x, y)
            await asyncio.sleep(random.uniform(0.5, 1.0))
        
        await page.scroll_down(random.randint(100, 300))
        await asyncio.sleep(random.uniform(0.5, 1.5))
        await page.scroll_up(random.randint(50, 150))
    except Exception:
        pass # Ignore evaluation errors in headless

async def auto_login(page, username, password):
    """Attempts to automatically log in."""
    print(f"[{username}] Attempting auto-login...")
    
    try:
        # Wait for either the username input or confirm we're already logged in
        username_input = await page.select('input[name="username"]', timeout=5)
        if not username_input:
            print(f"[{username}] No login fields found. Checking if already logged in...")
            return True

        password_input = await page.select('input[name="password"]', timeout=3)
        
        print(f"[{username}] Entering credentials...")
        await username_input.send_keys(username)
        await asyncio.sleep(0.5)
        await password_input.send_keys(password)
        await asyncio.sleep(0.5)
        
        submit_button = await page.select('button[type="submit"]', timeout=3)
        if submit_button:
            await submit_button.click()
            print(f"[{username}] Log in clicked. Waiting for resolution...")
            await asyncio.sleep(5)
            
            # Basic check if login succeeded (e.g., if we are not still on login page)
            url = await page.evaluate("window.location.href")
            if "login" in url:
                print(f"[{username}] Failed to leave login page. Possible incorrect credentials or CAPTCHA.")
                return False
            return True
            
    except Exception as e:
        print(f"[{username}] Auto-login failure: {e}")
        return False
        
    return False

async def main():
    parser = argparse.ArgumentParser(description="Autonomous Checkless Bot")
    parser.add_argument("--url", required=True, help="Target Instagram URL")
    parser.add_argument("--username", required=True, help="Account Username")
    parser.add_argument("--password", required=True, help="Account Password")
    parser.add_argument("--profile-dir", required=True, help="Isolated Chrome Profile Dir")
    parser.add_argument("--proxy", help="Optional proxy string", default=None)
    
    args = parser.parse_args()
    
    browser_args = ["--disable-blink-features=AutomationControlled"]
    if args.proxy:
        browser_args.append(f"--proxy-server={args.proxy}")
        
    print(f"[{args.username}] Starting Headless Browser...")
    
    # Run fully headless for server environments/massive scale
    browser = await uc.start(
        headless=True,
        user_data_dir=args.profile_dir,
        args=browser_args
    )
    
    try:
        print(f"[{args.username}] Navigating to login check...")
        page = await browser.get("https://www.instagram.com/accounts/login/")
        await asyncio.sleep(3)
        
        # 1. Login
        login_success = await auto_login(page, args.username, args.password)
        if not login_success:
            print(f"[{args.username}] FATAL: Login failed or action required. Aborting.")
            return
            
        print(f"[{args.username}] Navigation to Target: {args.url}")
        page = await browser.get(args.url)
        await asyncio.sleep(4)
        
        await human_like_actions(page)
        
        # 2. Autonomous Report Flow (Fail-Fast Architecture)
        print(f"[{args.username}] Executing Report Flow...")
        
        # Step A
        options_button = await page.select('svg[aria-label="More options"]', timeout=3)
        if not options_button:
            print(f"[{args.username}] FATAL: Could not find options button.")
            return
        await options_button.click()
        await asyncio.sleep(1.5)
        
        # Step B
        report_button = await page.find(text="Report", timeout=3)
        if not report_button:
            print(f"[{args.username}] FATAL: Could not find report text.")
            return
        await report_button.click()
        await asyncio.sleep(2)
        
        # Step C
        reason_button = await page.find(text="Spam", timeout=3)
        if not reason_button:
             print(f"[{args.username}] FATAL: Could not find reason.")
             return
        await reason_button.click()
        await asyncio.sleep(2)
        
        # Step D
        submit_button = await page.find(text="Submit", timeout=2)
        if submit_button:
            await submit_button.click()
        else:
            next_button = await page.find(text="Next", timeout=2)
            if next_button:
                await next_button.click()
            else:
                 print(f"[{args.username}] FATAL: Could not find submit/next.")
                 return
                 
        print(f"[{args.username}] SUCCESS: Report Submited.")
        
    except Exception as e:
        print(f"[{args.username}] UNEXPECTED ERROR: {e}")
    finally:
        print(f"[{args.username}] Cleaning up isolated process...")
        browser.stop()

if __name__ == "__main__":
    asyncio.run(main())
