from flask import render_template, redirect, request, session, flash, send_file
from flask_app import app
from werkzeug.utils import secure_filename


from flask_app.models.users import User
from flask_app.models.persons import Person
from flask_app.models.alter_photos import Photo


# @app.route('/foto', methods=['POST'])
# def cambiar_foto():

#         if 'user_id' not in session:
#             return redirect('/')

#     #Yo sé que en sesión tengo el id de mi usuario (session['user_id'])
#     #Queremos una función que en base a ese id me regrese una instancia del usuario
#         formulario = {"id": session['user_id']}


#         Foto.save_form(request.form)


#         return ('/dashboard')


# @app.route('/foto', methods=['POST'])
# def upload_photo():

#         if 'user_id' not in session:
#             return redirect('/')

    #Yo sé que en sesión tengo el id de mi usuario (session['user_id'])
    #Queremos una función que en base a ese id me regrese una instancia del usuario
        # formulario = {"id": session['user_id']}




        # Obtener el archivo de la solicitud
        # archivo = request.files['archivo']

        # Verificar si se seleccionó un archivo
        # if archivo.filename == '':
        #     flash('No se ha seleccionado una imagen', 'error')
        #     return redirect('/dashboard')


        # Guardar la información en la base de datos
        # formulario_foto = {
            # 'nombre': request.form['nombre'],
            # 'archivo': request.files['archivo']
        # }
        # Foto.save_form(formulario_foto)

        # flash('La imagen se ha guardado correctamente', 'success')
        # return redirect('/dashboard')


        
@app.route('/foto', methods=['POST'])
def upload_photo():


    if 'user_id' not in session:
        return redirect('/')


    #Yo sé que en sesión tengo el id de mi usuario (session['user_id'])
    #Queremos una función que en base a ese id me regrese una instancia del usuario
    formulario = {"id": session['user_id']}

    # Obtener el archivo de la solicitud
    archivo = request.files['archivo']

    # Verificar si se seleccionó un archivo
    if archivo.filename == '':
        flash('No se ha seleccionado una imagen', 'error')
        return redirect('/dashboard')

    # Leer los datos del archivo
    # datos_imagen = archivo.read()

    # Obtener el nombre del archivo
    nombre_archivo = secure_filename(archivo.filename)
    # nombre_archivo = 'nombre'


    # Guardar la información en la base de datos
    formulario_foto = {
        'nombre': nombre_archivo,
        # 'archivo': datos_imagen,  # Pasar los datos de la imagen en lugar del nombre del archivo
        'archivo': request.form
    }
    Foto.save_form(formulario_foto)

    flash('La imagen se ha guardado correctamente', 'success')

    return redirect('/dashboard')

