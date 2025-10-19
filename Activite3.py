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
            print("le valeur saisie doit etre un int")
    def set_nom(self,nom):
        if isinstance(nom, str) :
            self.__nom = nom
        else:
            print("le valeur saisie doit etre un str")
    def set_prenom(self,prenom):
        if isinstance(prenom, str) :
            self.__prenom = prenom
        else:
            print("le valeur saisie doit etre un str")
    def set_date_naissance(self,date_naissance):
        try:
            d=dt.strptime(date_naissance,"%d/%m/%Y")
            self.__date_naissance=d
        except:
            raise ValueError("le valeur saisie doit etre sou format jj/mm/YYYY par exemple 11/02/2001")
    def set_date_embauche(self,date_embauche):
        try:
            d=dt.strptime(date_embauche,"%d/%m/%Y")
            self.__date_embauche=d
        except:
            raise ValueError("le valeur saisie doit etre sou format jj/mm/YYYY par exemple 21/09/2011")
    def set_salaire(self,salaire):
        if salaire>0 and isinstance(salaire,(int,float)):
            self.__salaire=salaire
        else:
            print("le salaire doit etre strictement positive")

#test

e1=Employe(1,"rahmoun","jamal","11/02/2001","11/05/2024",11100)
e2=Employe(2,"mhamka","amine","11/02/2022","11/05/2024",11100)
print(e2.get_date_naissance())

