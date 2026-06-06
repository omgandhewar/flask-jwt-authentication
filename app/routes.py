from flask import Flask, request, session, render_template, redirect, url_for, jsonify, Blueprint
from flask_bcrypt import generate_password_hash, check_password_hash
from app import bcrypt
from flask_jwt_extended import create_access_token, set_access_cookies, get_jwt, create_refresh_token, get_jwt_identity, jwt_required
from app import db, jwt
from app.forms import Registrationform
from app.models import user, token


main=Blueprint("main",__name__)

@main.route("/home")
def home():
   return render_template("home.html")

@main.route("/signup",methods=["GET","POST"])
def singup():
   data=request.get_json()
   
   username=data.get("username")
   email=data.get("email")
   password=data.get("password")
   
   userdata=user.query.filter_by(username=username).first()
   
   if userdata:
      return{
         "message": "user already exists"
      }
      
   hashed_password=generate_password_hash(password)
      
   userdata=user(
      username=username,
      email=email,
      password=hashed_password
   )
   
   db.session.add(userdata)
   db.session.commit()
   
   
   return{
      "message":"data successfully store"
   }
   

@main.route("/login",methods=["GET","POST"])
def login():
    
    data=request.get_json()
    
    username=data.get("username")
    password=data.get("password")
    
    if not username or not password:
      return{
          "message":"usseranme nad password are required"
       }
    
    user_obj=user.query.filter_by(username=username).first()
    
    if not user_obj:
        return{
          "message":"Invalid username"
       }
        
    if not bcrypt.check_password_hash(user_obj.password, password):
       return{
          "message":"Invalid password"
       }
       
       
    token=create_access_token(identity=username)
    refreshtoken=create_refresh_token(identity=username)
       
    return jsonify({
       "messages":"login successfully",
       "token":token,
       "refreshtoken":refreshtoken
    })
    
    
@main.route("/dashboard")
@jwt_required()
def dashboard():
   
   current_user=get_jwt_identity()
   
   return{
      "message":f"welcome {current_user}"
   }
   
   
@main.route("/logout",methods=["POST"])
@jwt_required(refresh=True)
def logout():
   
   jti=get_jwt()["jti"]
   
   userdata=token(
      jwt=jti
   )
   
   db.session.add(userdata)
   db.session.commit()
   
   return{
      "message":"logout successfully"
   }
   
   
@main.route("/refresh",methods=["POST"])
@jwt_required(refresh=True)
def refresh():
   current_user=get_jwt_identity()
   
   new_access_token=create_access_token(identity=current_user)
   
   return{
      "new_access_token":new_access_token
   }
   

@main.route("/checktoken")
@jwt.token_in_blocklist_loader
def check_in_blocklist_token(jwt_header, jwt_payload):
   jti=jwt_payload["jti"]
   
   return token.query.filter_by(jwt=jti).first() is not None
   



   
    
        
    


