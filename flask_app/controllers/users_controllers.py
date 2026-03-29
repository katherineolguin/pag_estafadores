from flask import render_template, redirect, request, session, flash, url_for
from flask_app import app

# from flask_dance.contrib.google import google
from flask_bcrypt import Bcrypt
from flask_app.models.users import User


bcrypt = Bcrypt(app)

# 🔹 Página de inicio
@app.route('/')
def dashboard():
    return render_template('dashboard.html')


@app.route('/dashboard_user')

def dashboard_user():

    if 'user_id' not in session:
        return redirect('/')

#Yo sé que en sesión tengo el id de mi usuario (session['user_id'])
    #Queremos una función que en base a ese id me regrese una instancia del usuario
    formulario = {"id": session['user_id']}

    usuario = User.get_by_id(formulario)  




    return render_template('dashboard-usuario.html', usuario=usuario)

@app.route('/registro')
def registro():
    return render_template('index-Usuario.html')

@app.route('/Nregistro-estafador')
def estafador():

    if 'user_id' not in session:
        return redirect('/')

#Yo sé que en sesión tengo el id de mi usuario (session['user_id'])
    #Queremos una función que en base a ese id me regrese una instancia del usuario
    formulario = {"id": session['user_id']}

    usuario = User.get_by_id(formulario)    

    return render_template('nuevo-RegistroE.html', usuario=usuario)

@app.route('/goback')
def volver():
    return redirect('/')

# -------------------------- LOGIN CON GOOGLE --------------------------

# @app.route('/login/google')
# def login_google():
#     if not google.authorized:
#         return redirect(url_for("google.login"))
#     return redirect(url_for("google_auth"))

# @app.route('/google_auth')
# def google_auth():
#     if not google.authorized:
#         flash("No se pudo autenticar con Google", "error")
#         return redirect('/')

#     resp = google.get("/oauth2/v2/userinfo")
#     if not resp.ok:
#         flash("Error al obtener la información de Google", "error")
#         return redirect('/')

#     user_info = resp.json()
#     email = user_info["email"]

#     user = User.get_by_email(email)
#     if not user:
#         nuevo_usuario = {
#             "first_name": user_info.get("given_name", "Usuario"),
#             "last_name": user_info.get("family_name", ""),
#             "email": email,
#             "password": bcrypt.generate_password_hash("password123").decode('utf-8'),
#             "rut": None
#         }
#         user_id = User.save_form(nuevo_usuario)
#     else:
#         user_id = user.id

#     session['user_id'] = user_id

#     if not user or not user.rut:
#         return redirect('/completar_rut')

#     flash("Inicio de sesión exitoso", "success")
#     return redirect('/dashboard')

# @app.route('/completar_rut', methods=['GET', 'POST'])
# def completar_rut():
#     if 'user_id' not in session:
#         return redirect('/')

#     if request.method == 'POST':
#         rut = request.form['rut']
#         if not rut:
#             flash("Debes ingresar tu RUT", "error")
#             return redirect('/completar_rut')

#         User.update_rut(session['user_id'], rut)
#         flash("Registro completado con éxito", "success")
#         return redirect('/dashboard')

#     return render_template('index-Usuario-RUT.html')

# ------------------------ REGISTRO Y LOGIN --------------------------

@app.route('/register', methods=['POST'])
def register():
    if not User.validar_usuario(request.form):
        return redirect('/registro')

    pwd = bcrypt.generate_password_hash(request.form['password'])

    formulario = {
        "first_name": request.form['first_name'],
        "last_name": request.form['last_name'],
        "email": request.form['email'],
        "password": pwd,
        "rut": request.form['rut']
    }

    id = User.save_form(formulario)
    session['user_id'] = id

    return redirect('/Nregistro-estafador')



@app.route('/login', methods=['POST'])
def login():
    user = User.get_by_email(request.form)
    if not user:
        flash('El rut no se encuentra registrado', 'login')
        return redirect('/')

    if not bcrypt.check_password_hash(user.password, request.form['password']):
        flash('Contraseña incorrecta', 'login')
        return redirect('/')

    session['user_id'] = user.id
    return redirect('/dashboard_user')

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')
