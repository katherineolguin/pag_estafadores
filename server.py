from flask import Flask, session
from flask_app import app 



# # Importamos el cotrolador
# por mientras, siempre tenfo los controladores aca

# from flask_app.controllers import users_controllers
# from flask_app.controllers import person_controllers
# from flask_app.controllers import alter_photo_controllers





# ------------------------------------------------    

# -----------------INICIAR SSION CON GOOGLE----------------------------

# from flask_dance.contrib.google import make_google_blueprint

# google_blueprint = make_google_blueprint(
#     client_id="TU_CLIENT_ID",
#     client_secret="TU_CLIENT_SECRET",
#     redirect_to="google_login"
# )



# app.register_blueprint(google_blueprint, url_prefix="/login")  


# -----------------END INICIAR SSION CON GOOGLE----------------------------


# Resto del código de tu archivo server.py



# ---------------------------------------------------------------



#Ejecutamos variable app
if __name__=="__main__":
    app.run(debug =True)
