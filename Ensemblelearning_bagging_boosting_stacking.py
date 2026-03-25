# -*- coding: utf-8 -*-
"""
Created on Thu Aug  7 19:13:12 2025

@author: karel
"""
# suffisamment grande
# min 50% de performance
# diversité
# on peut donc construire des modèles qui surpassent les meilleurs modèles au monde a condition
 # que ces 3 soient respectés

# BAGGING
""" créer plusieurs copies d'un mm modèle en entrainant chaque copie sur une partie aléatoire du
dataset. Pour ça, on utilise une technique d'échantillonage appelé booststrapping
 qui consiste à replacer après chaque tirage au sort les données qui ont été sélectionné dans le
 dataset. Ainsi, on obtient une foule de modèles diversifiés puisu'ils n'ont pas été nourri avec 
 les même données mais qui partagent certaines connaissance en commun. Une fois termineé, on peut 
 regrouper les modèles pour faire notree prédiction finale.Le modèle le plus connu de ce type 
 est le random forest car on utilise les arbres de décision."""
 
# BOOSTING
""" entrainer l'un après l'autre plusieurs modèles relativement faibles en demandant à chaque modèle
d'essayer de corriger les erreurs effectuées par son prédécesseur. On obtient donc un ens de mod 
complémentaire dans lesquels les faiblesses des uns sont compensé par le force des autres
AdaBoost et GradientBoosting"""

# STACKING
""" l'idée, entrainer un mod de ML par dessus la foule. au lieu de rassembler les results des modèles pour retenir une 
prédiction majoritaire, on demande à un dernier modèle d'apprendre à reconnaitre qui a tord et qui 
a raison dans la foule pour lui mm prédire le résultat final. """

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
X,y=make_moons(n_samples=500,noise=0.3, random_state=0)
plt.scatter(X[:,0],X[:,1],c=y)
plt.show()
X_train, X_test, y_train, y_test=train_test_split(X,y, test_size=0.3, random_state=0)

# VOTING CLASSIFIER
# il faut commencer par dire quels sont les modèles qu'il va y avoir dans notre foule

from sklearn.linear_model import SGDClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier

model_1=SGDClassifier(random_state=0)
model_2=DecisionTreeClassifier(random_state=0)
model_3=KNeighborsClassifier(n_neighbors=2)

for model in (model_1,model_2,model_3):
    model.fit(X_train,y_train)
    print(model.__class__.__name__,model.score(X_test,y_test))

from sklearn.ensemble import VotingClassifier

# ce qu'on doit faire, c'est d'entrer d'abord dans une liste les différents modèles qui 
# vont composer notre foule sous forme de tuple
model_4=VotingClassifier([('SGD',model_1),('Tree',model_2),('KNN',model_3)],voting='hard')
for model in (model_1,model_2,model_3,model_4):
    model.fit(X_train,y_train)
    print(model.__class__.__name__,model.score(X_test,y_test))
""" 2type de vote: hard la prediction majoritaire et soft(basée sur la proba de certitude)
 pour les classifer. mean pour les regressor
mieux vaut""" 

""" on obtient 87,33%. On est passé d'une foule de modèle qui avait des 83, 86 à une qui a 87,3
Cependant, nos modèles ne respectent pas le 3e critère qui est la diversité"""

# BAGGING 
# on l'utilise quand on sent que nos modèles singuliers ont tendance à overfiter
from sklearn.ensemble import BaggingClassifier,RandomForestClassifier
model=BaggingClassifier(estimator=KNeighborsClassifier(),n_estimators=100)
# le nbre d'estimateur qu'on désire avoir 
# ya que ça à use, on peut use les autres mais ca c deja bien
model.fit(X_train, y_train)
model.score(X_test,y_test)
#  0.893. il est meilleur que le voting car ya la diversité

model=RandomForestClassifier(n_estimators=100)
# il n'est pas utilse de préciser le estimator car il use par défaut arbre de décision
model.fit(X_train,y_train)
model.score(X_test,y_test)

# pour qu'il puisse avoir de meilleurs performances que le Bagginclassfier, il faut le régler
model=RandomForestClassifier(n_estimators=100,max_depth=)
"""max_depth=taille des arbes; plus elle est grande, plus le modèle est performant mais 
est plus succeptible d'overfit donc il faudra augmenter la taille de la forêt mais il sera 
plus lent"""

# BOOSTING
# quand nos modèles indiciduels ont du mal à atteindre une bonne performance sur le trainset
from sklearn.ensemble import AdaBoostClassifier,GradientBoostingClassifier
model=AdaBoostClassifier(n_estimators=100)
# Tout ce qu'on a à faire, c'est de préciser le nbre d'estimateur qu'on veut avoir
model.fit(X_train,y_train)
model.score(X_test,y_test)
# la meilleur des choses pour avoir une best config grid search cv

# STACKING
# très forte si on a passé du temps à entrainner chaque modèle individuellement par 
# ex un rando avec beaucoup d'arbre. Mais c'est la plus lente
from sklearn.ensemble import StackingClassifier
model=StackingClassifier([('SGD',model_1),('Tree',model_2),('KNN',model_3)],final_estimator=KNeighborsClassifier())
model.fit(X_train,y_train)
model.score(X_test,y_test)
























