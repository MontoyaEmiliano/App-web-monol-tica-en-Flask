from flask import Flask, render_template, request, redirect, url_for, session, flash
from db import get_db
app = Flask(__name__)
app.secret_key = "appmono"  

USUARIO = "admin"
CONTRASENA = "1234"

def redirect_login():
    if "user" not in session:
        return False
    return True

@app.route("/")
def index():
    return render_template("login.html")

@app.route("/menu")
def index_menu():
    if not redirect_login():
        return redirect(url_for("login"))
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        usuario = request.form.get("usuario", "").strip()
        password = request.form.get("password", "").strip()

        if usuario == USUARIO and password == CONTRASENA:
            session["user"] = usuario
            return redirect(url_for("index_menu"))
        else:
            flash("Usuario o contraseña incorrectos")
            return redirect(url_for("login"))

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    flash("Sesión cerrada")
    return redirect(url_for("login"))

@app.route("/productos")
def listar_productos():
    if not redirect_login():
        return redirect(url_for("login"))
    buscar = request.args.get("buscar", "").strip()
    filtro_activo = request.args.get("filtro_activo", "todos")
    pagina = request.args.get("pagina", 1, type=int)
    por_pagina = 5
    offset = (pagina - 1) * por_pagina
    conn = get_db()
    query = "SELECT * FROM productos WHERE 1=1"
    params = []
    if buscar:
        query += " AND nombre LIKE ?"
        params.append(f"%{buscar}%")
    if filtro_activo == "activo":
        query += " AND activo = 1"
    elif filtro_activo == "inactivo":
        query += " AND activo = 0"
    count_query = "SELECT COUNT(*) FROM productos WHERE 1=1"
    count_params = []
    if buscar:
        count_query += " AND nombre LIKE ?"
        count_params.append(f"%{buscar}%")
    if filtro_activo == "activo":
        count_query += " AND activo = 1"
    elif filtro_activo == "inactivo":
        count_query += " AND activo = 0"
    total_productos = conn.execute(count_query, count_params).fetchone()[0]
    total_paginas = (total_productos + por_pagina - 1) // por_pagina
    query += " LIMIT ? OFFSET ?"
    params.extend([por_pagina, offset])
    productos = conn.execute(query, params).fetchall()
    conn.close()

    return render_template(
        "productos.html", 
        productos=productos,
        pagina=pagina,
        total_paginas=total_paginas,
        buscar=buscar,
        filtro_activo=filtro_activo
    )


@app.route("/productos/nuevo", methods=["GET", "POST"])
def crear_producto():
    if not redirect_login():
        return redirect(url_for("login"))

    if request.method == "POST":
        nombre = request.form["nombre"].strip()
        precio = request.form["precio"]
        stock = request.form["stock"]
        categoria = request.form["categoria"].strip()
        activo = request.form.get("activo")

        try:
            precio = float(precio)
            stock = int(stock)
            if precio < 0 or stock < 0:
                flash("Precio y stock deben ser mayores a cero")
                return redirect(url_for("crear_producto"))
        except:
            flash("Precio debe ser número y stock entero")
            return redirect(url_for("crear_producto"))
        activo = 1 if activo == "on" else 0
        conn = get_db()
        conn.execute(
            "INSERT INTO productos (nombre, precio, stock, categoria, activo) VALUES (?, ?, ?, ?, ?)",
            (nombre, precio, stock, categoria, activo),
        )
        conn.commit()
        conn.close()

        return redirect(url_for("listar_productos"))

    return render_template("producto_form.html", producto=None)

@app.route("/productos/<int:id>/editar", methods=["GET", "POST"])
def editar_producto(id):
    if not redirect_login():
        return redirect(url_for("login"))
    
    conn = get_db()
    producto = conn.execute("SELECT * FROM productos WHERE id = ?", (id,)).fetchone()

    if producto is None:
        conn.close()
        flash("El producto no existe")
        return redirect(url_for("listar_productos"))

    if request.method == "POST":
        nombre = request.form["nombre"].strip()
        precio = request.form["precio"]
        stock = request.form["stock"]
        categoria = request.form["categoria"].strip()
        activo = request.form.get("activo")

        try:
            precio = float(precio)
            stock = int(stock)
            if precio < 0 or stock < 0:
                flash("Precio y stock deben ser mayores a cero")
                return redirect(url_for("editar_producto", id=id))
        except:
            flash("Precio debe ser número y stock entero")
            return redirect(url_for("editar_producto", id=id))
        
        if nombre == "":
            flash("El nombre no puede estar vacío")
            return redirect(url_for("editar_producto", id=id))
        
        activo = 1 if activo == "on" else 0

        conn.execute(
            "UPDATE productos SET nombre = ?, precio = ?, stock = ?, categoria = ?, activo = ? WHERE id = ?",
            (nombre, precio, stock, categoria, activo, id),
        )
        
        conn.commit()
        conn.close()
        flash("Producto editado con éxito")
        return redirect(url_for("listar_productos"))
    
    conn.close()
    return render_template("producto_form.html", producto=producto)

@app.route("/productos/<int:id>/eliminar")
def eliminar_producto(id):
    if not redirect_login():
        return redirect(url_for("login"))
    
    conn = get_db()
    producto = conn.execute("SELECT * FROM productos WHERE id = ?", (id,)).fetchone()

    if producto is None:
        conn.close()
        flash("El producto no existe")
        return redirect(url_for("listar_productos"))

    conn.execute("DELETE FROM productos WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    
    flash("Producto eliminado con éxito")
    return redirect(url_for("listar_productos"))


if __name__ == "__main__":
    app.run(debug=True)