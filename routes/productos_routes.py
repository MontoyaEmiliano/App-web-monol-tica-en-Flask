from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from services.auth_service import AuthService
from services.productos_service import ProductosService

productos_bp = Blueprint('productos', __name__, url_prefix='/productos')

def requiere_autenticacion():
    """Decorador para verificar autenticación"""
    if not AuthService.esta_autenticado(session):
        return redirect(url_for("auth.login"))
    return None

@productos_bp.route("/")
def listar():
    redirect_response = requiere_autenticacion()
    if redirect_response:
        return redirect_response
    
    buscar = request.args.get("buscar", "").strip()
    filtro_activo = request.args.get("filtro_activo", "todos")
    pagina = request.args.get("pagina", 1, type=int)
    
    resultado = ProductosService.listar_productos(buscar, filtro_activo, pagina)
    
    return render_template("productos.html", **resultado)

@productos_bp.route("/nuevo", methods=["GET", "POST"])
def crear():
    redirect_response = requiere_autenticacion()
    if redirect_response:
        return redirect_response

    if request.method == "POST":
        nombre = request.form["nombre"].strip()
        precio = request.form["precio"]
        stock = request.form["stock"]
        categoria = request.form["categoria"].strip()
        activo = request.form.get("activo")

        resultado = ProductosService.crear_producto(nombre, precio, stock, categoria, activo)
        
        if resultado["success"]:
            flash("Producto creado con éxito")
            return redirect(url_for("productos.listar"))
        else:
            for error in resultado.get("errores", []):
                flash(error)
            return redirect(url_for("productos.crear"))

    return render_template("producto_form.html", producto=None)

@productos_bp.route("/<int:id>/editar", methods=["GET", "POST"])
def editar(id):
    redirect_response = requiere_autenticacion()
    if redirect_response:
        return redirect_response
    
    producto = ProductosService.obtener_producto(id)
    
    if producto is None:
        flash("El producto no existe")
        return redirect(url_for("productos.listar"))

    if request.method == "POST":
        nombre = request.form["nombre"].strip()
        precio = request.form["precio"]
        stock = request.form["stock"]
        categoria = request.form["categoria"].strip()
        activo = request.form.get("activo")

        resultado = ProductosService.actualizar_producto(id, nombre, precio, stock, categoria, activo)
        
        if resultado["success"]:
            flash("Producto editado con éxito")
            return redirect(url_for("productos.listar"))
        else:
            for error in resultado.get("errores", []):
                flash(error)
            return redirect(url_for("productos.editar", id=id))
    
    return render_template("producto_form.html", producto=producto)

@productos_bp.route("/<int:id>/eliminar")
def eliminar(id):
    redirect_response = requiere_autenticacion()
    if redirect_response:
        return redirect_response
    
    resultado = ProductosService.eliminar_producto(id)
    
    if resultado["success"]:
        flash("Producto eliminado con éxito")
    else:
        flash(resultado.get("error", "Error al eliminar"))
    
    return redirect(url_for("productos.listar"))