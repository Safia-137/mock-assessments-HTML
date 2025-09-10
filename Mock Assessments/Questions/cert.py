import pandas as pd
from pathlib import Path
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from PIL import Image, ImageDraw, ImageFont
import os

def create_certificate(template_path, name, output_path):
    """
    Creates a certificate for a given name using the template
    """
    # Open the template
    img = Image.open(template_path)
    
    # Create a drawing object
    draw = ImageDraw.Draw(img)
    
    # Load a font (you'll need to specify the path to your font file)
    # For Windows, you might use: "C:\\Windows\\Fonts\\arial.ttf"
    font = ImageFont.truetype("cambriab.ttf", 80)  
    
    # Get the size of the template
    w, h = img.size
    
    # Get the size of the text
    text_width = draw.textlength(name, font=font)
    
    # Calculate position (centered)
    x = (w - text_width) / 2
    y = h / 2 + 25  # Adjust this value based on where you want the name
    
    # Add the name to the certificate
    draw.text((x, y), name, font=font, fill="black")
    
    # Save the certificate
    img.save(output_path)

def send_email(sender_email, sender_password, recipient_email, subject, body, attachment_path):
    """
    Sends an email with attachment
    """
    # Create the email message
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = recipient_email
    msg['Subject'] = subject
    
    # Add body to email
    msg.attach(MIMEText(body, 'plain'))
    
    # Add attachment
    with open(attachment_path, 'rb') as f:
        attachment = MIMEApplication(f.read(), _subtype='pdf')
        attachment.add_header('Content-Disposition', 'attachment', filename=os.path.basename(attachment_path))
        msg.attach(attachment)
    
    # Send the email
    with smtplib.SMTP('smtp.gmail.com', 587) as server:
        server.starttls()
        server.login(sender_email, sender_password)
        server.send_message(msg)

def main():
    # Configuration
    template_path = 'certificate_template.png'  # Your Canva certificate
    output_directory = 'certificates'
    sender_email = 'numberfinding50@gmail.com'
    sender_password = 'sdjw hbrv bbdx pueh'  # Use App Password for Gmail
    
    # Create output directory if it doesn't exist
    Path(output_directory).mkdir(exist_ok=True)
    
    # Read the Excel file with names and emails
    df = pd.read_excel('recipients.xlsx')
    
    # Process each recipient
    for index, row in df.iterrows():
        name = row['Name']
        email = row['Email']
        
        # Create certificate
        certificate_path = f"{output_directory}/{name}_certificate.pdf"
        create_certificate(template_path, name, certificate_path)
        
        # Email content
        subject = "STP Certificate"
        body = f"""Dear {name},

Please find your certificate attached.

Best regards,
PDACEK"""
        
        # Send email
        try:
            send_email(sender_email, sender_password, email, subject, body, certificate_path)
            print(f"Successfully sent certificate to {name} at {email}")
        except Exception as e:
            print(f"Failed to send to {name} at {email}: {str(e)}")

if __name__ == "__main__":
    main()
