from repositories.productos_repository import ProductosRepository

class ProductosService:
    
    @staticmethod
    def listar_productos(buscar="", filtro_activo="todos", pagina=1, por_pagina=5):
        """Obtiene productos paginados con filtros"""
        offset = (pagina - 1) * por_pagina
        
        productos = ProductosRepository.obtener_todos(
            buscar=buscar,
            filtro_activo=filtro_activo,
            limit=por_pagina,
            offset=offset
        )
        
        total_productos = ProductosRepository.contar_productos(buscar, filtro_activo)
        total_paginas = (total_productos + por_pagina - 1) // por_pagina
        
        return {
            "productos": productos,
            "pagina": pagina,
            "total_paginas": total_paginas,
            "buscar": buscar,
            "filtro_activo": filtro_activo
        }
    
    @staticmethod
    def obtener_producto(id):
        """Obtiene un producto por ID"""
        return ProductosRepository.obtener_por_id(id)
    
    @staticmethod
    def crear_producto(nombre, precio, stock, categoria, activo):
        """Crea un nuevo producto con validaciones"""
        # Validaciones
        errores = ProductosService._validar_producto(nombre, precio, stock)
        if errores:
            return {"success": False, "errores": errores}
        
        try:
            precio_float = float(precio)
            stock_int = int(stock)
            activo_bool = 1 if activo == "on" else 0
            
            ProductosRepository.crear(nombre, precio_float, stock_int, categoria, activo_bool)
            return {"success": True}
        except Exception as e:
            return {"success": False, "errores": [str(e)]}
    
    @staticmethod
    def actualizar_producto(id, nombre, precio, stock, categoria, activo):
        """Actualiza un producto existente"""
        # Validaciones
        errores = ProductosService._validar_producto(nombre, precio, stock)
        if errores:
            return {"success": False, "errores": errores}
        
        try:
            precio_float = float(precio)
            stock_int = int(stock)
            activo_bool = 1 if activo == "on" else 0
            
            ProductosRepository.actualizar(id, nombre, precio_float, stock_int, categoria, activo_bool)
            return {"success": True}
        except Exception as e:
            return {"success": False, "errores": [str(e)]}
    
    @staticmethod
    def eliminar_producto(id):
        """Elimina un producto"""
        producto = ProductosRepository.obtener_por_id(id)
        if producto is None:
            return {"success": False, "error": "El producto no existe"}
        
        ProductosRepository.eliminar(id)
        return {"success": True}
    
    @staticmethod
    def _validar_producto(nombre, precio, stock):
        """Valida los datos del producto"""
        errores = []
        
        if not nombre or nombre.strip() == "":
            errores.append("El nombre no puede estar vacío")
        
        try:
            precio_float = float(precio)
            if precio_float < 0:
                errores.append("El precio debe ser mayor o igual a cero")
        except ValueError:
            errores.append("El precio debe ser un número válido")
        
        try:
            stock_int = int(stock)
            if stock_int < 0:
                errores.append("El stock debe ser mayor o igual a cero")
        except ValueError:
            errores.append("El stock debe ser un número entero válido")
        
        return errores