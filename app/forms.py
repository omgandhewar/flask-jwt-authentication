from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, EmailField, SubmitField
from wtforms.validators import DataRequired, Email, Length



class Registrationform(FlaskForm):
    name=StringField("username",valodators=[DataRequired()])
    email=EmailField("email",validtaors=[DataRequired()])
    password=PasswordField("password",validators=[DataRequired(),Length(min=6)])
    


class Registrationform(FlaskForm):
    name=StringField("username",valodators=[DataRequired()])
    password=PasswordField("password",validators=[DataRequired(),Length(min=6)])
    
    

