from fonction.defined.fonctions import *

# test1
globals_variable = globals()
print(globals_variable)

# test2
fonction_obj = globals().get("ma_fonction()")
print(fonction_obj)
fonction_obj()
