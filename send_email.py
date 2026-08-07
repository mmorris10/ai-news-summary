import smtplib, ssl
from dotenv import load_dotenv
import os

load_dotenv()

def send_email(message):
    host = "smtp.gmail.com"
    port = 465

    username = "mitchellmorris2004@gmail.com"
    password = os.getenv("GMAIL_APP_PASS")

    receiver = "mitchellmorris2004@gmail.com"
    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(username, password)
        server.sendmail(username, receiver, message)
        
if __name__ == "__main__":
    send_email("Hello, how are you?")
