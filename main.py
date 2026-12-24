# main.py
"""
Phase de test en cours. Tout est contenue dans ce fichier.
"""
# IMPORT ===========================================================
import json
from inspect import signature, getdoc
from fonction.defined.fonctions import *
from fonction.defined.utils import read_fill, run_fonction
from Exception.global_error import *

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

