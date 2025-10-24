import requests
import time
import smtplib
import schedule
from html.parser import HTMLParser

# Email ID for notification
receiver_email_id = "your_email@example.com"  # Replace with the email you want to notify

# Function to check product availability
def check_availability(url):
    headers = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/42.0.2311.90 Safari/537.36'}
    
    try:
        # Send HTTP request to Amazon
        page = requests.get(url, headers=headers)
        page.raise_for_status()  # Check for request errors (404, 500, etc.)
        
        # Using HTMLParser to parse the page content
        page_content = page.text
        availability_marker = 'id="availability"'
        start_pos = page_content.find(availability_marker)
        
        if start_pos != -1:
            # Extract the availability section
            end_pos = page_content.find('</div>', start_pos)
            availability_section = page_content[start_pos:end_pos]
            
            # Check for availability phrases
            if 'Only 1 left in stock.' in availability_section:
                return 'Only 1 left in stock.'
            elif 'Only 2 left in stock.' in availability_section:
                return 'Only 2 left in stock.'
            elif 'In stock.' in availability_section:
                return 'In stock.'
            else:
                return 'Not available'
        else:
            return 'Availability section not found'
    
    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL: {e}")
        return None

# Function to send email notification
def send_email(availability, product):
    GMAIL_USERNAME = "your_email@gmail.com"  # Replace with your Gmail address
    GMAIL_PASSWORD = "your_password"  # Replace with your Gmail password (use app password if 2FA is enabled)
    recipient = receiver_email_id
    body_of_email = availability
    email_subject = f"Product Availability Alert: {product}"
    
    try:
        # Create SMTP session
        with smtplib.SMTP('smtp.gmail.com', 587) as s:
            s.starttls()  # Start TLS for security
            s.login(GMAIL_USERNAME, GMAIL_PASSWORD)
            
            # Message to be sent
            headers = "\r\n".join([
                f"From: {GMAIL_USERNAME}",
                f"Subject: {email_subject}",
                f"To: {recipient}",
                "MIME-Version: 1.0",
                "Content-Type: text/html"
            ])
            content = headers + "\r\n\r\n" + body_of_email
            s.sendmail(GMAIL_USERNAME, recipient, content)
            print(f"Email sent to {recipient}")
    except Exception as e:
        print(f"Error sending email: {e}")

# Function to read the product ASIN and construct the URL
def read_asin():
    asin = 'B0C5SVMMMR'  # Replace with the desired ASIN (Amazon product ID)
    url = f"https://www.amazon.in/dp/{asin}"
    print(f"Processing URL: {url}")
    
    availability_status = check_availability(url)
    
    # List of phrases to look for product availability
    availability_phrases = ['Only 1 left in stock.', 'Only 2 left in stock.', 'In stock.']
    
    print(f"Availability Status: {availability_status}")
    
    # If product is available (matches any of the phrases), send an email
    if availability_status in availability_phrases:
        send_email(availability_status, asin)

# Function to schedule tracking job
def job():
    print("Tracking product availability...")
    read_asin()

# Schedule the job to run every 1 minute
schedule.every(1).minutes.do(job)

# Main loop to keep the script running
while True:
    schedule.run_pending()
    time.sleep(1)  # Wait for a second before checking again
