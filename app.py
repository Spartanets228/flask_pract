from flask import Flask, render_template, url_for, request, redirect
from flask_sqlalchemy import SQLAlchemy
import hashlib
from captcha.image import ImageCaptcha

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///first.db'
db = SQLAlchemy(app)

image = ImageCaptcha(width=280, height=90)
data = image.generate('hello17world')
image.write('hello17world','demo.png')

class Users(db.Model):
    id = db.Column(db.Integer,autoincrement=True, primary_key = True)
    username = db.Column(db.String(30), unique=True, nullable = False )
    password = db.Column(db.String(200), nullable = False)
    
    def __repr__(self):
        return super().__repr__()
    
with app.app_context():
    db.create_all()

class Humans(db.Model):
    id = db.Column(db.Integer,autoincrement=True, primary_key = True)
    name = db.Column(db.String(20))


@app.route("/home")
@app.route("/")
def home():
    return render_template('home.html')

@app.route("/register", methods = ['POST', 'GET'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        copy_password = password.encode()
        salt = username.encode()
        user = Users(username = username, password = hashlib.pbkdf2_hmac('sha256', copy_password, salt, 100))
        print(user.password)
        print(len(user.password))
        print(type(username))
        print(type(password))
        try:
            db.session.add(user)
            db.session.commit()
                
            return redirect('/')
        except Exception as e: 
            print(e)
            return redirect('/')
    else:
        return render_template('register.html', a='demo.png')
    

@app.route("/login", methods = ['POST', 'GET'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        use = Users.query.filter_by(username=username).first()
        copy_password = password.encode()
        salt = username.encode()
        if username == use.username and use.password == hashlib.pbkdf2_hmac('sha256',copy_password,salt,100):
            return redirect ('/')
    else:
        return render_template('login.html')

if __name__ == "__main__":
    app.run(debug=True)



