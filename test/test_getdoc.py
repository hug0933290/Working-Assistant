from inspect import getdoc

def ma_fonction(objet):
    """Cette fonction est un test.
    :param objet: Objet du test
    :return: Fonction du test"""
    pass

message = getdoc(ma_fonction)
print(f"fonction: ma fonction | Documentation: {message.strip()}")