# -*- coding: utf-8 -*-
"""
Created on Sat Aug  2 22:05:24 2025

@author: karel
"""

# il ne faut jamais évaluer la performance d'un modèle sur les même données qui ont servi à son 
# entrainememnt car c'est trop facile puique'elle a déjà vu ces données

# c'est pour cela qu'on divise les données en deux parti: trainset et testset
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
iris=load_iris()
iris
X=iris.data
y=iris.target
print(X.shape)
plt.scatter(X[: ,0], X[:,1], c=y,alpha=0.8) 
plt.show()
unique, counts = np.unique(iris.target, return_counts=True)
unique
counts
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test=train_test_split(X,y, test_size=0.2)
print('Train_set:',X_train.shape)
print('Test_set:',X_test.shape)
# test_size définit le pourcentage de données POUR X_TEST et y_Test
plt.figure(figsize=(12,4))
plt.subplot(1,2,1)
plt.scatter(X_train[: ,0],X_train[: ,1],c=y_train, alpha=0.8)
plt.title('Train  set')
plt.subplot(1,2,2)
plt.scatter(X_test[: ,0],X_test[: ,1],c=y_test, alpha=0.8)
plt.title('Test  set')
plt.legend()
plt.show()

# quand on use train_test_split, le data set est mélangé de façon aléatoire avant d'être distribué
 #on peut contrôler l'aléatoir en fixant =la fonction random_state sur un nombre comme ci dessous:
X_train, X_test, y_train, y_test=train_test_split(X,y, test_size=0.2, random_state=5)

from sklearn.neighbors import KNeighborsClassifier
model= KNeighborsClassifier(n_neighbors=1)
model.fit(X_train,y_train)
print('Train score: ',model.score(X_train, y_train))
# on trouve une performance de 1 mais cela ne veut pas dire qu'il prédire 100% de ce qu'on lui donnera
# pour trouver le bon score, il faut le cher cher sur les données de test 
print('Test score: ',model.score(X_test, y_test))

"""VALIDATION SET, Améliorer le modèle"""

# Quand  on modifie les valeurs de nos hyperparamètres, on peut avoir une amélioration
# mais ce faisant, le modèl a déjà v u les données de teste donc il nous faut de nouvellles données 
# d'où l'introduction d'une troisème section dans le data set (2e dans le trainset): validationset                                
""" cela consiste à découper un troisième  découpage dans le trainset, on train sur le 
 trainset,
 on test sur le 
validation set pour sélectionner le meilleur modèle puis on le test sur le test set
mais il se peut que la façon dont on a découpé la validation set influe sur les performances 
du modèle. La solution: cross validation
elle permet de diviser le dataset en plusieurs sous data set puis ensuite d'entrainer et de 
tester sur différentes sous-dataset; pour chaque arrangement, on calcul le score et à la fin 
on fait la moyene"""

from sklearn.model_selection import cross_val_score
cross_val_score(KNeighborsClassifier(1),X_train, y_train, cv=5,scoring='accuracy')
# ceci retourne un tableau numpy
cross_val_score(KNeighborsClassifier(3),X_train, y_train, cv=5,scoring='accuracy').mean()
# pour plusieurs valeurs de l'arg de kneogbor ca change donc on test dans une boucle for
val_score=[]
for k in range(1,50):
    score=cross_val_score(KNeighborsClassifier(k),X_train, y_train, cv=5,scoring='accuracy').mean()
    val_score.append(score)
plt.plot(val_score)
plt.show() 
 
# on a pas besoin de cette boucle for car il y a une focntion de scikit learn qui le fait

# VALIDATION CURVE
from sklearn.model_selection import validation_curve
model=KNeighborsClassifier()
k=np.arange(1,50)
# crée un tableau NumPy contenant une séquence d'entiers de 1 à 49 (le 50 est exclu)
train_score,val_score=validation_curve(model, X_train, y_train, param_name='n_neighbors', param_range=k ,cv=5)
""" on fait passer en argument le model, les données d'entrainement, le nom de l'hyperparamètre 
que l'on désire régler dans une chaine de caractère (model= KNeighborsClassifier(n_neighbors=1)
), puis sous forme d'itération on indique les 
diverses valeurs que l'on désire tester pour cet hyper paramètre'
 cv=nbre de découpe dans le cross validation
 cette fonction calcule tout les score pour le trainset et tous les score pour le validationset"""
# il faut veuiller à écrire les param_name et range 
val_score.shape
# on obtient 49lignes pour les 49 valeurs de k et 5 colonnes car chaque coupure du trainset servira
#de validation set
val_score
val_score.mean(axis=1)
# ont fait la moyenne sur chaque ligne donc suivant l'axe1 
plt.plot(k,val_score.mean(axis=1))
plt.show()

plt.plot(k,val_score.mean(axis=1), label='validation')
plt.plot(k,train_score.mean(axis=1), label='train')
plt.ylabel('Score')
plt.xlabel('k')
plt.legend()
plt.show()
# on peut voir le score sur le train set 
# c'est très utile pour déterminer les cas d'overfitting
""" c'est à dire que la mc$=achine a perdu tout sens de généralisation parce qu'elle a cherché à 
trop se perfectionner sur les données du trainset: bon train score,mauvais test score
en cas de kneigbors, on a souvent un overtfitting quand on a un nbre de voisins=1"""

# GridSearchCV
""" il permet de trouver le modèle avec LES meilleurs hyperparamètres en comparants les 
différentes performances de chaque combianaise grâce à la technoque de cross validation"""

from sklearn.model_selection import GridSearchCV
param_grid={'n_neighbors':np.arange(1,20),'metric':['euclidean','manhattan']}
grid=GridSearchCV(KNeighborsClassifier(),param_grid,cv=5)
grid.fit(X_train,y_train)
# on a une grille qui contient plusieurs estimateurs, on entraine cette grille comme s'il 
# s'agissait d'un estmateur en passant les données du train set
grid.best_score_
# Une fois l'entrainement terminé, on peut voir le modèle qui a obtenu le meilleur score
grid.best_params_
# pour voir les meilleurs paramètres
model=grid.best_estimator_
# on suavegarde ce modèle
model.score(X_test, y_test)
"""à ce stade, on peut utiliser une autre mesure pour évaluer la performance de notre modèle:
la confusion matrix: un outils très utile pour évaluer la qualité d'un modèle de classification'
elle montre les erreurs de classement"""
from sklearn.metrics import confusion_matrix
confusion_matrix(y_test,model.predict(X_test))
# les vrais y et les y que le modèle a prédit
import seaborn as sns

sns.heatmap(confusion_matrix(y_test,model.predict(X_test)), 
           annot=True,        # affiche les valeurs dans les cellules
           cmap='Blues',      # palette de couleurs
           fmt='d',           # format des nombres (entiers)
           cbar=True)         # barre de couleur
plt.show()
# sur les 8 fleurs de la première classe, Toutes ont été bien rangées
# sur les 11 de la seconde, 2 ont été mal rangé
# toutes les 11 de la dernoière ont été bien rangé

""" on peut se demander si le màdéle serait plus performant si on lui fournissait plus de données
pour répondre à cette question, il faut tracer les courbees d'apparentissage
Elles montrent l'évolution des performances du modèle en focntionde la qté de données 
qu'on lui forunit"""

from sklearn.model_selection import learning_curve
N,train_score, val_score=learning_curve(model, X_train,y_train, train_sizes=np.linspace(0.2,1.0,5), cv=5)
print(N)
# la focntion learning curve retourn 3 truc: une liste, deux ndarray
# le train_sizes est un tab numpy qui prend en arg les pourcentages de données dans le dataset et le nbre de pourcentgaes de données 

N,train_score, val_score=learning_curve(model, X_train,y_train, 
                                        train_sizes=np.linspace(0.1,1,10), cv=5)
print(N)
plt.plot(N,train_score.mean(axis=1), label='train')
plt.plot(N, val_score.mean(axis=1), label='validation')
plt.xlabel('train_sizes')
plt.ylabel('scores')
plt.legend()
plt.show()

# exo
# 1) Créer un train set et un test set, entrainer puis évaluer
import seaborn as sns
import pandas as pd
titanic=sns.load_dataset('titanic')
titanic=titanic[['survived','pclass','sex','age']]
titanic.dropna(axis=0, inplace=True)
titanic['sex'].replace(['male','female'],[0,1],inplace=True)
y=titanic.iloc[:,0]
X=titanic.iloc[:,1:]

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test=train_test_split(X,y, test_size=0.01)
print('Train_set:',X_train.shape)
print('Test_set:',X_test.shape)

from sklearn.neighbors import KNeighborsClassifier
model= KNeighborsClassifier(n_neighbors=1)
model.fit(X_train,y_train)
print('Train score: ',model.score(X_train, y_train))
print('Test score: ',model.score(X_test, y_test))

# 2) avec CridSearch trouver les meilleurs paramètres,nebours metrics et weights 
from sklearn.model_selection import GridSearchCV
param_grid={'n_neighbors':np.arange(1,20),'weights': ['uniform', 'distance'],
            'metric':['euclidean','manhattan']}
grid=GridSearchCV(KNeighborsClassifier(),param_grid,cv=5)
grid.fit(X_train,y_train)
grid.best_score_
grid.best_params_

model=grid.best_estimator_
model.score(X_test, y_test)

from sklearn.metrics import confusion_matrix
confusion_matrix(y_test,model.predict(X_test))
# les vrais y et les y que le modèle a prédit
import seaborn as sns
sns.heatmap(confusion_matrix(y_test,model.predict(X_test)), 
           annot=True,        # affiche les valeurs dans les cellules
           cmap='Blues',      # palette de couleurs
           fmt='d',           # format des nombres (entiers)
           cbar=True)         # barre de couleur
plt.show()
# 3) Est ce que collecter plus de données serait utile?

from sklearn.model_selection import learning_curve
N,train_score, val_score=learning_curve(model, X_train,y_train, train_sizes=np.linspace(0.2,1.0,10), cv=5)
plt.plot(,train_score,label='train_score')
plt.plot(np.arange(1,20),val_score,label='val_score')

plt.plot(N,train_score.mean(axis=1), label='train')
plt.plot(N, val_score.mean(axis=1), label='validation')
plt.xlabel('train_sizes')
plt.ylabel('scores')
plt.legend()
plt.show()

# OUI IL FAUT AUGLENTER LES DONNES 





















































# On obtient ainsi une matrice carré d'ordre 3 car on a 3 classes de fleurs dans le dataset'
















 
 
 