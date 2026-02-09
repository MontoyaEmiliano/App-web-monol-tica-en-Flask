from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from services.auth_service import AuthService

auth_bp = Blueprint('auth', __name__)

@auth_bp.route("/")
def index():
    return render_template("login.html")

@auth_bp.route("/menu")
def index_menu():
    if not AuthService.esta_autenticado(session):
        return redirect(url_for("auth.login"))
    return render_template("index.html")

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        usuario = request.form.get("usuario", "").strip()
        password = request.form.get("password", "").strip()

        if AuthService.validar_credenciales(usuario, password):
            session["user"] = usuario
            return redirect(url_for("auth.index_menu"))
        else:
            flash("Usuario o contraseña incorrectos")
            return redirect(url_for("auth.login"))

    return render_template("login.html")

@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("Sesión cerrada")
    return redirect(url_for("auth.login"))