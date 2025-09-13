from flask import Flask, render_template, request, redirect, url_for, session
import random
from blockchain import Blockchain  # Import your Blockchain class

app = Flask(__name__)
app.secret_key = "secret123"

# Initialize a single global Blockchain instance
blockchain = Blockchain()

# ---- USER FLOW ----
@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        user_id = request.form["user_id"]
        otp = str(random.randint(100000, 999999))
        session["otp"] = otp
        session["user_id"] = user_id
        print("DEBUG User OTP:", otp)  # show OTP in terminal
        return redirect(url_for("verify"))
    return render_template("home.html")

@app.route("/verify", methods=["GET", "POST"])
def verify():
    if request.method == "POST":
        entered_otp = request.form["otp"]
        if entered_otp == session.get("otp"):
            return redirect(url_for("dashboard"))
        else:
            return render_template("verify.html", error="Invalid OTP")
    return render_template("verify.html")

@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("home"))
    return render_template("dashboard.html", user=session["user_id"])

@app.route("/vote", methods=["GET", "POST"])
def vote():
    if request.method == "POST":
        voter_id = session.get("user_id")
        candidate = request.form["candidate"]

        # Add vote to blockchain
        if blockchain.add_vote(voter_id, candidate):
            return redirect(url_for("thank_you"))
        else:
            return render_template("vote.html", error="You have already voted!")

    return render_template("vote.html")

@app.route("/thankyou")
def thank_you():
    return render_template("thankyou.html")


# ---- ADMIN FLOW ----
@app.route("/admin_login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        password = request.form["password"]
        if password == "admin123":  # hardcoded admin password
            otp = str(random.randint(100000, 999999))
            session["admin_otp"] = otp
            print("DEBUG Admin OTP:", otp)  # show OTP in terminal
            return redirect(url_for("admin_verify"))
        else:
            return render_template("admin_login.html", error="Invalid password")
    return render_template("admin_login.html")

@app.route("/admin_verify", methods=["GET", "POST"])
def admin_verify():
    if request.method == "POST":
        entered_otp = request.form["otp"]
        if entered_otp == session.get("admin_otp"):
            session["is_admin"] = True
            return redirect(url_for("admin_dashboard"))
        else:
            return render_template("admin_verify.html", error="Invalid OTP")
    return render_template("admin_verify.html")

@app.route("/admin_dashboard")
def admin_dashboard():
    if not session.get("is_admin"):
        return redirect(url_for("admin_login"))

    # Get vote results directly from blockchain
    results = blockchain.count_votes()
    total = sum(results.values())
    return render_template("result.html", votes=results, total_votes=total)


if __name__ == "__main__":
    app.run(debug=True)