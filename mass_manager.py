import csv
import subprocess
import os
import time

def read_accounts(filepath):
    accounts = []
    if not os.path.exists(filepath):
        print(f"Error: {filepath} not found.")
        return accounts
        
    with open(filepath, 'r') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
             # Aggressively strip spaces from keys and values so table formatting works
             cleaned_row = {k.strip(): v.strip() for k, v in row.items() if k and v is not None}
             if cleaned_row.get('username'):
                 accounts.append(cleaned_row)
    return accounts

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Mass Reporting Master Manager")
    parser.add_argument("target_url", help="The target Instagram URL to report")
    args = parser.parse_args()
    
    print("====================================")
    print("  MASS REPORTING MASTER MANAGER     ")
    print(f"  TARGET: {args.target_url}")
    print("====================================\n")
    
    csv_file = "accounts.csv"
    accounts = read_accounts(csv_file)
    
    if not accounts:
        print("No accounts found to process. Exiting.")
        return
        
    print(f"Found {len(accounts)} accounts in {csv_file}. Preparing queue...\n")
    
    # Create a base directory for all isolated profiles if it doesn't exist
    profiles_dir = "bot_profiles"
    os.makedirs(profiles_dir, exist_ok=True)
    
    success_count = 0
    fail_count = 0
    
    # Run them sequentially to avoid overloading System RAM
    for idx, account in enumerate(accounts, 1):
        username = account.get('username')
        password = account.get('password')
        proxy = account.get('proxy', '').strip()
        target_url = args.target_url
        
        if not username or not password:
            print(f"[{idx}/{len(accounts)}] SKIP: Missing required data for {username}")
            fail_count += 1
            continue
            
        print(f"--- Processing {idx}/{len(accounts)}: {username} ---")
        
        # Ensure a totally isolated browser session folder
        profile_path = os.path.join(profiles_dir, f"profile_{username}")
        
        # Build the command for the autonomous subprocess
        # We use .venv/bin/python to ensure it runs with the correct nodriver module
        cmd = [
            ".venv/bin/python", "autonomous_report_bot.py",
            "--url", target_url,
            "--username", username,
            "--password", password,
            "--profile-dir", profile_path
        ]
        
        if proxy:
            cmd.extend(["--proxy", proxy])
            
        print(f"[{username}] Dispatching bot engine...")
        
        try:
            # We capture the output here to keep the master terminal clean, 
            # while still letting the operator see what the bot prints.
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=180 # Hard timeout of 3 minutes per account so one stuck bot doesn't freeze the whole farm
            )
            
            # Print the bot's standard output prefixed
            for line in result.stdout.split('\n'):
                if line.strip():
                    print(f"  {line}")
                    
            if "SUCCESS:" in result.stdout:
                success_count += 1
            else:
                fail_count += 1
                
        except subprocess.TimeoutExpired:
            print(f"[{username}] CRITICAL TIMEOUT: Bot hung for >3 minutes. Killed.")
            fail_count += 1
        except Exception as e:
             print(f"[{username}] DISPATCH ERROR: {e}")
             fail_count += 1
             
        # Delay between accounts to avoid immediate IP flags
        print(f"Finished. Sleeping 5 seconds before next account...\n")
        time.sleep(5)

    print("====================================")
    print("          BATCH COMPLETE            ")
    print(f"     Total Accounts: {len(accounts)}")
    print(f"     Successful:     {success_count}")
    print(f"     Failed/Blocked: {fail_count}")
    print("====================================")

if __name__ == "__main__":
    main()
