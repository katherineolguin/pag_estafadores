
from flask import Flask



app = Flask(__name__)



app.secret_key = "llave secretaa!"  # Para el inicio de session 

# --------------------- CONFIG FLIES/PHOTOS--------------------------
app.config['UPLOAD_FOLDER'] = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'pdf', 'docx'}

# --------------------- END CONFIG FLIES/PHOTOS--------------------------



from flask_app.config.mysqlconnection import connectToMySQL

import os 
# Importa y crea la carpeta de carga si no existe
if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

# Importa las vistas (controladores) DESPUÉS de definir la app y crear la carpeta
from flask_app.controllers import users_controllers
from flask_app.controllers import person_controllers
from flask_app.controllers import alter_photo_controllers
