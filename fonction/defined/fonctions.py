# fonction/defined/fonctions.py
import math
from Exception.global_error import *

# TEST ===========================================================
def ma_fonction():
    print("Check ma_fonction!")

def one_parameter(a):
    print(f"Check one_parameter! => {a}" )

def two_parameter(a, b):
    print(f"Check two_parameter! => {a} and {b}" )

# REEL ===========================================================
def theoreme_pythagore(cote1: int or str, cote2: int or str) -> float:
    """
    Calculer le théorème de pythagore par la formule AC² = AB² + BC²
    :param cote1: int/str, 1er côté de l'angle droit
    :param cote2: int/str, 2eme côté de l'angle droit
    :return: la valeur de "AC"
    :raises InvalidlyType: le type d'objet est invalide
    """

    try:
        cote1 = int(cote1)
        cote2 = int(cote2)
    except:
        raise InvalidlyType("Valeur entrée invalide.")

    # Mettre les côtés au carré. Squared -> au carré.
    cote1_squared = cote1 **2
    cote2_squared = cote2 **2

    # Le 3eme côté au carré.
    cote3_squared = cote1_squared * cote2_squared

    # La racine carré du 3eme côté.
    cote3 = math.sqrt(cote3_squared)

    return cote3
