fonction_list = ["ma_fonction", "a", "b"]
asked_fonction = "a"

from Exception.global_error import *
from inspect import signature, getdoc


for fonction in fonction_list:
    if asked_fonction == fonction:

        fonction_obj = globals().get(fonction)

        if not callable(fonction_obj):
            raise ObjectUncallable("La fonction ne peut être appelée. - run_fonction")

        nb_param = len(signature(fonction_obj).parameters)

        try:
            fonction_obj()  # Appel de la fonction
        except NameError:
            raise NameError("La fonction n'est pas définie mais est dans le JSON. - run_fonction")

