from flask import Flask, flash, url_for ,  redirect  , render_template ,request ,session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import re

app = Flask(__name__)
app.secret_key = "super-secret-key"

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)

class Task(db.Model):
    id= db.Column(db.Integer, primary_key=True)
    task = db.Column(db.String(200),nullable=False)
    description = db.Column(db.String(200),nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email)

def is_strong_password(password):
    return (
        len(password) >= 8 and
        re.search(r"[A-Z]", password) and
        re.search(r"[a-z]", password) and
        re.search(r"[0-9]", password)
    )
    
@app.route('/signup',methods=['GET','POST'])
def signup():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        if not is_valid_email(email):
            flash("Invalid email address")
            return redirect(url_for("login"))
        
        if not is_strong_password(password):
            flash("Password must contain uppercase, lowercase, number and be 8+ characters")
            return redirect(url_for("signup"))
        
        if User.query.filter_by(email=email).first():
            flash("Email already exists")
            return redirect(url_for("signup"))
        
        hashed_password = generate_password_hash(password)
        user = User(username=username, email=email, password=hashed_password)
        
        db.session.add(user)
        db.session.commit()

        flash("Signup successful. Please login.")
        return redirect(url_for("login"))
    return render_template('auth/signup.html')
  
@app.route('/login',methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = User.query.filter_by(email=email).first()   
        if not user or not check_password_hash(user.password, password):
            flash("Invalid email or password")
            return redirect(url_for("login")) 
        
        session['user_id'] = user.id
        session['username'] = user.username
        
        return redirect(url_for("index"))
    
    return render_template('auth/login.html')
 
@app.route('/logout',methods=['GET','POST'])
def logout():
    session.pop('user_id', None)
    session.pop('username', None)
    return redirect(url_for('login'))          
                      
@app.route('/delete/<int:task_id>',methods=['GET','POST'])
def delete_task(task_id):
    if 'user_id' not in session:
          return redirect(url_for('login'))
    task = db.session.get(Task, task_id)
    if task and task.user_id == session['user_id']:
        db.session.delete(task)
        db.session.commit()
        flash("Task deleted successfully")
        return redirect(url_for("index"))
    else:
        flash("Task not found or unauthorized")
    return redirect(url_for("index"))

@app.route('/update/<int:task_id>',methods=['GET','POST'])
def edit_task(task_id):
    if 'user_id' not in session:
          return redirect(url_for('login'))
    task = db.session.get(Task, task_id)
    if not task or task.user_id != session['user_id']:
        flash("Task not found or unauthorized")
        return redirect(url_for("index"))
    if request.method == 'POST':
        task.task = request.form.get('task')
        task.description = request.form.get('description')
        db.session.commit()
        flash("Task updated successfully")
        return redirect(url_for("index"))
    return render_template('edit.html', task=task)    

                      
@app.route('/',methods=['GET','POST'])
def index():
    if 'user_id' not in session:
          return redirect(url_for('login'))
    user = db.session.get(User, session['user_id'])
    if request.method == "POST":
        task_name = request.form.get('task')
        description = request.form.get('description')
        task = Task(task=task_name, description=description, user_id=user.id)
        db.session.add(task)
        db.session.commit()
        flash("Task added successfully")
        return redirect(url_for("index"))
    tasks = Task.query.filter_by(user_id=user.id).all()
    return render_template('index.html', tasks=tasks, username=user.username)   

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        print("User & Task tables created")
    app.run(debug=True)