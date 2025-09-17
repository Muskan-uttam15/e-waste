from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_bcrypt import Bcrypt
from flask_cors import CORS
from app.config import Config
import os

db = SQLAlchemy()
jwt = JWTManager()
bcrypt = Bcrypt()

def create_app():
    app = Flask(__name__, template_folder='../../frontend/templates', static_folder='../../frontend/static')
    app.config.from_object(Config)
    
    # Initialize extensions
    db.init_app(app)
    jwt.init_app(app)
    bcrypt.init_app(app)
    CORS(app)
    
    # Register blueprints
    from app.routes.auth import auth_bp
    from app.routes.main import main_bp
    from app.routes.ewaste import ewaste_bp
    from app.routes.scanner import scanner_bp
    from app.routes.community import community_bp
    from app.routes.analytics import analytics_bp
    from app.routes.feedback import feedback_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(main_bp)
    app.register_blueprint(ewaste_bp, url_prefix='/api/ewaste')
    app.register_blueprint(scanner_bp, url_prefix='/api/scanner')
    app.register_blueprint(community_bp, url_prefix='/api/community')
    app.register_blueprint(analytics_bp, url_prefix='/api/analytics')
    app.register_blueprint(feedback_bp, url_prefix='/api/feedback')
    
    # Create tables
    with app.app_context():
        # Ensure upload directory exists
        upload_dir = app.config.get('UPLOAD_FOLDER')
        try:
            if upload_dir and not os.path.exists(upload_dir):
                os.makedirs(upload_dir, exist_ok=True)
        except Exception:
            pass

        # Import models to ensure SQLAlchemy registers all tables
        from app.models import user as _user  # noqa: F401
        from app.models import ewaste as _ewaste  # noqa: F401
        from app.models import scanner as _scanner  # noqa: F401
        from app.models import community as _community  # noqa: F401
        from app.models import feedback as _feedback  # noqa: F401
        db.create_all()
    
    return app
