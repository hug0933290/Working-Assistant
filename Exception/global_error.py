# Exception/global_error.py
"""
Permet la gestion totale des erreurs indépendamment de main.py ==> chaque fichier, chaque rôle
"""

class MainException(Exception):
    """Classe de base de toutes les erreurs du Working Assistant."""

class NotFindFonction(MainException):
    """La fonction appeler n'existe pas."""

class ObjectUncallable(MainException):
    """La fonction appeler n'est pas appelable."""

class InvalidlyType(MainException):
    """Le type d'objet est invalide."""
