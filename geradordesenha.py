import random
import string

def password_generator(Len_pass = 8):   
    ascii_options = string.ascii_letters
    number_options = string.digits
    special_options = string.punctuation
    options = ascii_options + number_options + special_options
   
    password_user = ""

    for i in range (0, len_pass):
        digit = random.choice(options)
        password_user = password_user + digit
 
    return password_user
    
    choice_user = input("Quantos digitos na senha?")

    if coice_user.isdigit():
       choice_user = int(choice_user)
    else:
       print("Entrada inválida!")
       quit()    
    responde = password_generator(Less_pass = choice_user)
print("Senha gerada:\n{responde}")