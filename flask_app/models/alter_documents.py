from flask_app.config.mysqlconnection import connectToMySQL
from flask import flash
import re 


# from flask_app.models.grades import Grade

EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+$') #Expresion regular de email
RUT_REGEX = re.compile(r'^\d{1,2}\.\d{3}\.\d{3}-[\dkK]$')
# RUT_REGEX = re.compile(r'^[d{1,2}]+\.[d{3}]+\.[\d{3}]+-[\dkK]+$')



class Document:


    def __init__(self, data):

        self.id = data['id']
        self.nombre = data['nombre']
        self.archivo = data['archivo']
        self.created_at = data['created_at']
        self.updated_at = data['updated_at']
        self.user_id = data['user_id']




    # @staticmethod 

    # def validar_usuario(formulario):

    #     es_valido = True

    #     if len(formulario['first_name']) <3:
    #         flash('Nombre usuario debe tener al menos 3 caracteres', 'registro')
    #         es_valido = False

    #     if len(formulario['last_name']) <3:
    #         flash('Nombre usuario debe tener al menos 3 caracteres', 'registro')
    #         es_valido = False

    #     if len(formulario['password']) <6:
    #         flash('Contraseña debe tener al menos 6 caracteres', 'registro')
    #         es_valido = False


    #     if formulario['password'] != formulario['confirm_password']:
    #         flash('Contraseñas no coinciden', 'registro')
    #         es_valido = False

    #     if not RUT_REGEX.match(formulario['rut']):
    #         flash('El formato del RUT no es valido, recuerda poner puntos y guion', 'registro')
    #         es_valido = False


    #     query  = "SELECT * FROM users WHERE rut = %(rut)s"
    #     result = connectToMySQL('pagina_certificado').query_db(query, formulario)
        
    #     if len(result) >=1:
    #         flash('RUT registrado previamente', 'registro')
    #         es_valido= False


    #     if not EMAIL_REGEX.match(formulario['email']):
    #         flash('E-mail inválido', 'registro')
    #         es_valido = False


    #     query  = "SELECT * FROM users WHERE email = %(email)s"
    #     result = connectToMySQL('pagina_certificado').query_db(query, formulario)
        

    #     if len(result) >=1:
    #         flash('E-mail registrado previamente', 'registro')
    #         es_valido= False

    #     return es_valido


    @classmethod
    def save_form(cls, formulario_foto):

        query = "INSERT INTO fotos (nombre, archivo, user_id) VALUES(%(nombre)s, %(archivo)s, %(user_id)s)"

        result = connectToMySQL('estafadores_pag').query_db(query,  formulario_foto)

        return result

    # @classmethod
    # def get_by_rut(cls, formulario):

    #     query="SELECT * FROM users WHERE rut = %(rut)s"

    #     result= connectToMySQL('pagina_certificado').query_db(query, formulario)
        
    #     if len(result) < 1:

    #         return False
        
    #     else:

    #         user = cls(result[0])

    #         return user
    

# Arreglar query, hay que unir user,grade y fotos con el id

    # @classmethod
    # def get_by_id(cls, formulario):

    #     query= "SELECT * FROM fotos WHERE id = %(id)s"

    #     result = connectToMySQL('pagina_certificado').query_db(query, formulario)

    #     user = cls(result[0])

    #     return user



    @classmethod
    def get_by_id(cls, formulario):


        # Aquí recibo mi session (el id de usuario) con el nombre de formulario y lo comparo con mi consutla en mysql

        query = "SELECT * FROM estafadores_pag.grades JOIN  estafadores_pag.users on grades.user_id = users.id join pagina_certificado.fotos on users.id = fotos.user_id WHERE users.id = %(id)s"

        result = connectToMySQL('estafadores_pag').query_db(query, formulario)

        if result:
            grade = cls(result[0])
            return grade
        else:
    # Manejar el caso en el que no se encuentra ningún resultado
            return None


        