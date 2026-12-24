# main.py
"""
Phase de test en cours. Tout est contenue dans ce fichier.
"""
# IMPORT ===========================================================
import json
from inspect import signature, getdoc
from fonction.defined.fonctions import *
from Exception.global_error import *

# DEF ===========================================================
def read_fill(fill_adress : str) -> dict:
    """
    Read the fill from the json file.
    :param fill_adress: str, nom du fichier (ex : "fonction/liste/fonction_list.json")
    :return: dict, dictionnaire des fonctions présentes dans le fichier json
    :raises FileNotFoundError, InvalidlyType:
    """
    try:
        with open(fill_adress, "r") as fichier:
            fonctions = json.load(fichier)

    except FileNotFoundError:
        raise FileNotFoundError("Le fichier n'existe pas. - read_fill")
    except json.JSONDecodeError:
        raise InvalidlyType("Le type de fichier est invalide. - read_fill")

    return fonctions


def run_fonction(fonction_list : list[str], asked_fonction : str) -> None:
    """
    Permet d'exécuter une fonction demander.
    :param fonction_list: list[str], liste des différentes fonctions possibles
    :param asked_fonction: str, nom de la fonction à exécuter
    :return: None, retourne une execution de fonction
    :raises NotFindFonction, FunctionUncallable, InvalidlyType, NameError:
    """
    # .isdigit() permet de savoir si c'est une chaine de caractère pleine de nombre.
    if asked_fonction.isdigit():
        raise InvalidlyType("Une chaine de chiffre ne peut être une fonction. - run_fonction")

    # Si le nom de la fonction n'est pas une chaine de caractère.
    if not type(asked_fonction) == str:
        raise InvalidlyType("Le type de fonction invalide. - run_fonction")

    # Si la fonction demander n'est pas dans la list des fonctions existante.
    if asked_fonction not in fonction_list:
        raise NotFindFonction("La fonction n'est pas contenue dans le json - run_fonction")


    for fonction in fonction_list:

        asked_fonction = asked_fonction.strip().lower()

        if asked_fonction == fonction:

            # globals() permet de récupère l'objet fonction à partir de son nom str
            fonction_obj = globals().get(fonction)

            if fonction_obj is None: # si il n'y a pas de fonction globals de ce nom
                raise ObjectUncallable("Fonction introuvable.  - run_fonction")

            if not callable(fonction_obj): # si la fonction n'est pas appelable
                raise ObjectUncallable("La fonction ne peut être appelée. - run_fonction")

            # signature(fonction_obj).parameters return un dict des paramètres de la fonction contenue dans fonction_obj
            nb_param = len(signature(fonction_obj).parameters)

            for i in range(nb_param):
                print(f"Fonction : {fonction} | Parameters : {nb_param} => {signature(fonction_obj)}")
                arg1 = input("Argument 1 ({documentation}): ")

            try:
                # exec() execute du code python de type str.
                exec(f"{fonction}({arg1})") # (...+ f"({arg1}, {arg2})")

            except NameError:
                raise NameError("La fonction n'est pas défini mais est dans le json. - run_fonction")



# MAIN LOOP ===========================================================

while True:

    response = input("Quelle fonction appeler ? ")

    if response == "exit":
        print("Fin du programme.")
        break

    # read_fill
    try:
        all_function = read_fill("fonction/liste/fonction_list.json")
    except (FileNotFoundError, InvalidlyType) as e:
        all_function = []
        print(f"Erreur : {e}")

    # Besoin de `all_fonction` d'où l'ordre.
    if response == "help":
        print("Voicì la liste des fonctions possible :")
        for i in all_function :
            print(f"- {i}")
        continue

    # run_fonction
    try:
        run_fonction(all_function, response)
    except (InvalidlyType, NotFindFonction, ObjectUncallable, NameError) as e:
        print(f"Erreur : {e}")

