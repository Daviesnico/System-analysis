import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect
from dotenv import load_dotenv

db = SQLAlchemy()
csrf = CSRFProtect()

def create_app():
    load_dotenv()
    app = Flask(__name__)
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'change-this-development-secret-before-deployment')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///digital_leap.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {'pool_pre_ping': True}
    db.init_app(app)
    csrf.init_app(app)
    from . import models
    from .routes import bp
    app.register_blueprint(bp)
    with app.app_context():
        db.create_all()
        from .models import User
        from .security import hash_password
        if not User.query.filter_by(email='admin@digital-leap.local').first():
            db.session.add(User(full_name='System Administrator', email='admin@digital-leap.local', password_hash=hash_password('Admin123!'), role='Admin'))
            db.session.commit()
    return app
