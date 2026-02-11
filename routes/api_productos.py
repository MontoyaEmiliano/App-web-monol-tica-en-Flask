from flask import Blueprint, jsonify, request, session
from services.auth_service import AuthService
from services.productos_service import ProductosService
from functools import wraps

api_productos_bp = Blueprint('api_productos', __name__, url_prefix='/api/productos')

@api_productos_bp.route("/", methods=["GET"])
def listar_productos_api():
    try:
        buscar = request.args.get("buscar", "").strip()
        filtro_activo = request.args.get("filtro_activo", "todos")
        pagina = request.args.get("pagina", 1, type=int)
        por_pagina = request.args.get("por_pagina", 10, type=int)
        
        resultado = ProductosService.listar_productos(buscar, filtro_activo, pagina, por_pagina)
        
        # Convertir productos a diccionarios
        productos_list = []
        for p in resultado["productos"]:
            productos_list.append({
                "id": p["id"],
                "nombre": p["nombre"],
                "precio": p["precio"],
                "stock": p["stock"],
                "categoria": p["categoria"],
                "activo": bool(p["activo"])
            })
        
        return jsonify({
            "success": True,
            "data": {
                "productos": productos_list,
                "pagina": resultado["pagina"],
                "total_paginas": resultado["total_paginas"],
                "total_productos": len(productos_list)
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": "Error al obtener productos",
            "message": str(e)
        }), 500

@api_productos_bp.route("/<int:id>", methods=["GET"])
def obtener_producto_api(id):
    try:
        producto = ProductosService.obtener_producto(id)
        
        if producto is None:
            return jsonify({
                "success": False,
                "error": "Producto no encontrado",
                "message": f"No existe un producto con el ID {id}"
            }), 404
        
        return jsonify({
            "success": True,
            "data": {
                "id": producto["id"],
                "nombre": producto["nombre"],
                "precio": producto["precio"],
                "stock": producto["stock"],
                "categoria": producto["categoria"],
                "activo": bool(producto["activo"])
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": "Error al obtener producto",
            "message": str(e)
        }), 500

@api_productos_bp.route("/", methods=["POST"])
def crear_producto_api():
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                "success": False,
                "error": "Datos inválidos",
                "message": "Debe enviar datos en formato JSON"
            }), 400
        
        nombre = data.get("nombre", "").strip()
        precio = data.get("precio")
        stock = data.get("stock")
        categoria = data.get("categoria", "General").strip()
        activo = data.get("activo", True)
        
        # Convertir activo a formato esperado por el servicio
        activo_str = "on" if activo else "off"
        
        resultado = ProductosService.crear_producto(nombre, precio, stock, categoria, activo_str)
        
        if resultado["success"]:
            return jsonify({
                "success": True,
                "message": "Producto creado exitosamente"
            }), 201
        else:
            return jsonify({
                "success": False,
                "error": "Error de validación",
                "errores": resultado["errores"]
            }), 400
            
    except Exception as e:
        return jsonify({
            "success": False,
            "error": "Error al crear producto",
            "message": str(e)
        }), 500

@api_productos_bp.route("/<int:id>", methods=["PUT"])
def actualizar_producto_api(id):
    try:
        # Verificar que el producto existe
        producto = ProductosService.obtener_producto(id)
        if producto is None:
            return jsonify({
                "success": False,
                "error": "Producto no encontrado",
                "message": f"No existe un producto con el ID {id}"
            }), 404
        
        data = request.get_json()
        
        if not data:
            return jsonify({
                "success": False,
                "error": "Datos inválidos",
                "message": "Debe enviar datos en formato JSON"
            }), 400
        
        nombre = data.get("nombre", "").strip()
        precio = data.get("precio")
        stock = data.get("stock")
        categoria = data.get("categoria", "General").strip()
        activo = data.get("activo", True)
        
        # Convertir activo a formato esperado por el servicio
        activo_str = "on" if activo else "off"
        
        resultado = ProductosService.actualizar_producto(id, nombre, precio, stock, categoria, activo_str)
        
        if resultado["success"]:
            return jsonify({
                "success": True,
                "message": "Producto actualizado exitosamente"
            }), 200
        else:
            return jsonify({
                "success": False,
                "error": "Error de validación",
                "errores": resultado["errores"]
            }), 400
            
    except Exception as e:
        return jsonify({
            "success": False,
            "error": "Error al actualizar producto",
            "message": str(e)
        }), 500

@api_productos_bp.route("/<int:id>", methods=["DELETE"])
def eliminar_producto_api(id):
    try:
        resultado = ProductosService.eliminar_producto(id)
        
        if resultado["success"]:
            return jsonify({
                "success": True,
                "message": "Producto eliminado exitosamente"
            }), 200
        else:
            return jsonify({
                "success": False,
                "error": resultado.get("error", "Error al eliminar"),
                "message": "No se pudo eliminar el producto"
            }), 404
            
    except Exception as e:
        return jsonify({
            "success": False,
            "error": "Error al eliminar producto",
            "message": str(e)
        }), 500

@api_productos_bp.route("/stats", methods=["GET"])
def estadisticas_productos_api():
    try:
        from repositories.productos_repository import ProductosRepository
        
        total_productos = ProductosRepository.contar_productos()
        productos_activos = ProductosRepository.contar_productos(filtro_activo="activo")
        productos_inactivos = ProductosRepository.contar_productos(filtro_activo="inactivo")
        
        return jsonify({
            "success": True,
            "data": {
                "total_productos": total_productos,
                "productos_activos": productos_activos,
                "productos_inactivos": productos_inactivos
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": "Error al obtener estadísticas",
            "message": str(e)
        }), 500