from flask import render_template, redirect, request, session, flash
from flask_app import app

from datetime import datetime  #Manipular fechas

from flask_app.models.persons import Person
from flask_app.models.users import User


@app.route('/dash_resultadoB')
def dash_resultadoB():
    return render_template('dashboard-resultadoBusqueda.html')





@app.route('/Nregistro-estafador')
def estafador_registro():

    if 'user_id' not in session:
        return redirect('/')

    css_url = url_for('static', filename='css/styles.css')
    js_url = url_for('static', filename='js/filepond.js')
    return f'<link href="{css_url}" rel="stylesheet"><script type="module" src="{js_url}"></script>'

    return render_template('nuevo-RegistroE.html', usuario=usuario)