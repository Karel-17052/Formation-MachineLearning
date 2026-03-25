# -*- coding: utf-8 -*-
"""
Created on Tue Jul 22 18:53:19 2025

@author: karel
"""

import numpy as np
np.random.seed(2)
A=np.random.randint(0,10,[25,3])
A
print(A.sum())
print(A.sum(axis=1))
# l'axe 0 est l'axe verticale et 1 c'est l'horitzontal
A.cumsum()
print(A.prod(axis=1))
A.cumprod()
print(A.min(axis=0))
print(A.cumsum(axis=1))
# ceci peut être efficace pour les fre=équences cummulées croissantes ou  décroissante 
print(A.argmin(axis=0))
# position du minimum suivant les colonnes 

# argsort retourne la façon dont il faut placer les index afin de trier notre tableau soit dans l'ordre coissant ou décroissant
                    """fonction mathématique"""
np.exp(A)
np.log(A)
np.sinh(A)
# ça met la fonction pour chaque case 
                        """Statistique"""
A.mean()
A.mean(axis=1)
A.std()
A.var
np.corrcoef(A)
print(np.corrcoef(A).shape)
""" Matrice de corrélation . Ca donne la corrélation entre les lignes de la matrice
    L1   L2   L3   
L1 L1L1  L1L2 L1L3 
L2
L3

c'est une matrice carrée de taille A.shape[0]"""
np.unique(A,return_counts=True)
# il retourne 2 tableau l'un contant les valeurs du tableau et l'autre le nbre de répétitions pour
# chacune de ces entités. 
values,counts=np.unique(A,return_counts=True)
values
counts
counts.argsort()
# donne un tableau de différents index qui correspondent au tri dans l'ordre croissant
values[counts.argsort()]
# réordonne le tableau values suivant ces index. Le nombre qui apparait à la fin est celui l plus fréquent 
print(A.max(axis=0))
for i,j in zip(values[counts.argsort()],counts[counts.argsort()]):
    print(f'la valeur {i} apparait {j} fois')
    
                        """NAN Correction"""
                        
A=np.random.randn(5,5)
A[0,2]=np.nan
A[4,3]=np.nan
A
# nan= not a nomber
A.mean() 
# ça fonctionne pas 
np.nanmean(A)
np.nanstd(A)
    # CALculer en ignorant les nan
np.isnan(A)
# retourne un tableau rempli de boolléen. Si c nan ca met True, si non, false 
np.unique(A,return_counts=True)   
# permet de repérer facilement les nan. Plus efficace que la méthode précédente  
np.isnan(A).sum()    
    # plus EFFICACE. Ca retourne directemnt le nbre de nan 
np.isnan(A).sum()/A.size
# voir le pourcentage de nan ds le tableau 
A[np.isnan(A)]=0
A
# CORRECTION. Puisque c'est un masque que isnan renvoir, on applique une nouvelle valeur 

                        """Algèbre linéaire"""
A=np.ones((2,3))
(A-2)/2
B=np.ones((3,2))
A
A.T
# transposée
A.T.shape
A.dot(B) 
#produit matriciel
A=np.random.randint(0,10,[3,3]) 
np.linalg.det(A)  
 #déterminant 
np.linalg.inv(A)
   # inverse 
np.linalg.pinv(A)
#pseudo inverse
np.linalg.eig(A)
# retourne 2 tableaux. L'un contenant les valeurs propres et l'autress les vecteures propres

 # exo
"""standardiser la matrice: mettre sur une mm evchelle toutez les diffférents 
colonnes, lignes du data set
standardisez chaqune colonne du tableau 
chaque colonne doit avoi pour moyene 0 et écarttype 1 
"""
np.random.seed(0)
A=np.random.randint(0,100,[10,5])
A
moyennecolone=A.mean(axis=0)
A.mean(axis=0).shape
ecarttype=A.std(axis=0)
for i in range(A.shape[1]):
    A[:,i]=(A[:,i]-A.mean(axis=0)[i])/A.std(axis=0)[i]
A
A.mean(axis=0)
A.std(axis=0)


                    """correction"""
from scipy import misc
import matplotlib.pyplot as plt
face=misc.face(gray=True)
plt.imshow(face,cmap=plt.cm.gray)
plt.show()
type(face)
face.shape
longueur=int(face.shape[0]*1/4)
Largeur=int(face.shape[1]*1/4)
Zoom=face[longueur-1:3*longueur+1,Largeur-1:3*Largeur+1]
Zoom.shape
plt.imshow(Zoom,cmap=plt.cm.gray)
plt.show()
Zoom[250<Zoom]=255
Zoom[Zoom<50]=0

""" au lieu de mettre 3/4, on peut considerer -1/4 cad qu'on se déplace en sens inverse 
comme sur une droite euclidienne 
pour la divison, mettre face.shape[0]//4 en cas de nbre à virgule, il retourne la partie entière)

on peut faire de telle sorte à diminuer le poids de l'image sur le '*
disque dur sans diminuer la qualité:"""
face=face[::3,::3]
face
partie







 
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    





