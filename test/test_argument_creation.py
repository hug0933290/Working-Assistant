from Exception.global_error import *
from inspect import signature, getdoc

# FONCTION =======================================
def test_function(a: int = 20, b: int = 30) -> None:
    """
    Permet d'additionner 2 nombre
    :param a: str
    :param b: str
    :return: None
    """
    c = a + b
    print(f"Check test function => {c}")

# VARIABLE CONTROL =======================================
nb_param = 2
fonction = "test_function"
fonction_obj = test_function
param = {}
debug_format = "⚠️ DEBUG : {txt} >>> {result}"

# CODE OBLIGATOIRE =======================================
print(f"Fonction : {fonction} | Parameters : {nb_param} --->>> {signature(fonction_obj)}")
print("Documentation : " + getdoc(fonction_obj))

# TESTING CODE =======================================
# Test1 : créer le bon nombre de variables avec exec
# Résultat : non-concluant => impossible d'utiliser des variables non définies
"""for i in range(nb_param):
    exec(f"arg{i} = input('Argument {i}: ')")

try:
    # exec() execute du code python de type str.
    exec(f"{fonction}({arg0})")  # (...+ f"({arg1}, {arg2})")

except NameError:
    raise NameError("La fonction n'est pas défini mais est dans le json. - run_fonction")"""

# Test2 : créer un dictionnaire des arguments associé à sa valeur
# Résultat :

# RECUPERATION DES ARGUMENTS ================================================
for i in range(nb_param):
    param[f"Arg{i}"] = (input(f"Argument {i}: "))


# VERIFICATION DES VALEURS OBTENUE ================================================
nb_param_verify = len(param)
print(debug_format.format(txt="Nombre de paramètre reçu par le dictionnaire", result=nb_param_verify))
print(debug_format.format(txt="Le dictionnaire contient", result=param))
if nb_param_verify != param:
    raise ValueError("Le nombre de paramètre reçu par le dictionnaire ne correspond pas au nombre réel de paramètre de la fonction")


# AFFICHAGE DES ARGUMENTS ================================================
for present_arg in param:
    print(debug_format.format(txt=f"Argument : {present_arg}", result=param.get(present_arg)))


# EXECUTION DE LA FONCTION AVEC SES ARGUMENTS ================================================
exec_fonction = f"{fonction}(" + str(param.get(f"arg{i}", None)) + ")"
print(exec_fonction)

try:
    # exec() execute du code python sous la forme de chaine de caractère (str).
    for param in param:
        exec(exec_fonction)

except NameError as e:
    print(f"NameError: {e}")


