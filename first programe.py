# -*- coding: utf-8 -*-
"""
Created on Fri Jun  6 15:34:49 2025

@author: karel
"""
# =============================================================================
# Importation des modules nécessaires
# =============================================================================
import numpy as np
from sklearn.datasets import make_regression
import matplotlib.pyplot as plt

# =============================================================================
# Data set
# =============================================================================
x,y=make_regression(n_samples=100, n_features=1, noise=10)
# 100 est le nbre de lignes, 1 caractéristique, bruit=10
nuagept=plt.scatter(x,y)
plt.show()
# afficher le nuage de points relatif au jeu de données
print(x.shape)
y=y.reshape(y.shape[0],1)
print(y.shape)
# on vérifie les dimensions de nos matrices de départ. On redimensionne y en appelant y.shape[0] le nombre de lignes de y
X=np.hstack((x,np.ones(x.shape)))
print(X.shape)
print(X)
# je crée la matrice X de dimension n+1 ici 2 ettention au nbre de parenthèses de hstack
theta=np.random.randn(2,1)
print(theta.shape)
print(theta)
# on cré un vecteur theta de dimension 2x1

# =============================================================================
# Le modèle
# =============================================================================
def model(X,theta):
    return X.dot(theta)
# on crée la fonction du modèle
print(model(X, theta))
# on teste le modèle
plt.scatter(x,y)
plt.scatter(x, model(X, theta))
plt.show()
# on affiche le nuage résulant du modèle et le nuage initial
# =============================================================================
# Fonction coût
# =============================================================================
def fonction_coût(X,y,theta):
    m=len(y)
    return (1/2*m)*((model(X, theta)-y).T).dot(model(X,theta)-y)
print(fonction_coût(X,y,theta))
print(np.shape(fonction_coût(X,y,theta)))
# on vérifie que la focntion coû renvoie bien une matrice réduit à un seul élément

# =============================================================================
# Gradient et descente de gradient 
# =============================================================================
# gradient
def gradient(X, theta,y):
    m=len(y)
    return (1/m)*X.T.dot(model(X, theta)-y)
print(np.shape(gradient(X, theta, y)))
# la fonction gradient bien défini avec comme shape(n+1)x1
# descente de gradient
def descente_gradient(X,y,theta,taux_dapprentissage,nombre_d_itération):
    historique_coût=np.zeros(nombre_d_itération)
    for i in range(0,nombre_d_itération):
        theta=theta-taux_dapprentissage*gradient(X, theta, y)
        historique_coût[i]=fonction_coût(X, y, theta)
    return theta,historique_coût

# =============================================================================
# Entrainement du modèle/ Machine learning
# =============================================================================
theta_final,historique_coût=descente_gradient(X, y, theta, 0.01, 1000)
prediction=model(X, theta_final)
plt.scatter(x,y)
plt.scatter(x,prediction)  
plt.show()
# =============================================================================
# Courbe d'apprentissage
# =============================================================================
plt.plot(range(1000),historique_coût)
plt.show()











