# -*- coding: utf-8 -*-
"""
Created on Thu Aug  7 15:40:42 2025

@author: karel
"""
# =============================================================================
# le K-means clustering:
# =============================================================================
    
""" chaque point du dataset est affecté au cluster(groupe) du centroîde le plus proche
Puis on déplace chaque centroide au centre de son cluster et on cointinue jusqu'à ce que les 
centroides convergent vers une postiion d'équilib. 
L'algo cherceh à minimiser une fonction coût appelé inertia qui représente la distance entre les points
d'un cluster et le centre de ce dernier ce qui correspond à peu de chose près à la variance 
"""
import matplotlib.pyplot as plt
# génération de données
from sklearn.datasets import make_blobs
X,y=make_blobs(n_samples=100,centers=3,cluster_std=0.8)
plt.scatter(X[:,0],X[:,1])
plt.show()
from sklearn.cluster import KMeans
model=KMeans(n_clusters=3)
# il y ad'autres param_ètres mais mieux vaut ne pas toucher car les para par défaut sont bons
model.fit(X)
model.labels_
# comment sont classé nos diff échantillons
model.predict(X)
# comment sont classé nos diff échantillons

plt.scatter(X[:,0],X[:,1],c=model.predict(X))
plt.show()
model.cluster_centers_
# position de nos centroides: ndarray (3,2) car on a 3 centroid et 2 variables 
X.shape=(100, 2)
y.shape
plt.scatter(X[:,0],X[:,1],c=model.predict(X))
plt.scatter(model.cluster_centers_[:,0],model.cluster_centers_[:,1],c='r')
plt.show()

model.inertia_
# sommme des disatnces entre les pts d'un cluster et le scentroide, l'unité dépend de celle des données que vous zavez 
model.score(X,y)
# =-model.inertia_
# on peut l'utiliser en tant que transofrmer; fonction qui retourne la distance entre chaque point d'un cluster 
# et son centroide

# COMMENT SAVOIR LE NB DE CLUSTER A AVOIR? 
inertia=[]
K_range=range(1,20)
for k in K_range:
    model=KMeans(n_clusters=k)
    model.fit(X)
    inertia.append(model.inertia_)

plt.plot(K_range,inertia)
plt.xlabel('Nb cluster')
plt.ylabel('inertia')
plt.show()
# la zone de coude indique le nb de cluser optimale, celui qui permet de réduire au max le cout
# du modèle tout en maintenat un NOMBRE RAISONNABLE de cluster; en effet, si le but est tout 
# simplement de minimiser, la f cout, il suffit de créer autant de cluster qu'on a de points '

# AUTRES: Agglomeratives Clustering, DBSCAN
""" le K-Mean clustering est efficace quand on veut trier des données, des photos, des images, des
documents, des tweets, si on veut segmenter des entreprises, """

# =============================================================================
# LA DETECTION D'ANOMALIE
# =============================================================================

# détercter les échantillons du dataset dont les caractéristiques sont trop éloigné de celles des autres
"""Pour ce faire, on utilise isolation forest: on effectue une série de splits aléatoires 
et on compte le nbre de split aléatoire qu'il faut effectuer pour pouvoir isoler nos 
échantillons. plus le nbre est petit, plus il y a  de chance qu'il y ait une anomalie """

X,y=make_blobs(n_samples=50,centers=1,cluster_std=0.8)
plt.scatter(X[:,0],X[:,1])
plt.show()

from sklearn.ensemble import IsolationForest
model=IsolationForest(contamination=0.1)
# taux de contamination= % de données qu'on désire filtrer
model.fit(X)
plt.scatter(X[:,0],X[:,1],c=model.predict(X))
plt.show()
# fraude bancaire, défaillance technique dans une usine, comportement anormal sur une cam de surve
# ou les outliers qu'on désire néttoyer

from sklearn. datasets import load_digits
digits=load_digits()
images=digits.images
X=digits.data
y=digits.target
print(X.shape)
plt.imshow(images[40])
plt.show()

# On veut enlever les chiffres mal écrits
model=IsolationForest(random_state=0,contamination=0.02)
model.fit(X)
model.predict(X).shape
# tableau avec uniquement des 1(bon) et des -1(anomalies)
outliers=model.predict(X)==-1
# tableau booleen 
images[outliers]
plt.imshow(images[outliers][1])
plt.title(y[outliers][1])
plt.show()

# AUTRE: LOCAL OUTLIER FACTOR
""" l'algorithme repose sur les voisins les plus proches. il utilisenla novelty detection, cad 
la détectiin d'anomalies futures ainsi que la outlier detection"""

# ACP
""" le principe est de projeter nos données sur des Axes appelés Composantes Principales
en cherchant à minimiser la distance entre nos points et leurs projection
Ce faisant on réduit la dimension du dataset tout en préservant au maximun la variance de nos
données""" 
import numpy as np
from sklearn.decomposition import PCA
model=PCA(n_components=10)
model.fit_transform(X)
# n_components nbre de dimension sur lesquels on veut projeter 
# mais comment les choisir
""" il y a 2 cas possible
-on cherche à visualiser nos données dans un esapce 3D ou 2d, dans ce cas,n_components=2ou3
-l'autres est celui dans lequel on cherche à compresser les données pour accélérer l'apprentissage
sur des tâches de régression ou de classification. Pour ce faire, il faut choisir le nb de composantes 
de sorte à préserver entre 95 et 99% de la variance des données. 
Plus on réduit la dimension des données, plus on pert en variance """

# Visualisation
X.shape
model=PCA(n_components=2)
X_reduced=model.fit_transform(X)
X_reduced.shape 
plt.scatter(X_reduced[:,0],X_reduced[:,1],c=y)
plt.colorbar()
plt.show()

""" pour comprendre l'annotation des axes, il faut comprendre le contenu de nos deux composantes"""
model.components_.shape
# (2,64), on a cela car chaque composante est une combinaison linéaire des 64 variables 

# Compression
model=PCA(n_components=64)
X_reduced=model.fit_transform(X)
model.explained_variance_ratio_
# on commence par mettre comme n composante, le nbre de variables
# donne le pourcentage de variance préservé par chaque composante
plt.plot(np.cumsum(model.explained_variance_ratio_))
plt.show()
# visualiser l'évolution de la variance en fonction du nombre de dimensio
np.argmax(np.cumsum(model.explained_variance_ratio_)>0.99)
# chercher l'index à partir duquel la variance est sup à 99
# on refais le modèle avec 40 comme nbre de composante et là on est sur de retenir 99% de variance
X_recovered=model.inverse_transform(X_reduced)
plt.imshow(X_recovered[0].reshape((8,8)))
plt.show()
# on retrourne les données compressées et on affiche le premier sur un graphique 8 pixel sur 8

model=PCA(n_components=0.99)
# au lieu de mettree le nbre de colposante; on peut metrre le pourcent 
X_reduced=model.fit_transform(X)
X_recovered=model.inverse_transform(X_reduced)
plt.imshow(X_recovered[0].reshape((8,8)))
plt.show()

model=PCA(n_components=0.99).fit(X,y)
model.n_components_
# on voit le nbre de composante nécessaire pour atteindre 99% de variance 

# POINTS IMPORTANTS
""" TOUJOURS STANDARDISER LES DONNEES AVANT DE LES UTILISER DANS PCA
CONCU POUR LES VARIABLES CONTINUES
PAS EFFICACE SUR LES DATASETS NON LINEAIRE"""


























