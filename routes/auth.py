from flask import Blueprint, render_template,request,jsonify,session,redirect,url_for
from werkzeug.security import generate_password_hash, check_password_hash
from database import get_db_connection

auth_bp=Blueprint("auth",__name__)

@auth_bp.route("/")
def home():
    return render_template("register.html")

@auth_bp.route("/register",methods=["GET"])
def register():
    return render_template("register.html")

@auth_bp.route("/login")
def login():
    return render_template("login.html")

@auth_bp.route("/register_user",methods=["POST"])
def register_user():

    data=request.get_json()

    username=data.get("username")
    password=data.get("password")

    hashed_password=generate_password_hash(password)

    connection=get_db_connection()
    cursor=connection.cursor()

    cursor.execute(
        "INSERT INTO users (username,password) VALUES(%s,%s)",
        (username,hashed_password)
    )
    connection.commit()

    return jsonify({
        "success":True,
        "message":"user registered successfully"
    })

@auth_bp.route("/login_user",methods=["POST"])
def login_user():

    data=request.get_json()

    username=data.get("username")
    password=data.get("password")

    connection=get_db_connection()
    cursor=connection.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM users where username=%s",
        (username,)
    )
    user=cursor.fetchone()
    cursor.close()
    connection.close()

    if user and check_password_hash(user["password"],password):

        session["user_id"]=user["id"]

        return jsonify({
            "success":True
        })
    return jsonify({
        "success":False,
        "message":"Invalid username or password"
    })

@auth_bp.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return "please login first"
    return render_template("dashboard.html")

@auth_bp.route("/logout")
def logout():
    session.clear()

    return redirect(url_for("auth.login"))

