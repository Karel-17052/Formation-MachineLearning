# -*- coding: utf-8 -*-
"""
Created on Fri Aug  1 15:29:10 2025

@author: karel
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
iris=pd.read_csv("C:\\Users\\karel\\OneDrive\\Bureau\\ISEP1\\AUTRES ISEP1\\ML\\iris.csv")
iris.head()

plt.scatter(iris['sepal_length'],iris['sepal_width'])
plt.show()
# c'est pas très informatof, il manque des couleurs, pour le faire, il faut écrire beaucoup de ligne
# pour cela on  fait appel à seaborn
import seaborn as sns
sns.pairplot(iris)
plt.show()

sns.pairplot(iris[0:5])
plt.show()
# on remarque que pour les mm variables qui se croisent cad sur la diag, on a des histogrammes
# qui peuvent renseigner sur la distribution de la variable (noramale..)
sns.pairplot(iris, hue='species')
plt.show()
# species est une colonne du data frame iris 
# c'est super. On peut commencer l'analyse avec ce graphe

# dans seaborn, les fonctions ont presque toute la mm strucuture: 
# sns.fonction(x,y,data,hue,size,style)
# sns.catplot(x='survived', y='age', data=titanic, hue='sex')
titanic=sns.load_dataset('titanic')
titanic.head()
# on charge le data set a partit de seaborn
titanic.drop(['alive','class','embark_town'],axis=1,inplace=True)
titanic.dropna(axis=0, inplace=True)
titanic.head()

sns.pairplot(titanic)
plt.show()
# on a un grand truc parce qu'il y a trop de variable catégorielles
sns.catplot(x='pclass',y='age',data=titanic)
plt.show()

sns.catplot(x='pclass',y='age',data=titanic, hue='sex')
plt.show()
# on peut voir donc comment les hommes et les femmes étaient répartis selon les différentes classes d'âge
sns.boxplot(x='pclass',y='age',data=titanic, hue='sex')
plt.show()
# c'est efficace car on a pas à changer les arguments  des fonction. On modifie que le nom
""" les boxplots sont des graphiques qui permettent de voir la répartition des données avec
les principales statistiques sur différentes catégoriesde variables. Au milieu d'une box plot on retrouve
toujours la médiane de la série. Aux extrémités de la boîte, on retrouve le 1ezr quartile et les 3e 
quartile. Les traits qui allongent les boîtes nous mpntrent toute l'étendue des valeurs restantes
et par défaut, c'est égale à 1,5 fois l'écart inter quartile. C'est censé représenter toute l'étendue
de nos données excepté les valeurs abbérantes. """

sns.displot(titanic['fare']) 
plt.show()
# observer une distribution
sns.jointplot(x='age', y='fare', data=titanic) 
plt.show()
# ne pas oublier de carrément mettre x=, y=, data=
# vois 3 distribution: celle de chacune des variables et celle des deux  
sns.jointplot(x='age', y='fare', data=titanic,kind='kde') 
plt.show()
# kde= kernel density estimation
sns.jointplot(x='age', y='fare', data=titanic,kind='hex') 
plt.show()
# hexagonal
numeric_columns = titanic.select_dtypes(include=['number'])
# pour sélectionner les colonnes de variables numériques
sns.heatmap(numeric_columns.corr(), annot=True, cmap='coolwarm')
plt.show()
# matrice de corrélation 

"""diff entre seaborn et mplib

seaborn c'est plus pour les bases de données, c'est plus globale' et matplotlib c'est pour les truc 
très détaillé comme 
les matrices
les fonctions mathématiques (moyennemob...)
"""
                         """COORECTION EXO"""
data=bitcoin.copy()
bata['Buy']=np.zeros(len(data))
bata['Sell']=np.zeros(len(data))
data['RollingMax']=data['Close'].shift(1).rolling(window=28).max()
data['RollingMin']=data['Close'].shift(1).rolling(window=28).min()
data.loc[data['RollingMax']<data['Close'],'Buy']=1
data.loc[data['Close']<data['RollingMin'],'Sell']=-1

# le shift Ici:le maximum roulant est calculé sur les 28 jours précédents, excluant la valeur actuelle.
#  avec shift(n) on décale de n période vers le bas 









