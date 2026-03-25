# -*- coding: utf-8 -*-
"""
Created on Tue Jul 22 16:38:24 2025

@author: karel
"""
# en naviguant sur un tbaleau, il faut naviguer sur un axe à la fois. 
import numpy as np
np.random.seed(0)
C=np.random.randn(3,3)
C
C[0,0]=3
print(C[0,0])
# première ligne, première colonne
print(C[:,0])
# toute la première colonne
print(C[0,:])
# toute la première ligne
print(C[:,-2:])
# 2 dernières colonnes
B=np.zeros((4,4))
B[1:3,1:3]=2
B
# pour le début, on met l'index normal dans le langage python et le fin, on met le numéro du langage python+1
C=np.zeros((5,5))
C[::2,::2]=1
C
# Pour mettre le pas il faut mettre les : apres les premiers : signifiant tout
A=np.random.randint(0,10,[5,5])
A
# un tableau d'entiers de dimension 5,5
A<5
# booléan indexing True si la valeur d'une case est inférieure à 5. False sinon
A[A<5]=10
A
# tout ceux qui sont inférieur à 5 maintenant prennet la valeur 10
# Ca peut serivr dans le nettoyage de la base de donnée 
A[(A<5)&(2<A)]=10
# on peut mettre plusieurs conditions dans le masque booléen 
A=np.random.randint(0,255,[1024,720])
A
A[200<A]=255
A
# ca permet de filtrer les pixels. Par exemple pour un pixel de valeur supérieur à 200, on considère
 # que c'est un pixel blanc

# on peut filtrer les données d'un tableau ayant la mm dim
F=A[A<5]
F
F.shape
B=np.random.randint(0,10,[5,5])
B
F=B[A<5]
F
""" les données de B ont été sélectionnées grâce au booléan indexing qui provient du masque de A
 cad que B et A ayant le mm format, le masque sélectionne les endroits de B où se trouve 
 les true de A"""
 
 # exo 
from scipy import misc
import matplotlib.pyplot as plt
face=misc.face(gray=True)
plt.imshow(face,cmap=plt.cm.gray)
plt.show()
type(face)
face.shape
 # zoomer de 1/4 vers le milieur de la photo
""" utiliser les dim
 les enrégistrer dans des variables 
 utiliser ces var dans les techniques de slicing
 augmenter la luminosité des pixels qui sot  au delà d'une certaine luminausité
 réduire la luminosité de celles qui sont très très sombres pour cela use le boolean indexing"""
 
longueur=int(face.shape[0]*1/4)
Largeur=int(face.shape[1]*1/4)
Zoom=face[longueur-1:3*longueur+1,Largeur-1:3*Largeur+1]
plt.imshow(Zoom,cmap=plt.cm.gray)
plt.show()
Zoom[250<Zoom]=255
Zoom[Zoom<50]=0


