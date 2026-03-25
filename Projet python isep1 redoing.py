# -*- coding: utf-8 -*-
"""
Created on Thu Jul 24 15:57:20 2025

@author: karel
"""
                """A-Récursivité"""
def produit_rec(n):
    if n>0:
        resultat=n*produit_rec(n-1)
    else:
        resultat=1
    return resultat
print(produit_rec(4))       

                    """"Numpy"""
import numpy as np                    
# 1.	Écrire un programme qui produit un tableau à une dimension avec 100 éléments qui sont les nombres pairs entre 2 et 200
Tab=np.ones((1,100))
for i in range(0,199,2):
    Tab[0,int(i/2)]=i+2
Tab
# 2.Créez un tableau NumPy de taille 10X10 qui représente la table de multiplication
Tabmult=np.array([0,1,2,3,4,5,6,7,8,9])
Tabmult.shape
Tabmult.reshape((Tabmult.shape[0],1))
A=np.ones((10,10))
for i in range(10):
    A[:,i]=Tabmult*(i+1)
A.shape
# 3.À partir du tableau de la table de multiplication de la question 2, affichez que les diagonales (c'est-à-dire uniquement les nombres 1, 4, 9, 16 et ainsi de suite). Utilisez le masque booléen.
A1=np.sqrt(A)
A2=np.ones((10,10))
for i in range(10):
    A2[:,i]=i+1
A2
A3=A1==A2
A3
A4=A[A3]
A4
# 4.Construisez un tableau de 10 entiers sélectionnés au hasard (entre 1 à 100) et affichez uniquement les nombres impairs.
T=np.random.randint(1, 100, 10)
I=T%2!=0
T=T[I]
T
# 5.Construisez un tableau de 10 entiers sélectionnés au hasard (entre 1 à 100) et trouvez le plus petit nombre supérieur à 50
T=np.random.randint(1, 100, 10)
K=T>50
T=T[K]
T.argmin(axis=0)
T.min(axis=0)
T
# 6.Construisez un tableau de 10 entiers choisis au hasard (entre 1 à 100) et trouvez les cinq plus grands nombres.
T=np.random.randint(1, 100, 10)
T.argsort()
T[T.argsort()][-5:]





















