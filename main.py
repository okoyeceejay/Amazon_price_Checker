from dotenv import load_dotenv
from bs4 import BeautifulSoup
from pprint import pprint
from email.mime.text import MIMEText
import requests
import smtplib
import os
load_dotenv()

URL = "https://www.amazon.com/dp/B075CYMYK6?ref_=cm_sw_r_cp_ud_ct_FM9M699VKHTT47YD50Q6&th=1"
header =  {
"Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
"Accept-Encoding": "gzip, deflate, br, zstd",
"Accept-Language": "en-US,en;q=0.9",

"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
}

# This gets the data from the webpage
response = requests.get(URL, headers=header)
webpage = response.text

soup = BeautifulSoup(webpage, "html.parser")
price_whole = soup.find(name="span", class_="a-price-whole")
price_fraction = soup.find(name="span", class_="a-price-fraction")
product = soup.find(name="span", id= "productTitle")
price_w = price_whole.getText()
price_f = price_fraction.getText()
product_description = product.getText()

price = float(f"{price_w}{price_f}")

# This sends an email to the specified reciever

subject = "Amazon Price Alert!"
body = f"""{product_description} is now ${price}
Link: {URL}"""
receiver_email = "okoyeceejay2@gmail.com"
sender_email = os.getenv("EMAIL_ADDRESS")
password = os.getenv("EMAIL_PASSWORD")

msg = MIMEText(body, "plain")
msg["Subject"] = subject
msg["From"] = sender_email
msg["To"] = receiver_email

# Send the email (Gmail example)
if price < 100.00:
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()  # Secure the connection
        server.login(sender_email, password)
        server.sendmail(sender_email, receiver_email, msg.as_string())
    print("✅ Email sent successfully")