"""
tester la fonction callable() et exec() avant de les implementer dans le main
source : FONCTION EN PYTHON.md
"""

"""
test_1 : usage simple
"""
def ma_fonction_test():
    print("ma_fonction")

print(callable(ma_fonction_test))
fonction = "ma_fonction"
print(f"{fonction}"+"()")