# -*- coding: utf-8 -*-
"""
Created on Wed Jul 23 21:47:02 2025

@author: karel
"""

"""SCATTER CLASSIFICATION"""
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
iris=load_iris()
"""ce dataset contient 150 exemples de fleurs d'iris répartis en 3 classes et on dispose de 4 variables
 pour prédire de quelle classe il s'agit. Les variables sont la longeiur et la largeur du sépal
 la longeiur et la largeur du pétal"""
x=iris.data
y=iris.target
names=list(iris.target_names)
print(f'x contient {x.shape[0]} exemples et {x.shape[1]} variables')
print(f'il y a {np.unique(y).size} classes')
# graphique de classification
plt.scatter(x[:,0],x[:,1],c=y,alpha=0.5,s=100)
plt.xlabel=('longeur sépal')
plt.ylabel=('largeur sépal')
plt.show()
# alpha c'est pour jouer sur ka transparence. S la taille; on colore avec la target pour voir les classes
plt.scatter(x[:,0],x[:,1],c=y,alpha=0.5,s=x[:,2]*100)
plt.xlabel=('longeur sépal')
plt.ylabel=('largeur sépal')
plt.show()
""" On joue sur la taille des points avec une variable du phénomène.PLus le point es grand,
 plus le pétal l'est car la 3e variable est la longueur du pétal. C'est efficace car on visualise 
directement le phénomène """

"""LE GRAPHIQUE 3D"""
from mpl_toolkits.mplot3d import Axes3D
ax=plt.axes(projection='3d')
ax.scatter(x[:,0],x[:,1],x[:,2],c=y)
plt.show()

# on peut visualiser des surfaces ou des fonctions mathématiques qu'on aurait modéliseer
f=lambda x,y:np.sin(x)+np.cos(y)
X=np.linspace(0,5,100)
X.shape
Y=np.linspace(0,5,100)
X, Y=np.meshgrid(X, Y)
Z=f(X, Y)
Z.shape
ax=plt.axes(projection='3d')
ax.plot_surface(X, Y, Z, cmap='plasma')
""" meshgrid permet de créer des grilles de coordonnées à partir des vecteur d'entrée. 
E lle peut prendre deux ou plusieurs tableaux unidimensionelles représentant les coordonnées d'un
espace et renvoyer des tableaux 2D ou 3D contenant toutes les combinaisons possibles de 
ces coordonnées"""
# ici, 2 tableau 2D de dim 100*100 ont été renvoyé et stocké dans X Y

"""HISTOGRAMME"""
plt.hist(x[:,2])
plt.show()
plt.hist(x[:,0],bins=30)
plt.show()
# modifier le nbre de sections
plt.hist(x[:,0],bins=30)
plt.hist(x[:,1],bins=30)
plt.show()
# créer deux histogrammes en mm temps 
# on peut faire des hist en deux d pour voir la distribution des données lorsqul'elle suivent 2 variables
plt.hist2d(x[:,0],x[:,1],cmap='Blues')
plt.xlabel('longueur sépal')
plt.ylabel('largeur sépal')
plt.colorbar()
plt.show()
# interprétation: il ya 10 fleur qui ont une longeur der sépal d'environ 6,5 et de largeur 3
# la barre de couelur donne les effectifs

"""les histogrammes sont utiles dans l'analyse d'une image """
from scipy import misc
import matplotlib.pyplot as plt
face=misc.face(gray=True)
# plt.imshow(face,cmap=plt.cm.gray)
plt.hist(face.ravel(),bins=255)
plt.show()
""" on a importer l'image depuis scipy, on l'a enréguster dans un tableau numpy appelé face
 On applati face avec la fonction ravel
 on remarque une majorité de pixel qui sont entre 100 et 150, très peu qui sont très blanc et
 pas mal de pixel qui sont noirs"""
 
 """ CONTOUR PLOT"""
 """ Il sont utiles quand on veut visualiser un modèle qui occupe 3 dimensions en vue de dessous"""
plt.contour(X, Y, Z, 20, colors='black')
plt.show()
# on pourra atteindre le maximum en atteignant le creux des cerceaux en trait pleins et le min celui de ceux en traits discontinus
plt.contourf(X, Y, Z, cmap='RdGy')
plt.colorbar()
plt.show()
# avec ça, on comprend les valeurs de nos différents gradients sur notre contour plot
""" avec le contour plot, à mesure qu'on s'approche du centre avec des valeurs de plus en plus 
grande, on vas vers le maximu et quand on  y tend vers des valeurs de plus en plus petites,on 
tend vers un minimum"""

                                """imshow"""
                                
plt.imshow(A<5)
plt.colorbar()
plt.show()
""" la fonction imshow permet d'afficher n'importe quel tableau numpy; face est un tableau de pixel
On peut afficher des matrices de corrélation. On pourra analyser un problème d'optimisation en mettant 
tous les chemins possibles dans une matrice on peut visualiser un masque avant de s'en servir dans du 
booléan indexing """

A=np.corrcoef(x.T)
plt.imshow(A, cmap='Blues')
plt.colorbar()
plt.show()
"""ici, on vezut les corrélations entre les colonnes c'est pour cela qu'on utilise la transposée
i lne faut pas oubkier la barre de couleur car sans elle le tableau ne peut être interprétées"""
 
                                    """Correction"""
dataset={f'expérience{i}':np.random.randn(100,3) for i in range(4)}
dataset
def graphique(data):
    n=len(data)
    plt.figure(figsize=(12,10))

    for k,i in zip(data.keys(), range(n)):
        plt.subplot(4,1,i+1)
        plt.plot(dataset[k],label=k)
        plt.title(k)
        plt.legend()
        
    plt.show()
graphique(dataset)    

# exo
Var=['longueur sépal','largeur sépal','longeur pétal','largeur pétal']
dataset={Var[i]:x[:,i] for i in range(4)}
dataset
def graphique(data):
    n=len(data)
    plt.figure(figsize=(12,10))
    for k,i in zip(data.keys(), range(n)):
        plt.subplot(4,1,i+1)
        plt.plot(dataset[k],label=k)
        plt.title(k)
        plt.legend()
    plt.show()
graphique(dataset)    























