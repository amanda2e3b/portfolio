import os
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mail import Mail, Message
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev_secret")

app.config["MAIL_SERVER"] = "smtp.gmail.com"
app.config["MAIL_PORT"] = 587
app.config["MAIL_USE_TLS"] = True
app.config["MAIL_USERNAME"] = os.environ.get("MAIL_USERNAME")
app.config["MAIL_PASSWORD"] = os.environ.get("MAIL_PASSWORD")
app.config["MAIL_DEFAULT_SENDER"] = os.environ.get("MAIL_DEFAULT_SENDER", app.config["MAIL_USERNAME"])

mail = Mail(app)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/projects")
def projects():
    return render_template("projects.html")

@app.route("/resume")
def resume():
    return render_template("resume.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        message_body = request.form.get("message")

        if not (name and email and message_body):
            flash("Please fill out all fields.", "danger")
            return redirect(url_for("contact"))

        msg = Message(
            subject=f"Portfolio Contact: {name}",
            recipients=[os.environ.get("MAIL_USERNAME")],
            body=f"From: {name}\nEmail: {email}\n\nMessage:\n{message_body}"
        )

        try:
            mail.send(msg)
            flash("✅ Your message has been sent successfully!", "success")
        except Exception as e:
            flash(f"❌ Error sending message: {e}", "danger")

        return redirect(url_for("contact"))

    return render_template("contact.html")


from projects.logistics import logistics_bp
from projects.scheduler import scheduler_bp

app.register_blueprint(logistics_bp)
app.register_blueprint(scheduler_bp)

if __name__ == "__main__":
    app.run(debug=True)

