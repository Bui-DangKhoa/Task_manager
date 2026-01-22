from flask import Flask, jsonify
from .config import Config
from .extensions import db, jwt

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    jwt.init_app(app)

    from routes.auth_route import auth_bp
    from routes.task_route import task_bp

    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(task_bp, url_prefix="/api/tasks")

    @app.route("/")
    def index():
        return jsonify({
            "message": "Task Manager API",
            "endpoints": {
                "register": "POST /api/auth/register",
                "login": "POST /api/auth/login",
                "tasks": "GET/POST /api/tasks/"
            }
        })

    with app.app_context():
        db.create_all()

    return app
