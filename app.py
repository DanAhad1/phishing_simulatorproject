from flask import Flask, render_template, request
import csv
import os
import smtplib
from email.mime.text import MIMEText

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html") 

@app.route("/landing")
def landing():
    return render_template("landing.html")

@app.route("/submit", methods=["POST"])
def submit():
    email = request.form.get("email")
    password = request.form.get("password")

    # save capture to csv 
    file_exist = os.path.isfile("captures.csv")
    with open("captures.csv", mode="a", newline="") as file:
        writer = csv.writer(file)
        if not file_exist:
            writer.writerow(["Email", "Password"])  # Write header if new file
        writer.writerow([email, password])

    return "Thank you! This was just a training exercise."

@app.route("/report")
def report():
    data = []
    if os.path.isfile("captures.csv"):
        with open("captures.csv", newline="") as file:
            reader = csv.reader(file)
            next(reader, None)  # Skip header row
            data = list(reader)
    return render_template("report.html", data=data)

def send_phishing_email(to_email):
    # ⚠️ Use a test Gmail account
    sender_email = "your_test_danielcyberwarden@gmail.com"
    sender_password = "ndindinjoro"  # App password from Google

    subject = "Urgent: Verify Your Account"
    body = """
    Hello,

    Please verify your account immediately by clicking the link below:

    http://127.0.0.1:5000/landing

    Thank you,
    Security Team
    """

    msg = MIMEText(body)
    msg["From"] = sender_email
    msg["To"] = to_email
    msg["Subject"] = subject

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, sender_password)
            server.send_message(msg)
            print(f"[+] Email sent to {to_email}")
    except Exception as e:
        print(f"[!] Error: {e}")

@app.route("/send/<email>")
def send_email(email):
    send_phishing_email(email)
    return f"Phishing test email sent to {email}"

# -------------------------
# Run Flask
# -------------------------

if __name__ == "__main__":
    app.run(debug=True)
