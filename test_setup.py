#!/usr/bin/env python3
"""
Test script to verify NBA recap automation setup
"""
import os
import sys
from dotenv import load_dotenv

print("=" * 50)
print("NBA Recap Automation - Setup Test")
print("=" * 50)
print()

# Test 1: Check Python version
print("1. Checking Python version...")
if sys.version_info >= (3, 7):
    print(f"   ✓ Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
else:
    print(f"   ✗ Python 3.7+ required (found {sys.version_info.major}.{sys.version_info.minor})")
    sys.exit(1)

# Test 2: Check dependencies
print("\n2. Checking dependencies...")
required_packages = ['nba_api', 'dotenv', 'jinja2', 'requests']
missing_packages = []

for package in required_packages:
    try:
        if package == 'dotenv':
            __import__('dotenv')
        else:
            __import__(package)
        print(f"   ✓ {package}")
    except ImportError:
        print(f"   ✗ {package} (missing)")
        missing_packages.append(package)

if missing_packages:
    print(f"\n   Install missing packages: pip install {' '.join(missing_packages)}")
    sys.exit(1)

# Test 3: Check .env file
print("\n3. Checking .env configuration...")
if not os.path.exists('.env'):
    print("   ✗ .env file not found")
    print("   Run: cp .env.example .env")
    sys.exit(1)

load_dotenv()

recipient_email = os.getenv('RECIPIENT_EMAIL')
sender_email = os.getenv('SENDER_EMAIL')
sender_password = os.getenv('SENDER_PASSWORD')

if recipient_email and recipient_email != 'mcpatterson0@gmail.com':
    print(f"   ✓ RECIPIENT_EMAIL: {recipient_email}")
else:
    print(f"   ✓ RECIPIENT_EMAIL: {recipient_email} (using default)")

if sender_email and sender_email != 'your-email@gmail.com':
    print(f"   ✓ SENDER_EMAIL: {sender_email}")
else:
    print("   ✗ SENDER_EMAIL not configured")
    print("   Update SENDER_EMAIL in .env file")
    sys.exit(1)

if sender_password and sender_password != 'your-app-password-here':
    print(f"   ✓ SENDER_PASSWORD: {'*' * len(sender_password)}")
else:
    print("   ✗ SENDER_PASSWORD not configured")
    print("   Update SENDER_PASSWORD in .env file with your Gmail App Password")
    sys.exit(1)

# Test 4: Check project structure
print("\n4. Checking project structure...")
required_files = [
    'main.py',
    'src/services/nba_service.py',
    'src/services/email_service.py',
    'src/templates/email_template.html'
]

for file_path in required_files:
    if os.path.exists(file_path):
        print(f"   ✓ {file_path}")
    else:
        print(f"   ✗ {file_path} (missing)")
        sys.exit(1)

# Test 5: Try importing services
print("\n5. Testing service imports...")
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    from services.nba_service import NBAService
    print("   ✓ NBAService imported")
except Exception as e:
    print(f"   ✗ NBAService import failed: {e}")
    sys.exit(1)

try:
    from services.email_service import EmailService
    print("   ✓ EmailService imported")
except Exception as e:
    print(f"   ✗ EmailService import failed: {e}")
    sys.exit(1)

print("\n" + "=" * 50)
print("✓ All tests passed!")
print("=" * 50)
print()
print("Next steps:")
print("1. Run 'python3 main.py' to test the complete workflow")
print("2. Set up cron job for daily 7 AM delivery (see README.md)")
print()
