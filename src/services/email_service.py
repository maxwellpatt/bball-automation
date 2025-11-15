"""
Email Service for sending NBA recap emails
"""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from jinja2 import Environment, FileSystemLoader
import os


class EmailService:
    """Service to send formatted emails"""

    def __init__(self, smtp_server, smtp_port, sender_email, sender_password):
        """
        Initialize Email Service

        Args:
            smtp_server (str): SMTP server address
            smtp_port (int): SMTP server port
            sender_email (str): Sender email address
            sender_password (str): Sender email password/app password
        """
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.sender_email = sender_email
        self.sender_password = sender_password

        # Set up Jinja2 template environment
        template_dir = os.path.join(os.path.dirname(__file__), '..', 'templates')
        self.template_env = Environment(loader=FileSystemLoader(template_dir))

    def send_nba_recap(self, recipient_email, games_data):
        """
        Send NBA recap email

        Args:
            recipient_email (str): Recipient email address
            games_data (list): List of game data dictionaries

        Returns:
            bool: True if email sent successfully, False otherwise
        """
        try:
            # Load and render template
            template = self.template_env.get_template('email_template.html')

            # Format date
            yesterday = datetime.now()
            date_str = yesterday.strftime("%B %d, %Y")

            html_content = template.render(
                games=games_data,
                date=date_str
            )

            # Create message
            message = MIMEMultipart('alternative')
            message['Subject'] = f"🏀 NBA Daily Recap - {date_str}"
            message['From'] = self.sender_email
            message['To'] = recipient_email

            # Add HTML content
            html_part = MIMEText(html_content, 'html')
            message.attach(html_part)

            # Send email
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.sender_password)
                server.send_message(message)

            print(f"✓ Email sent successfully to {recipient_email}")
            return True

        except Exception as e:
            print(f"✗ Error sending email: {e}")
            return False

    def send_test_email(self, recipient_email):
        """
        Send a test email to verify configuration

        Args:
            recipient_email (str): Recipient email address

        Returns:
            bool: True if email sent successfully, False otherwise
        """
        try:
            message = MIMEMultipart()
            message['Subject'] = "NBA Recap - Test Email"
            message['From'] = self.sender_email
            message['To'] = recipient_email

            body = "This is a test email from your NBA recap automation system. Configuration is working correctly!"
            message.attach(MIMEText(body, 'plain'))

            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.sender_password)
                server.send_message(message)

            print(f"✓ Test email sent successfully to {recipient_email}")
            return True

        except Exception as e:
            print(f"✗ Error sending test email: {e}")
            return False
