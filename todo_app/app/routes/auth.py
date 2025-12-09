from flask import Flask, request, Blueprint, session, flash, url_for, render_template, redirect

auth_bp = Blueprint('auth', __name__)

USER_CREDENTIALS = {
    'username': 'moiz',
    'password': '150'
}

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        
        if username == USER_CREDENTIALS['username'] and password == USER_CREDENTIALS['password']:
            session["user"] = username
            flash("You are logged in successfully!", "success")
            return render_template("tasks.html")
        else:
            flash("Invalid username or password!", "danger")
            
    return render_template("login.html")


@auth_bp.route("/logout")
def logout():
    session.pop("user", None)
    flash("Logged Out!","info")
    return redirect(url_for("login"))


