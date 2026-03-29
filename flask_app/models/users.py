from flask_app.config.mysqlconnection import connectToMySQL
from flask import flash
import re 


# from flask_app.models.grades import Grade

EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+$') #Expresion regular de email
RUT_REGEX = re.compile(r'^\d{1,2}\.\d{3}\.\d{3}-[\dkK]$')






class User:


    def __init__(self, data):

        self.id = data['id']
        self.first_name = data['first_name']
        self.last_name = data['last_name']
        self.email = data['email']
        self.password = data['password']
        self.rut = data['rut']
        self.status = data['status']      
        self.created_at = data['created_at']
        self.updated_at = data['updated_at']


        

    @staticmethod 

    def validar_usuario(formulario):

        es_valido = True

        if len(formulario['first_name']) <3:
            flash('Nombre usuario debe tener al menos 3 caracteres', 'registro')
            es_valido = False

        if len(formulario['last_name']) <3:
            flash('Nombre usuario debe tener al menos 3 caracteres', 'registro')
            es_valido = False


        if not EMAIL_REGEX.match(formulario['email']):
            flash('E-mail inválido', 'registro')
            es_valido = False


        query  = "SELECT * FROM user WHERE email = %(email)s"
        result = connectToMySQL('estafadores_pag').query_db(query, formulario)
        

        if len(result)>=1:
            flash('E-mail registrado previamente', 'registro')
            es_valido= False



        if len(formulario['password']) <6:
            flash('Contraseña debe tener al menos 6 caracteres', 'registro')
            es_valido = False


        if formulario['password'] != formulario['confirm_password']:
            flash('Contraseñas no coinciden', 'registro')
            es_valido = False

        if not RUT_REGEX.match(formulario['rut']):
            flash(f"Error en el RUT: {formulario['rut']}", 'registro')  # Imprime el RUT incorrecto
            es_valido = False

        
        # if not RUT_REGEX.match(formulario['rut']):
        #     flash('El formato del RUT no es valido, recuerda poner puntos y guion', 'registro')
        #     es_valido = False


        query  = "SELECT * FROM user WHERE rut = %(rut)s"
        result = connectToMySQL('estafadores_pag').query_db(query, formulario)
        
        if len(result) >=1:
            flash('RUT registrado previamente', 'registro')
            es_valido= False


        

        return es_valido


    @classmethod
    def save_form(cls, formulario):

        query = "INSERT INTO user (first_name, last_name, email, password, rut) VALUES(%(first_name)s, %(last_name)s, %(email)s, %(password)s, %(rut)s)"

        result = connectToMySQL('estafadores_pag').query_db(query, formulario)

        return result

    @classmethod
    def get_by_rut(cls, formulario):

        query="SELECT * FROM user WHERE rut = %(rut)s"

        result= connectToMySQL('estafadores_pag').query_db(query, formulario)
        
        if len(result) < 1:

            return False
        
        else:

            usuario = cls(result[0])

            return usuario


    @classmethod
    def get_by_email(cls, formulario):

        query="SELECT * FROM user WHERE email = %(email)s"

        result= connectToMySQL('estafadores_pag').query_db(query, formulario)
        
        if len(result) < 1:

            return False
        
        else:

            usuario = cls(result[0])

            return usuario
    


    @classmethod
    def get_by_id(cls, formulario):

        query= "SELECT * FROM user WHERE id = %(id)s"

        result = connectToMySQL('estafadores_pag').query_db(query, formulario)

        usuario = cls(result[0])

        return usuario



    @classmethod
    def update_rut(cls, user_id, rut):

        query = "UPDATE user SET rut = %(rut)s WHERE id = %(id)s;"

        data = {"id": user_id, "rut": rut}

        return connectToMySQL('estafadores_pag').query_db(query, data)
        
    