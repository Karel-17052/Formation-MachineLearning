# -*- coding: utf-8 -*-
"""
Created on Wed Jul 23 10:17:38 2025

@author: karel
"""
import numpy as np
np.random.seed(0)
A=np.random.randint(0,10,[3,2])
A
B=np.ones((3,1))
A+B
# le broadcasting c'est le fait d'étendre le shape d'une matrice 
""" mais ça ne focntionne pas tout le temps. IL y a des règles 
chaqune des colonnes et des lignes doivent être égales de façon respective
Si on a une différence, c'est que la dimension respective elle est égale à  1
A=(2,2) B=(2,2) ça marche 
A=(2,3) B=(2,2) ça marche  pas il y a une diff au niveau des colonnes 
A=(2,3) B=(2,1) ici ça marche et le broadcasting peut s'effectuer car le 1 est étendu à 3'
A=(2,3) B=(3,1)
la meilleure méthode pour réussire le broadcasting est d'écrire les dim et de voir si ça colle"""
A=np.random.randint(0,10,[3,1])
B=np.random.randint(0,10,[1,4])
A+B

""" il faut se méfier. En effet, si on a un tbaleau qui a come shape(3,) et un autre avec (4,1) alors le
broadcasting marche. Le 3 du premier est considéré par python comme le nbre de colonne . """
A=np.array([1,2,3])
A.shape
A.reshape((A.shape[0],1)).shape
A.reshape((A.shape[0],1))
 # C'EST POURQUOI IL FAUT TOUJOURS REDIMENSIONNER NOS TABLEAUX AVEC RESHAPE

                        """Correction"""
np.random.seed(0)
A=np.random.randint(0,100,[10,5])
S=(A-A.mean(axis=0))/A.std(axis=0)
S.mean(axis=0)
S.std(axis=0)
# le broadcasting agit ici donc et heureusementr pour nous car A.mean(axis=0 est de shape(5,) donc de 5 colonnes 





























