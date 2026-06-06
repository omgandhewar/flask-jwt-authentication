from app import db
from flask_login import UserMixin

class user(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    username=db.Column(db.String(200),nullable=False)
    email=db.Column(db.String(200),nullable=True)
    password=db.Column(db.Text,nullable=False)
    
    
class token(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    jwt=db.Column(db.String(200),nullable=False)