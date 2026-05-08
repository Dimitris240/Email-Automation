import pandas as pd
import smtplib
from email.message import EmailMessage

EMAIL_ADDRESS = "your_email@gmail.com"
EMAIL_PASSWORD = "your_app_password"

df = pd.read_excel("contacts.xlsx")

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
    smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

    for index, row in df.iterrows():
        name = row["name"]
        email = row["email"]

        msg = EmailMessage()
        msg["Subject"] = "Automated Email"
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = email

        msg.set_content(f"""
Hello {name},

This email was sent automatically from Python 😎

Have a great day!
""")

        smtp.send_message(msg)
        print("Sent to", name)