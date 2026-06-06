from flask import Flask
from flask_jwt_extended import JWTManager
from flask_bcrypt import Bcrypt
from datetime import timedelta
from flask_sqlalchemy import SQLAlchemy


db=SQLAlchemy()
jwt=JWTManager()
bcrypt=Bcrypt()
def create_app():
    
    app=Flask(__name__)
    
    app.config["SECRET_KEY"]="abc"
    app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///course.db"
    app.config["JWT_ACCESS_TOKEN_EXPIRES"]=timedelta(minutes=15)
    app.config["JWT_REFRESH_TOKEN_EXPIRES"]=timedelta(days=30)
    app.config["JWT_SECRET_KEY"] = "mysecretkey123"
    
    
    db.init_app(app)
    jwt.init_app(app)
    bcrypt.init_app(app)
    
    
    from app.routes import main
    
    app.register_blueprint(main)
    
    with app.app_context():
        db.create_all()   
        
         
    return app