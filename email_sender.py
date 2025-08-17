from email.message import EmailMessage
import ssl
import smtplib
import os
import getpass

# Get email credentials securely
email_sender = input("Enter your email address: ").strip()
if not email_sender:
    email_sender = 'vishu.devac@gmail.com'

# Try to get password from environment variable first, then prompt
email_password = os.getenv('EMAIL_PASSWORD')
if not email_password:
    email_password = getpass.getpass("Enter your email password: ")

# Get multiple recipient emails
print("Enter recipient email addresses (comma-separated for multiple):")
email_receivers_input = input("Recipients: ").strip()
if not email_receivers_input:
    print("Error: At least one recipient email address is required!")
    exit(1)

# Split and clean email addresses
email_receivers = [email.strip() for email in email_receivers_input.split(',') if email.strip()]

subject = 'Hello there'
body = """
This is a test email
"""

try:
    # Create email message
    em = EmailMessage()
    em['From'] = email_sender
    em['To'] = ', '.join(email_receivers)  # Format for display
    em['Subject'] = subject
    em.set_content(body)

    # Create SSL context
    context = ssl.create_default_context()

    # Send email to all recipients
    print(f"Connecting to SMTP server to send to {len(email_receivers)} recipients...")
    with smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context) as smtp:
        print("Logging in...")
        smtp.login(email_sender, email_password)
        print("Sending emails...")
        smtp.sendmail(email_sender, email_receivers, em.as_string())
        print(f"Email sent successfully to {len(email_receivers)} recipients!")

except smtplib.SMTPAuthenticationError:
    print("Error: Authentication failed. Please check your email and password.")
    print("Note: For Gmail, you may need to use an App Password instead of your regular password.")
except smtplib.SMTPException as e:
    print(f"SMTP Error: {e}")
except Exception as e:
    print(f"Error: {e}")
