from flask import Flask, render_template, request
import smtplib
from email.mime.text import MIMEText
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    message = ""
    if request.method == "POST":
        sender = request.form["sender"]
        password = request.form["password"]
        receiver = request.form["receiver"]
        subject = request.form["subject"]
        html_content = request.form["html"]

        msg = MIMEText(html_content, "html")
        msg["Subject"] = subject
        msg["From"] = sender
        msg["To"] = receiver

        try:
            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(sender, password)
            server.sendmail(sender, receiver, msg.as_string())
            server.quit()
            message = "✅ Email sent successfully!"
        except Exception as e:
            message = f"❌ Error: {str(e)}"

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
