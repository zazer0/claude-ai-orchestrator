#!/usr/bin/env python3
import os
from dotenv import load_dotenv

def test_environment():
    load_dotenv()
    
    print("Checking environment variables...")
    
    required_vars = {
        'CLAUDE_COOKIE_HEADER': 'Cookie header',
        'CLAUDE_USER_AGENT': 'User agent',
        'CLAUDE_ORGANIZATION_ID': 'Organization ID'
    }
    
    missing = []
    
    for var, name in required_vars.items():
        value = os.getenv(var)
        if value and value != f'your_{var.lower()}_here':
            print(f"✓ {name} is set")
        else:
            print(f"✗ {name} is missing or not configured")
            missing.append(name)
    
    if missing:
        print(f"\nPlease configure the following in your .env file:")
        for item in missing:
            print(f"  - {item}")
        print("\nRefer to SETUP.md for instructions on how to obtain these values.")
        return False
    else:
        print("\n✓ All environment variables are configured!")
        print("You can now run: python app.py")
        return True

if __name__ == "__main__":
    test_environment()