# NBA Daily Recap Email Automation

An automated email system that sends you daily NBA game recaps including scores, team records, and top performers from the previous day. Perfect for NBA fans who can't watch games live!

## Features

- Fetches NBA game scores from the previous day using the official NBA API
- Includes team records (wins/losses)
- Shows top performers for each game (points, rebounds, assists)
- Beautiful HTML email template
- Automated daily delivery at 7 AM London time
- No API keys required for NBA data

## Prerequisites

- Python 3.7+
- Gmail account (or other SMTP email provider)
- Linux/macOS system with cron (or Windows Task Scheduler)

## Installation

1. Clone this repository:
```bash
git clone <your-repo-url>
cd bball-automation
```

2. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure your email settings:
```bash
cp .env.example .env
nano .env  # Or use your preferred editor
```

## Email Configuration

### Gmail Setup (Recommended)

1. Go to your Google Account settings
2. Enable 2-Factor Authentication if not already enabled
3. Generate an App Password:
   - Go to Security → 2-Step Verification → App passwords
   - Select "Mail" and your device
   - Copy the 16-character password

4. Update your `.env` file:
```env
RECIPIENT_EMAIL=mcpatterson0@gmail.com
SENDER_EMAIL=your-gmail@gmail.com
SENDER_PASSWORD=your-16-char-app-password
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
```

### Other Email Providers

For other providers, update the SMTP settings accordingly:

**Outlook/Hotmail:**
- SMTP_SERVER=smtp-mail.outlook.com
- SMTP_PORT=587

**Yahoo:**
- SMTP_SERVER=smtp.mail.yahoo.com
- SMTP_PORT=587

## Usage

### Manual Run (Testing)

Run the script manually to test:
```bash
python3 main.py
```

You should see output like:
```
==================================================
NBA Daily Recap Email Automation
==================================================
Running at: 2025-11-15 07:00:00

Recipient: mcpatterson0@gmail.com
SMTP Server: smtp.gmail.com:587

Fetching NBA games from previous day...
✓ Found 8 game(s)
  BOS 112 @ NYK 108 - Final
  LAL 105 @ GSW 118 - Final
  ...

Sending recap email...
✓ Email sent successfully to mcpatterson0@gmail.com
✓ Recap email sent successfully!
```

### Automated Daily Delivery (7 AM London Time)

#### Using Cron (Linux/macOS)

1. Make the main script executable:
```bash
chmod +x main.py
```

2. Edit your crontab:
```bash
crontab -e
```

3. Add this line to run at 7 AM London time (adjust for BST/GMT as needed):
```cron
# For GMT (winter time)
0 7 * * * cd /home/user/bball-automation && /home/user/bball-automation/venv/bin/python3 /home/user/bball-automation/main.py >> /home/user/bball-automation/logs/cron.log 2>&1

# For BST (summer time) - runs at 6 AM GMT which is 7 AM BST
0 6 * * * cd /home/user/bball-automation && /home/user/bball-automation/venv/bin/python3 /home/user/bball-automation/main.py >> /home/user/bball-automation/logs/cron.log 2>&1
```

4. Create logs directory:
```bash
mkdir -p logs
```

**Note:** You may want to use both cron entries and comment/uncomment based on the season, or use a timezone-aware approach.

#### Alternative: Using systemd timers (Linux)

Create a systemd service:

```bash
sudo nano /etc/systemd/system/nba-recap.service
```

```ini
[Unit]
Description=NBA Daily Recap Email
After=network.target

[Service]
Type=oneshot
User=user
WorkingDirectory=/home/user/bball-automation
ExecStart=/home/user/bball-automation/venv/bin/python3 /home/user/bball-automation/main.py
```

Create a timer:

```bash
sudo nano /etc/systemd/system/nba-recap.timer
```

```ini
[Unit]
Description=NBA Daily Recap Timer
Requires=nba-recap.service

[Timer]
OnCalendar=*-*-* 07:00:00
Persistent=true

[Install]
WantedBy=timers.target
```

Enable and start:
```bash
sudo systemctl enable nba-recap.timer
sudo systemctl start nba-recap.timer
sudo systemctl list-timers  # Check it's scheduled
```

#### Cloud Deployment (Alternative)

For more reliable delivery, consider deploying to a cloud service:

**AWS Lambda + EventBridge:**
- Package the application with dependencies
- Create a Lambda function
- Use EventBridge to trigger at 7 AM London time

**Google Cloud Functions + Cloud Scheduler:**
- Deploy as a Cloud Function
- Use Cloud Scheduler with timezone support

**GitHub Actions:**
- Use scheduled workflows (note: may have delays of 5-15 minutes)

## Project Structure

```
bball-automation/
├── main.py                          # Main orchestration script
├── requirements.txt                 # Python dependencies
├── .env.example                     # Example environment configuration
├── .env                            # Your configuration (gitignored)
├── README.md                       # This file
├── src/
│   ├── services/
│   │   ├── nba_service.py         # NBA API integration
│   │   └── email_service.py       # Email sending service
│   └── templates/
│       └── email_template.html    # HTML email template
└── logs/                          # Log files (created on first run)
```

## Troubleshooting

### No email received

1. Check spam/junk folder
2. Verify email credentials in `.env`
3. Run manually and check for error messages
4. Check cron logs: `cat logs/cron.log`

### "Authentication failed" error

- Ensure you're using an App Password, not your regular password
- Verify 2FA is enabled on your Google account
- Double-check the password has no spaces

### No games found

- This is normal during the NBA off-season (mid-June to mid-October)
- The script will still send an email noting no games were played
- During the season, games are typically played Tuesday-Sunday

### Cron not running

- Check cron service: `sudo systemctl status cron`
- View cron logs: `grep CRON /var/log/syslog`
- Ensure absolute paths are used in crontab

## Customization

### Change Email Time

Edit your cron schedule or systemd timer to your preferred time.

### Modify Email Template

Edit `src/templates/email_template.html` to customize the email appearance.

### Add More Stats

Modify `src/services/nba_service.py` to fetch additional statistics like:
- Shooting percentages
- Three-pointers made
- Blocks and steals
- Plus/minus

## Security Notes

- Never commit your `.env` file to version control
- Use App Passwords, not your main email password
- Keep your `SENDER_PASSWORD` secure
- Rotate App Passwords periodically

## License

MIT License - See LICENSE file for details

## Contributing

Feel free to submit issues or pull requests for improvements!

## Acknowledgments

- NBA API: https://github.com/swar/nba_api
- Built for NBA fans in London (and everywhere else!)
