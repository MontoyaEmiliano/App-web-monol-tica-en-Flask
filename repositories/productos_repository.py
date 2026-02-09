from db import get_db

class ProductosRepository:
    
    @staticmethod
    def obtener_todos(buscar="", filtro_activo="todos", limit=None, offset=0):
        """Obtiene productos con filtros opcionales"""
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
        
        if limit:
            query += " LIMIT ? OFFSET ?"
            params.extend([limit, offset])
        
        productos = conn.execute(query, params).fetchall()
        conn.close()
        return productos
    
    @staticmethod
    def contar_productos(buscar="", filtro_activo="todos"):
        """Cuenta el total de productos con filtros"""
        conn = get_db()
        query = "SELECT COUNT(*) FROM productos WHERE 1=1"
        params = []
        
        if buscar:
            query += " AND nombre LIKE ?"
            params.append(f"%{buscar}%")
        
        if filtro_activo == "activo":
            query += " AND activo = 1"
        elif filtro_activo == "inactivo":
            query += " AND activo = 0"
        
        total = conn.execute(query, params).fetchone()[0]
        conn.close()
        return total
    
    @staticmethod
    def obtener_por_id(id):
        """Obtiene un producto por su ID"""
        conn = get_db()
        producto = conn.execute("SELECT * FROM productos WHERE id = ?", (id,)).fetchone()
        conn.close()
        return producto
    
    @staticmethod
    def crear(nombre, precio, stock, categoria, activo):
        """Crea un nuevo producto"""
        conn = get_db()
        conn.execute(
            "INSERT INTO productos (nombre, precio, stock, categoria, activo) VALUES (?, ?, ?, ?, ?)",
            (nombre, precio, stock, categoria, activo)
        )
        conn.commit()
        conn.close()
    
    @staticmethod
    def actualizar(id, nombre, precio, stock, categoria, activo):
        """Actualiza un producto existente"""
        conn = get_db()
        conn.execute(
            "UPDATE productos SET nombre = ?, precio = ?, stock = ?, categoria = ?, activo = ? WHERE id = ?",
            (nombre, precio, stock, categoria, activo, id)
        )
        conn.commit()
        conn.close()
    
    @staticmethod
    def eliminar(id):
        """Elimina un producto"""
        conn = get_db()
        conn.execute("DELETE FROM productos WHERE id = ?", (id,))
        conn.commit()
        conn.close()