# Importación
from flask import Flask, render_template, request, redirect, session
# Conexión de la biblioteca de bases de datos
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)
# Establecer la clave secreta para la sesión.
app.secret_key = 'my_top_secret_123'
# Estableciendo conexión SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///diary.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
# Creando la DB
db = SQLAlchemy(app)
# Creando la tabla

class Card(db.Model):
    # Estableciendo los campos de enrada
    # id
    id = db.Column(db.Integer, primary_key=True)
    # título
    title = db.Column(db.String(100), nullable=False)
    # Descripción
    subtitle = db.Column(db.String(300), nullable=False)
    # Texto
    text = db.Column(db.Text, nullable=False)
    # El correo electrónico del propietario de la tarjeta.
    user_email = db.Column(db.String(100), nullable=False)

    # Objeto de salida y su ID
    def __repr__(self):
        return f'<Card {self.id}>'
    

# Tarea #1. Crear la tabla de usuarios
class User(db.Model):
    # Crear campos
    # id
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    # email
    email = db.Column(db.String(100), nullable=False)
    # contraseña
    password = db.Column(db.String(30), nullable=False)


# Lanzamiento de la página de contenido
@app.route('/', methods=['GET','POST'])
def login():
    error = ''
    if request.method == 'POST':
        form_login = request.form['email']
        form_password = request.form['password']
        
        # Tarea #4. Implementar la verificación de usuario
        user = User.query.filter_by(email=form_login, password=form_password).first()
        if user:
            session['user_id'] = user.id
            session['user_email'] = user.email
            return redirect('/index')
        else:
            error = 'Email o contraseña incorrectos'

    return render_template('login.html', error=error)


@app.route('/reg', methods=['GET','POST'])
def reg():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        # Tarea #3. Implementar grabación de usuarios
        new_user = User(email=email, password=password)
        db.session.add(new_user)
        db.session.commit()

        return redirect('/')
    
    return render_template('registration.html')


# Iniciar página de contenido
@app.route('/index')
def index():
    user_email = session.get('user_email')
    if not user_email:
        return redirect('/')

    cards = Card.query.filter_by(user_email=user_email).all()
    return render_template('index.html', cards=cards)

# Lanzando la página de la tarjeta
@app.route('/card/<int:id>')
def card(id):
    card = Card.query.get(id)

    return render_template('card.html', card=card)

# Iniciando la página de creación de tarjetas
@app.route('/create')
def create():
    return render_template('create_card.html')

# la forma de la tarjeta
@app.route('/form_create', methods=['GET','POST'])
def form_create():
    if request.method == 'POST':
        title = request.form['title']
        subtitle = request.form['subtitle']
        text = request.form['text']
        user_email = session.get('user_email')  # Obtener el correo del usuario desde la sesión

        if not user_email:
            return redirect('/')

        card = Card(title=title, subtitle=subtitle, text=text, user_email=user_email)

        db.session.add(card)
        db.session.commit()
        return redirect('/index')
    else:
        return render_template('create_card.html')

    
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
