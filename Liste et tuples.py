# -*- coding: utf-8 -*-
"""
Created on Tue Jul 22 12:46:16 2025

@author: karel
"""

# =============================================================================
# Listes et tuples
# =============================================================================
liste_1=[1,2,3,4]
ville=['bruxelles','londrs','amsterdam']
liste=[liste_1,ville]

"""INDEXING"""

print(ville[1])
print(liste[liste_1[0]])
# PUIsque dans liste_1 il ya des nombres alors l'indexation est facile; sI on mettait ville c'est dohi
print(ville[-1])
# dernier élément de la liste pour l'avant dernier -2 ainsi de suite

"""SLICING"""

liste[début:fin:pas] 
print(ville[0:2:1]) #les 2 premiers éléments de la liste. autrement, du début au 2e élém
print(ville[:2:1])
# quand on veut commencer depuis le début on ne met pas l'index 0 en pratique 
print(ville[:2:1])
# quand on veut aller jusqu'à la fin on ne met pas l'index de la fin.
print(ville[:])
print(ville[::-1])

prenom='Nicolas'
print(prenom[:3]) #3premiers éléments de la chaîne de caractère.
print(prenom[3]) #4e lettre du mot
# cette méthode s'applique aussi sur les string
ville[0]='Dublin' #cette méthode permet de modifier les listes 
print(ville)

"""méthodes"""
ville.append('Paris')
# ajouter un élément en fin de liste
ville.insert(0, 'Madrid')
# ajouter un élément à une place bien déterminée 
ville_AOF=['Dakar','Gorée','Rufisque','St Louis']
ville.extend(ville_AOF)
# pour ajouter une autre liste à notre liste 
len(ville)
# compter le nbre d'éléments de la liste
ville.sort()
ville.sort(reverse=True)
# Trier par ordre croiss ou décroiss
ville.count('Paris')
par=['Paris','Paris','Dakar']
ville.extend(par)
ville.count('Paris')
# compter le nbre d'occurence d'une modalité 
if 'Barça'in ville:
    print('oui')
else:
    print('non')
    # pas besoin de mettre les is in ou je ne sais quoi. La condition sur le if renvoie un booléen 
for i in ville:
    print(i)
    # classique

for index,valeur in enumerate(ville):
    print(index,valeur)
# faire sortir les éléments avec leur index  
for a,b in zip(ville,liste_1):
    print(a,b)
# utiliser la boucle for avec 2 listes en parallèle ca prend la taille de la boucle la plus petite

                                """correction fibonnacci"""
def fibonnacci(n):
    a=0
    b=1
    while a<n:
        print(a)
        a,b=b,a+b
# exo

def fibonnacci(n):
    A=[]
    a=0
    b=1
    while a<n:
        A.append(a)
        a,b=b,a+b
    print(A)
fibonnacci(4)       
                                    """liste comprehension"""
listevide=[]
for i in range(10):
    listevide.insert(0,i**2)
print(listevide)
# liste des carrées de 0 à 9
liste_des_carrés=[i**2 for i in range(10)]
print(liste_des_carrés)
""" raison
c'est moins long
ça fait plus python
le processus de création se fait plus rapidemeent
pour le démontrer on va mesurer le temps d'exécution du code"""
import time
start=time.time()
listevide=[]
for i in range(10):
    listevide.insert(0,i**2)
print(listevide)
end=time.time()
print(end-start)
# liste des carrées de 0 à 9
start=time.time()
liste_des_carrés=[i**2 for i in range(10)]
print(liste_des_carrés)
end=time.time()
print(end-start)

liste_3=[[i for i in range(3)] for j in range(4)]
liste_3

liste_3=[[i+j for i in range(3)] for j in range(4)]
liste_3
# list comprehension
                                      """dic comprehension"""
prenoms=['Bachir','Mo','Djibril','Ghazali']
dico={index:valeur for index,valeur in enumerate(prenoms)}
dico

age=[15,16,34,60]
dico2={prenom:âge for prenom,âge in zip(prenoms,age)if âge>30 }
dico2
# créer un dico à partir d'une liste avec les méthodes enumerate et zip
""" la technique de comprehension peut se résumer comme suit: 
    do this for this collection in this condition or if this condition is satisfied"""
                                
                                    """tuple comprehension"""
tuple_1=tuple((i**2 for i in range(10)))
tuple_1
# without tuple at the beginning, the code will not run
# exo
classeur={'positif':[],'négatif':[]}
def trier(classeur,nombre):
    if nombre>=0:
        classeur['positif'].append(nombre) #ce faisant,on accède à la clé de la liste des positifs donc on peut utiliser la méthode append
    else:
        classeur['négatif'].append(nombre)
    print(classeur)
    
trier(classeur,-2)
# exo
dico2={k:k**2 for k in range(21)}
dico2

