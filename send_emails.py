import pandas as pd
import time
import smtplib
from email.message import EmailMessage

# Email template
EMAIL_TEMPLATE = """
Subject: Exciting {Product_Interest} Solutions for {Company}

Dear {First_Name},

I hope this email finds you well. I came across {Company} and was impressed by your company's innovative approach in the industry.

I wanted to reach out because I believe our {Product_Interest} solutions could be a perfect fit for {Company}'s growth objectives. We've helped similar companies in your sector achieve significant improvements in efficiency and cost savings.

Our {Product_Interest} services include:
• Customized solutions tailored to your specific needs
• 24/7 support and maintenance
• Proven track record with industry leaders
• Flexible implementation timeline

I would love to schedule a brief 15-minute call to discuss how we can help {Company} achieve your goals. Would you be available for a quick conversation this week?

Best regards,
[Your Name]
[Your Title]
[Company Name]
[Phone Number]
[Email Address]
"""

def send_email(to_address, subject, body):
    """
    Send an email using Gmail's SMTP server.
    
    Args:
        to_address (str): Recipient's email address
        subject (str): Email subject line
        body (str): Email body content
    
    Returns:
        bool: True if email sent successfully, False otherwise
    """
    # Email credentials (replace with your actual credentials)
    sender_email = "animatic.007@gmail.com"  # Replace with your Gmail address
    sender_password = "kakqdvbxztbjobig"  # Replace with your Gmail app password
    
    try:
        # Create message object
        msg = EmailMessage()
        msg['From'] = sender_email
        msg['To'] = to_address
        msg['Subject'] = subject
        msg.set_content(body)
        
        # Connect to Gmail's SMTP server
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            # Start TLS encryption
            server.starttls()
            
            # Login to Gmail
            server.login(sender_email, sender_password)
            
            # Send email
            server.send_message(msg)
            
        print(f"Email sent successfully to {to_address}")
        return True
        
    except smtplib.SMTPAuthenticationError:
        print("Error: Authentication failed. Please check your email credentials.")
        return False
    except smtplib.SMTPRecipientsRefused:
        print(f"Error: Recipient {to_address} refused the email.")
        return False
    except smtplib.SMTPException as e:
        print(f"Error: SMTP error occurred: {e}")
        return False
    except Exception as e:
        print(f"Error: An unexpected error occurred: {e}")
        return False

# Read the CSV file into a DataFrame
try:
    df = pd.read_csv('leads.csv')
    print("Data loaded successfully!")
    
    # Display basic information about the DataFrame
    print("DataFrame shape:", df.shape)
    print("\nFirst few rows:")
    print(df.head())
    
    print("\nColumn names:")
    print(df.columns.tolist())
    
    print("\nData types:")
    print(df.dtypes)
    
    # Send personalized emails to each lead
    print("\n" + "="*50)
    print("SENDING EMAILS TO LEADS")
    print("="*50)
    
    for index, lead in df.iterrows():
        # Extract lead information
        first_name = lead['First_Name']
        company = lead['Company']
        product_interest = lead['Product_Interest']
        email_address = lead['Email_Address']
        
        # Format the email template with lead data
        personalized_body = EMAIL_TEMPLATE.format(
            First_Name=first_name,
            Company=company,
            Product_Interest=product_interest
        )
        
        # Extract subject from the formatted body (first line)
        lines = personalized_body.strip().split('\n')
        subject = lines[0].replace('Subject: ', '')
        body = '\n'.join(lines[1:]).strip()
        
        # Send the email
        print(f"\nSending email to {first_name} at {company}...")
        success = send_email(email_address, subject, body)
        
        if success:
            print(f"✓ Email sent successfully to {email_address}")
        else:
            print(f"✗ Failed to send email to {email_address}")
        
        # Add a small delay between emails to avoid rate limiting
        time.sleep(1)

except FileNotFoundError:
    print("Error: leads.csv not found.")
    exit()