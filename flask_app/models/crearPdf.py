# import jinja2
# import pdfkit



# from flask_app.config.mysqlconnection import connectToMySQL

# from flask_app.models.users import User
# from flask_app.models.persons import Person

# class Crear_pdf: 

# def crea_pdf( ruta_template, info='', rutacss='', ruta_salida='', grade=None):


#     nombre_template = ruta_template.split('/')[-1]
#     ruta_template =ruta_template.replace(nombre_template,'')


#     env = jinja2.Environment(loader=jinja2.FileSystemLoader(ruta_template))

    # Remplazamos los valores del html con jinja2: en los que tenemos la  lobreria Enviroment, que recive como parametro otro lireria  de jinja2 que es "loader" y que recibe el nombre de nuestra carpera donde esta el template
    # template= env.get_template(nombre_template)
    # html= template.render(info=info, grade=grade)


    # print(html)
    # print(nombre_template)
    # print(ruta_template)

# Dandole forma y margenes a la pagina 
#     options = {
#         'page-size':'Letter',
#         'margin-top':'0.05in',
#         'margin-right':'0.05in',
#         'margin-bottom':'0.05in',
#         'margin-left':'0.05in',
#         'encoding':'UTF-8'
#     }

#     config = pdfkit.configuration(wkhtmltopdf='/Program Files/wkhtmltopdf/bin/wkhtmltopdf.exe')
#     ruta_salida = '/Users/prueba/desktop/my_programming/pag_documentos/flask_app/static/pdfs/pdfs_certificados/certificadoAntecedentes.pdf'

#     pdfkit.from_string(html, ruta_salida, css=rutacss, options=options, configuration=config)



# if __name__ == "__main__":
#     ruta_template ='/Users/prueba/desktop/my_programming/pag_documentos/flask_app/templates/template.html'


    # info = {
    # "Ano":"2023",
    # "basicoOmedio":"Basico",
    # "nombreDirector":"Alfonso Cordoba", 
    # "cargoDirector":"Dicector"
    # }


    # crea_pdf(ruta_template,info)


