"""
tester la fonction getattr() avant de les implementer dans le main
source : FONCTION EN PYTHON.md
"""

"""
test_1 : usage simple
"""
class Tom ():
    name = "tom"
    age = 18

p = Tom()
getattr(p,"name")
print(p.name)
print(p.age)


"""
test_2 : 
"""