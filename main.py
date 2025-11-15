#!/usr/bin/env python3
"""
NBA Daily Recap Email Automation
Sends daily email with NBA game scores and top performers
"""
import os
import sys
from datetime import datetime
from dotenv import load_dotenv

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from services.nba_service import NBAService
from services.email_service import EmailService


def main():
    """Main function to fetch NBA data and send recap email"""
    print("=" * 50)
    print("NBA Daily Recap Email Automation")
    print("=" * 50)
    print(f"Running at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()

    # Load environment variables
    load_dotenv()

    # Get configuration from environment
    recipient_email = os.getenv('RECIPIENT_EMAIL')
    smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
    smtp_port = int(os.getenv('SMTP_PORT', '587'))
    sender_email = os.getenv('SENDER_EMAIL')
    sender_password = os.getenv('SENDER_PASSWORD')

    # Validate configuration
    if not all([recipient_email, sender_email, sender_password]):
        print("✗ Error: Missing required environment variables")
        print("Please ensure the following are set in your .env file:")
        print("  - RECIPIENT_EMAIL")
        print("  - SENDER_EMAIL")
        print("  - SENDER_PASSWORD")
        return 1

    print(f"Recipient: {recipient_email}")
    print(f"SMTP Server: {smtp_server}:{smtp_port}")
    print()

    # Initialize services
    nba_service = NBAService()
    email_service = EmailService(
        smtp_server=smtp_server,
        smtp_port=smtp_port,
        sender_email=sender_email,
        sender_password=sender_password
    )

    # Fetch NBA games
    print("Fetching NBA games from previous day...")
    games = nba_service.get_previous_day_games()

    if games:
        print(f"✓ Found {len(games)} game(s)")
        for game in games:
            home = game['home_team']
            away = game['away_team']
            print(f"  {away['tricode']} {away['score']} @ {home['tricode']} {home['score']} - {game['game_status']}")
    else:
        print("✓ No games found (or off-season)")

    print()

    # Send email
    print("Sending recap email...")
    success = email_service.send_nba_recap(recipient_email, games)

    if success:
        print("✓ Recap email sent successfully!")
        return 0
    else:
        print("✗ Failed to send recap email")
        return 1


if __name__ == "__main__":
    exit(main())
