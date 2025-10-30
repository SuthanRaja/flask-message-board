from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from flask_wtf import FlaskForm
from flask_admin import Admin, AdminIndexView
from flask_admin.contrib.sqla import ModelView
from wtforms import StringField, TextAreaField, SelectField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Length
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///message_board.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Models
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)
    messages = db.relationship('Message', backref='author', lazy=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(10), default='draft')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    history = db.relationship('MessageHistory', backref='message', lazy=True, cascade='all, delete-orphan')

class MessageHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    message_id = db.Column(db.Integer, db.ForeignKey('message.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(10), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

# Forms
class MessageForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired(), Length(max=200)])
    content = TextAreaField('Content', validators=[DataRequired()])
    status = SelectField('Status', choices=[('draft', 'Draft'), ('published', 'Published')])
    submit = SubmitField('Save')

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Admin Views
class SecureModelView(ModelView):
    def is_accessible(self):
        return current_user.is_authenticated and current_user.is_admin
    
    def inaccessible_callback(self, name, **kwargs):
        return redirect(url_for('login'))

class SecureAdminIndexView(AdminIndexView):
    def is_accessible(self):
        return current_user.is_authenticated and current_user.is_admin
    
    def inaccessible_callback(self, name, **kwargs):
        return redirect(url_for('login'))

admin = Admin(app, index_view=SecureAdminIndexView())
admin.add_view(SecureModelView(User, db.session))
admin.add_view(SecureModelView(Message, db.session))
admin.add_view(SecureModelView(MessageHistory, db.session))

# Routes
@app.route('/')
def home():
    messages = Message.query.filter_by(status='published').order_by(Message.created_at.desc()).all()
    return render_template('home.html', messages=messages)

@app.route('/message/<int:id>')
def message_detail(id):
    message = Message.query.get_or_404(id)
    return render_template('message_detail.html', message=message)

@app.route('/create', methods=['GET', 'POST'])
@login_required
def create_message():
    form = MessageForm()
    if form.validate_on_submit():
        message = Message(
            title=form.title.data,
            content=form.content.data,
            status=form.status.data,
            user_id=current_user.id
        )
        db.session.add(message)
        db.session.commit()
        
        # Save to history
        history = MessageHistory(
            message_id=message.id,
            title=message.title,
            content=message.content,
            status=message.status,
            user_id=current_user.id
        )
        db.session.add(history)
        db.session.commit()
        
        flash('Message created successfully!', 'success')
        return redirect(url_for('message_detail', id=message.id))
    return render_template('message_form.html', form=form, title='Create Message')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_message(id):
    message = Message.query.get_or_404(id)
    if message.user_id != current_user.id:
        flash('You can only edit your own messages.', 'error')
        return redirect(url_for('home'))
    
    form = MessageForm(obj=message)
    if form.validate_on_submit():
        # Save current state to history before updating
        history = MessageHistory(
            message_id=message.id,
            title=message.title,
            content=message.content,
            status=message.status,
            user_id=current_user.id
        )
        db.session.add(history)
        
        # Update message
        message.title = form.title.data
        message.content = form.content.data
        message.status = form.status.data
        message.updated_at = datetime.utcnow()
        
        db.session.commit()
        flash('Message updated successfully!', 'success')
        return redirect(url_for('message_detail', id=message.id))
    
    return render_template('message_form.html', form=form, title='Edit Message', message=message)

@app.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete_message(id):
    message = Message.query.get_or_404(id)
    if message.user_id != current_user.id:
        flash('You can only delete your own messages.', 'error')
        return redirect(url_for('home'))
    
    db.session.delete(message)
    db.session.commit()
    flash('Message deleted successfully!', 'success')
    return redirect(url_for('my_messages'))

@app.route('/my-messages')
@login_required
def my_messages():
    messages = Message.query.filter_by(user_id=current_user.id).order_by(Message.created_at.desc()).all()
    return render_template('my_messages.html', messages=messages)

@app.route('/history/<int:id>')
@login_required
def message_history(id):
    message = Message.query.get_or_404(id)
    if message.user_id != current_user.id:
        flash('You can only view history of your own messages.', 'error')
        return redirect(url_for('home'))
    
    history = MessageHistory.query.filter_by(message_id=id).order_by(MessageHistory.created_at.desc()).all()
    return render_template('message_history.html', message=message, history=history)

@app.route('/revert/<int:id>/<int:history_id>')
@login_required
def revert_message(id, history_id):
    message = Message.query.get_or_404(id)
    history_item = MessageHistory.query.get_or_404(history_id)
    
    if message.user_id != current_user.id:
        flash('You can only revert your own messages.', 'error')
        return redirect(url_for('home'))
    
    # Save current state to history
    current_history = MessageHistory(
        message_id=message.id,
        title=message.title,
        content=message.content,
        status=message.status,
        user_id=current_user.id
    )
    db.session.add(current_history)
    
    # Revert to selected version
    message.title = history_item.title
    message.content = history_item.content
    message.status = history_item.status
    message.updated_at = datetime.utcnow()
    
    db.session.commit()
    flash('Message reverted successfully!', 'success')
    return redirect(url_for('message_detail', id=message.id))

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            return redirect(url_for('home'))
        flash('Invalid username or password', 'error')
    return render_template('login.html', form=form)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('home'))

@app.route('/api/stats')
def stats_api():
    stats = {
        'total_messages': Message.query.count(),
        'published_messages': Message.query.filter_by(status='published').count(),
        'draft_messages': Message.query.filter_by(status='draft').count(),
        'total_users': User.query.count(),
        'messages_by_month': []
    }
    
    # Get messages by month (simplified for SQLite)
    messages = db.session.query(Message).all()
    monthly_counts = {}
    for message in messages:
        month_key = message.created_at.strftime('%Y-%m')
        monthly_counts[month_key] = monthly_counts.get(month_key, 0) + 1
    
    stats['messages_by_month'] = [{'month': k, 'count': v} for k, v in sorted(monthly_counts.items())]
    
    return jsonify(stats)

def create_admin_user():
    admin_user = User.query.filter_by(username='admin').first()
    if not admin_user:
        admin_user = User(username='admin', is_admin=True)
        admin_user.set_password('admin123')
        db.session.add(admin_user)
        db.session.commit()
        print("Admin user created: username=admin, password=admin123")

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        create_admin_user()
    app.run(debug=True)