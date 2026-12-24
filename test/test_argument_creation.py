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
debug_conform = "⚠️ DEBUG : {txt} >>> {result}"

# CODE OBLIGATOIRE =======================================
print(f"Fonction : {fonction} | Parameters : {nb_param} --->>> {signature(fonction_obj)}")
print(getdoc(fonction_obj))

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

for i in range(nb_param):
    param[f"Arg{i}"] = (input(f"Argument {i}: "))

nb_param_verify = len(param)
print(debug_conform.format(txt= "Nombre de paramètre reçu par le dictionnaire", result=nb_param_verify))
print(debug_conform.format(txt="Le dictionnaire contient",result=param))

for i in param:
    print(debug_conform.format(txt=f"Argument : {i}", result=param.get(i)))
    code = f"{fonction}(" + str(param.get(f"arg{i}", None)) + ")"
    print(code)

try:
    # exec() execute du code python de type str.
    for param in param:
        exec(f"{fonction}({param["arg0"]})")

except NameError:
    raise NameError("La fonction n'est pas défini mais est dans le json. - run_fonction")


