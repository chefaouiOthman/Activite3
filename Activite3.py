#on imoporte la classe datetime du module datetime pour effectuer les verifcations dans les setters
from datetime import datetime as dt
class Employe:
    #definition des attributs
    def __init__(self,identifiant,nom,prenom,date_naissance,date_embauche,salaire):
        self.__identifiant =None
        self.__nom =None
        self.__prenom =None
        self.__date_naissance =None
        self.__date_embauche =None
        self.__salaire =None

        self.set_identifiant(identifiant)
        self.set_nom(nom)
        self.set_prenom(prenom)
        self.set_date_naissance(date_naissance)
        self.set_date_embauche(date_embauche)
        self.set_salaire(salaire)

    #definition des methodes d'acces
        #definition des getters
    def get_identifiant(self):
        return self.__identifiant
    def get_nom(self):
        return self.__nom
    def get_prenom(self):
        return self.__prenom
    def get_date_naissance(self):
        return self.__date_naissance
    def get_date_embauche(self):
        return self.__date_embauche
    def get_salaire(self):
        return self.__salaire
        #definition des setters
    def set_identifiant(self,identifiant):
        if isinstance(identifiant, int) and identifiant >= 0:
            self.__identifiant = identifiant
        else :
            raise ValueError("le valeur saisie doit etre un int")
    def set_nom(self,nom):
        if isinstance(nom, str) :
            self.__nom = nom
        else:
            raise ValueError("le valeur saisie doit etre un str")
    def set_prenom(self,prenom):
        if isinstance(prenom, str) :
            self.__prenom = prenom
        else:
            raise ValueError("le valeur saisie doit etre un str")
    def set_date_naissance(self,date_naissance):
        try:
            d=dt.strptime(date_naissance,"%d/%m/%Y")
            self.__date_naissance=d
        except ValueError :
            raise ValueError("le valeur saisie doit etre sou format jj/mm/YYYY par exemple 11/02/2001")
    def set_date_embauche(self,date_embauche):
        try:
            d=dt.strptime(date_embauche,"%d/%m/%Y")
            self.__date_embauche=d
        except ValueError:
            raise ValueError("le valeur saisie doit etre sou format jj/mm/YYYY par exemple 21/09/2011")
    def set_salaire(self,salaire):
        if salaire>0 and isinstance(salaire,(int,float)):
            self.__salaire=salaire
        else:
            raise ValueError("le salaire doit etre strictement positive")
    def age(self):
        if self.__date_naissance.month<dt.now().month:
            return dt.now().year - self.__date_naissance.year
        elif self.__date_naissance.month==dt.now().month :
            if self.__date_naissance.day<=dt.now().day:
                return dt.now().year - self.__date_naissance.year
            else:
                return dt.now().year - self.__date_naissance.year-1
        else:
            return dt.now().year - self.__date_naissance.year-1
    def anciennete(self):
        if self.__date_embauche.month<dt.now().month:
            return  dt.now().year-self.__date_embauche.year
        elif self.__date_embauche.month==dt.now().month :
            if self.__date_embauche.day<=dt.now().day:
                return dt.now().year-self.__date_embauche.year
            else:
                return dt.now().year-self.__date_embauche.year-1
        else:
            return dt.now().year-self.__date_embauche.year-1

#test

# Création d'objets Employe avec noms et prénoms arabes
e1 = Employe(1,"sahih","rida" ,"11/02/2001", "11/05/2022", 11100)
e2 = Employe(2, "Lizoul","Mohamed", "15/08/1990", "01/01/2015", 13500)
e3 = Employe(3,"Ziraoui","karim" , "30/12/1985", "15/03/2010", 9800)

# Test des getters
print("Employé 1 :", e1.get_identifiant(), e1.get_nom(), e1.get_prenom())
print("Employé 2 :", e2.get_identifiant(), e2.get_nom(), e2.get_prenom())
print("Employé 3 :", e3.get_identifiant(), e3.get_nom(), e3.get_prenom())

# Test des setters avec modification
e1.set_nom("Ibnorida")
e1.set_prenom("Mohamed")
e1.set_salaire(12000)
e1.set_date_embauche("01/06/2023")

# Vérification après modification
print("Employé 1 modifié :", e1.get_nom(), e1.get_prenom(), e1.get_salaire(), e1.get_date_embauche())

# Test des méthodes age et anciennete
print("Âge de e1 :", e1.age(), "ans")
print("Ancienneté de e1 :", e1.anciennete(), "ans")

print("Âge de e2 :", e2.age(), "ans")
print("Ancienneté de e2 :", e2.anciennete(), "ans")

print("Âge de e3 :", e3.age(), "ans")
print("Ancienneté de e3 :", e3.anciennete(), "ans")
"""
# Test de date invalide
e1.set_date_naissance("2001-02-11")
# Test de salaire invalide
e2.set_salaire(-5000)
# Test identifiant invalide
e3.set_identifiant("abc")
"""