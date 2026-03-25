# -*- coding: utf-8 -*-
"""
Created on Tue Jul 22 15:26:38 2025

@author: karel
"""
                """un package puissant en ML: le tableau à n dimension
                            ND array"""
""" le tableau à 1 dimension resssemble à une liste. il est comparableà une séquence avec des index et tout 
ca. La diff c'est que le tab numpy prend moins de place en mémoire et donne accès à plus de méthode
dans un tab à 2D on peut stocker les pixel d'une image. dans chaque case du tableau, on peut 
stocker la valeur du pixel allant de 0 à 255: 0pour le noi et 255 le blan
Une image en couleur, si on la prend on peut la décomposer en 3 couches de couleurs: vert bleu et rouge
c'est là qu'on va utiliser des tableaux à 3 dim car sur chaque couche, vert bleu et rouge,on aura une 
valeur du pixel différente et c'est lorsqu'on assemble ces 3 couches ensemble qu'on obtinet
 la couleur finale '
"""

                            """CONSTRUCTEUR"""
# un attribut du tableau est ndim

# l'attribut shape donne un tuple. INFORMATION IMPORTANTE
# donc pour accéder au nbre de ligne: shape[0] et colonne shape[1]
import numpy as np
A=np.array([1,2,3])                           
A.shape
B=np.zeros((2,3))
# on initialise avec des 0 et on met le shape. ATTENTION c'est un tuple
C=np.ones((3,2))
C.size
# size c'est l'nvergure du tableau et shape, c'est sa forme
np.random.seed(1)
A=np.random.randn(3,4)
A.shape
# dans l'argument de random.randn n'est pas un tuple. Par ailleurs, les nombres sont aléatoire et distribués selon la loi noirmale centrée en 0
# la fonction seed pour fixer l'aléatoire. Pour chager, changer la graine le chiffre à l'intérieur
"""Tout ceci pour initialiser le tableau"""
np.eye(4)
# matrice identité 
C=np.linspace(0,7,49)
C.shape
"""linspace(début,fin,quantité): le nombre qui débute la matice, celui qui la ternime et 
le nbre d'éléments de la matrice"""
D=np.arange(0,10,1.5)
D
"""constructeurs important pour les graphiques sur matplolib(axes des abscisses)"""

C=np.linspace(0,7,5,dtype=np.float16)
C
C=np.linspace(0,7,5,dtype=np.int16)

 """On peut choisir le nbre de bytes que la donnée doit occuper. Il y va de la précision et de la rapidité
 dans n'importe quel constructeur, on peut le mettre 
 IMPORTANT souvent pour que les modèles soient performants, il faut manipuler le type de donnée 
qui est dans le tableau """

                                    """Manipulation"""
A=np.zeros((3,2))
print(A)                                    
B=np.ones((3,2))
C=np.hstack((B,A))
C
# C=np.hstack((B,A))!= np.hstack((A,B))
# il faut que shape[0]deA=shape[0]deB. Ne pas oublier de mettre les a et b entre parenthese
D=np.vstack((A,B))
D
# il faut que shape[1]deA=shape[1]deB. Ne pas oublier de mettre les a et b entre parenthese
"""Utile dans la régression linéaire, si on veut ajouter une colonne de biais. on utilise hstack
dans laquelle on fait passer la matrice et la colonne de biais"""
D=np.concatenate((A,B),axis=0)
D
# axix=O vstack axis=1 hstack. Axis =0 c'est comme si on ajoute des lignes. et 1 on ajoute les colonnes 
# pour des tab en 3 dim, passer à axis =2 ce qui n'est pas possible avec hstack vstack 
D=D.reshape((3,4))
D
print(D.shape)
# argument un taple
A=np.array([1,2,3])
A=A.reshape((A.shape[0],1))
A
A.shape
# c'est mieux d'afficher le 1 avec reshape
D.ravel().shape
# La méthode ravel applati le tableau 
E=D.ravel()
E.reshape((E.shape[0],1)).shape

# exo
def initialisation(m,n):
    E=np.random.randn(m,n)
    U=np.ones((m,1))
    M=np.concatenate((E,U),axis=1)
    return M
initialisation(4,5)





































