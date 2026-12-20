from inspect import signature

def test_fonction(a, carre_a, c, rectangle_c, e, f):
    """Fonction de test
    aiqeuh
    """
    pass

# Le nombre de paramètre
print(len(signature(test_fonction).parameters))
# les paramètres
print(signature(test_fonction).parameters)
# Le type de ce qui est retourné
print(type(signature(test_fonction).parameters))

# énumérer les paramètres
for i in signature(test_fonction).parameters:
    print(i)