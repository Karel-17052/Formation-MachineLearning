# -*- coding: utf-8 -*-
"""
Created on Sat Aug 16 07:54:25 2025

@author: karel
"""

"""
Si la taille du data set dépasse 100 000 points: 
    -si ce sont des images,sons, texte:réseaux de neurones, SGDRegressor,SGDClassifier
si non
    -si im,son,texte: réseaux neuronaux
    -si non 
        -si données normales:LinearRegression, LassoRegression,RidgeRegresion,LinearSum,LogisticReg
         Vaives Bayes
        -sinon:
            -Si catégories: Arbre de déision
            -si non:SVM,KNN"""