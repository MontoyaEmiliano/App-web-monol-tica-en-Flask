from flask import Flask
from routes.auth_routes import auth_bp
from routes.productos_routes import productos_bp
from routes.api_productos import api_productos_bp

app = Flask(__name__)
app.secret_key = "appmono"

# Registrar blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(productos_bp)
app.register_blueprint(api_productos_bp)  

if __name__ == "__main__":
    app.run(debug=True)