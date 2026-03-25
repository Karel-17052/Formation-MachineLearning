# -*- coding: utf-8 -*-
"""
Created on Tue Jul 22 12:46:54 2025

@author: karel
"""

                                          """built in fonction"""    
x=-3  
abs(x)
# valeur absolue
x=3.14
round(x)
# partie entière 
max(liste_des_carrés)
min(liste_des_carrés)
len(liste_des_carrés)
sum(liste_des_carrés)
liste4=[True, False]
all(liste4)
any(liste4)
# pour tout et il existe. il faut veuillez à mettre l'espacement entre les booléen sinon cancel 
all(liste_des_carrés)
""" la fonction all et any, on est pas obligé de les utiliser sur les listes de booléens
on peut les utiliser sur des nombres car 0 équivaut à False et for all != 0 equals to True"""

"""conversion de variables"""
x=10
type(x)
x=str(x)
type(x)
y='20'
y=int(20)
y=float(y)
# conversions assez simple
liste_1=[0,1,2,4]
tuple_2=tuple(liste_1)
type(tuple_2)
liste=list(tuple_2)
type(liste)

inventaire={"bananes":5000,"Pommes":400,'Soja':3003}
list(inventaire.keys())
# pour les dico
x=input('entrez un nombre')
# x est de type str donc il faut mettre pour int pour pouvoir le manipuler 
# input retourne une chaîne de caratèrer
x=25
ville='Paris'
message='La température à {} est de {} degC'.format(ville,x)
message=f"La température à {ville} est de {x} degC"
print(message)
# format facilite l'intégration des variable dans une chîne de caractère. Il rend les trucs dynamique
# on peut utiliser cette fonction pour accéder à certaines clés des dico dans une boucle for

"""fonction open"""
f=open('fichier.txt','w')
f.write('bonjour')
f.close
# mode écriture
f=open('fichier.txt','r')
print(f.read())
# mode lecture
with open('fichier.txt','r') as f:
    f.read()
# une fois qu'on fait ça, le fichier se ferme automatiquement par Python 
# f représente le nom de la variable qui contient le fichier ouvert
with open('fichier.txt','w') as f:
    f.write(str([i**2 for i in range(10)]))
with open('fichier.txt','w') as f:
    for i in range(10):
        f.write(f"{i}^2 = {i**2}\n")
with open('fichier.txt','r') as f:
    f.read()
with open('fichier.txt','w') as f:
    f.write(str([f"{i}^2 = {i**2}\n" for i in range(10)]))

