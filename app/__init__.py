from flask import Flask
from .exceptions import register_error_handlers
from app.config import Config, init_db
from .module_register import Module_register
from flask_cors import CORS

def Create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    CORS(app, resources={r"/api/*": {"origins": Config.CORS_ORIGIN, "methods": ["GET","PATCH", "POST", "PUT", "DELETE"]}})

    register_error_handlers(app)

    init_db(app)

    Module_register(app)

    return app
