from flask import Flask, render_template, request, redirect
from flask_login import current_user, login_required, login_user, logout_user
from models import User, db, login
 
app = Flask(__name__)
# flask requires this in order to protect session information
app.secret_key = 'shouldbesecret'

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///data.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
# let sqalchemy know about the flask app.
db.init_app(app)

login.init_app(app)
login.login_view = 'login'

# decoration to create the database before the first request.
with app.app_context():
    db.create_all()

# maps url /products to the function products. login required requires credentials  
@app.route('/departments')
@login_required
def departments():
    departments = [
    {'ID':1,'name':'cs'},
    {'ID':2,'name':'ai'}  ]
    return render_template('departments.html',departments = departments)

@app.route('/products') 
@login_required  
def products():
    products = [
    {'ID':1,'name':'snow shovel','sku':'shvl3'},
    {'ID':2,'name':'s3 shovel','sku':'shv4qw3'}  ]


    return render_template("product.html", products=products) 
 
@app.route('/login',methods=["GET","POST"])
def login():
    if current_user.is_authenticated:
        return redirect('/products')
     
    if request.method == 'POST':
        email = request.form['email']
        user = User.query.filter_by(email = email).first()
        if user is not None and user.check_pwd(request.form['password']):
            login_user(user)
            return redirect('/products')
        
        
     
    return render_template('login.html')
 
@app.route('/register',methods=["GET","POST"])
def register():
    if current_user.is_authenticated:
        return redirect('/products')
     
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        if User.query.filter_by(email = email).first():
            return redirect('/register')

        # add the user to the database
        
        user = User(email = email)
        user.set_pwd(password)
        db.session.add(user)
        db.session.commit()
        return redirect('/login')
    return render_template('register.html')
 
 
@app.route('/logout')
def logout():
    logout_user()
    return redirect('/login')

if __name__ == '__main__':
     app.run(debug=True)
