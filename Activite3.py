class Employe:
    #definition des attributs
    def __init__(self,identifiant,nom,prenom,date_naissance,date_embauche,salaire):
        self.__identifiant = identifiant
        self.__nom = nom
        self.__prenom = prenom
        self.__date_naissance = date_naissance
        self.__date_embauche = date_embauche
        self.__salaire = salaire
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
        self.__identifiant = identifiant
    def set_nom(self,nom):
        self.__nom = nom
    def set_prenom(self,prenom):
        self.__prenom = prenom
    def set_date_naissance(self,date_naissance):
        self.__date_naissance = date_naissance
    def set_date_embauche(self,date_embauche):
        self.__date_embauche = date_embauche
    def set_salaire(self,salaire):
        self.__salaire = salaire

