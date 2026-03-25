# -*- coding: utf-8 -*-
"""
Created on Sun Aug  3 22:15:36 2025

@author: karel
"""
# la data pre-processing est l'une des étapes les plus importantes pour développer de bons modèles
# avec de bonnes performances; il représente parfois 80% du travail du data scientist

""" il est impératrif de bien préparé les données avant de les passer dans la machine; car si les 
données ne sont pas bonne (elles sont erronées, il y a des manquants, des redondantes, )
le modèle risque d'être bancale car il est censé refléter la réalité des données
Parmi les méthodes de pre-processing, on a: """
# l'encodage: convertir les données qualit en quanti
# normalisation: mettre sur une mm échelle toutes les variables quanti
# l'imputation: remplacer les données manquautes par certaines
# la sélection: utilise les test statistiques comme le test du khi2 pour sélect les var les utiles au dvt d'un mdl
# l'extaction de caractéristique qui consiste à générer de nouvelles variables à partir d'infos
# cachées dans le dataset

# SKLEARN PREPROCESSING
"""Dans le module preprocessing de scikit learn, on retrouve deux choses: d'un côté les classes appelées 
transformer qui commencent toutes par une majuscule et de l'autres, de simples focntions math"""

""" Le transformer tranforme les données de façon cohérente en transformant toute données future 
de la mm manière qu'ont été tranformées les données qui ont servi à l'entrainement de la machine.
Cela permet au modèle de ML qui vient apreès le transformer de bien fonctionner car il reçoit toujouts
des données cohérentes avec ce qu'il a appris."""
# pour ce faire, les transformer disposent de 2 methode: fit et transform

import numpy as np 
from sklearn.preprocessing import LabelEncoder
X=np.array(['Chat','Chien','Chat','Oiseau'])
transformer=LabelEncoder()
transformer.fit(X)
# la méthode fit permet de developper une fonction de tranformation en analysant les données du trainset
transformer.transform(X)
# la méthode transform qui permet d'appliquer cette méthode de tranformation sur toutes les données 
# qu'on lui fournit cad aussi bien ceux du train set que ceux du test set ou les données futures

""" Pour faire d'une pierre deux coup:"""
transformer.fit_transform(X)

# Dans la pratique, on commence par découper le dataset en trainset et testset
""" Avec les données du trainset, on developpe une fonction de transformation ce qui permet de traiter 
les données pour ensuite entrainer un estimateur. Une fois cette étape terminée, on peut utiliser
le tranformer et l'estimateur tels qu'ils ont été développé pour transformer les données du test set
puis faire de nouvelles prédictions
En combinant ainsi un tranformer avec un estimateur, on obtient une pipeline cad une chaine de 
transformation"""

                        """ LES TRANFORMER D'ENCODAGE"""
                        
""" Dans scikitlearn, il existe 5 transformzr d'encodage. Ces transformer permettent d'effectuer 
deux types d'encodage: l'end=codage ordinal et l'enca=odage one-hot
L'enco ordinale consite à associer chaque catégorie d'une variable à uen vakeur décimale
unique
. Pour ça on dispose de LableEncoder et de OrdinalEncoder
LabelEncoder a été conçu SPECIALEMENT POUR ENCODER LA VARIABLE Y càd qu'en principe, il ne sert qu'à
encoder qu'une seule colonne"""

                                # ENCODAGE ORDINAL
# LABELENCODER
# il encode les y
y=np.array(['Chat','Chien','Chat','Oiseau'])
encoder=LabelEncoder()
# On crée un objet de la classe LabelEncoder
encoder.fit(y)
# il faut le développer grâce à la méthode fit; cela retourne une fonction de transformation
# on peut à présent utiliser le transformer pour traiter nos données avec la mathode tranform
encoder.transform(y)
# on peut aller plus vite avce fit_transform
""" Pour certains transformer dont LabelEncoder, il existe une fonction inverse tranforme
qui permet d'appliquer la transformetion dans le sens inverse; décoder nos données notamment pour
les résulats prédit"""
encoder.inverse_transform(np.array([0,0,2,2]))
# Si on veut encoder un tableau qui contient plusieurs variables, label encoder ne va pas focntionner
# démo
X=np.array([['Chat','Poils'],['Chien','Poils'],['Chat','Poils'],['Oiseau','Plume']])
encoder=LabelEncoder()
encoder.fit_transform(X)
# Eh bien: ValueError: y should be a 1d array, got an array of shape (4, 2) instead.

# ORDINALENCODER
# conçu pour traiter les données X 
# pour régler le pb ci dessus, utiliser ordinalencoder qui fait la mm chose que lebelencoder mais est
from sklearn.preprocessing import OrdinalEncoder
encoder=OrdinalEncoder()
encoder.fit_transform(X)
# L'inconvénient avec cette méthode est que d'un pt de vue arithmétique, ça reviendrait à dire 
# qu'un chat est inférieur à un chien qui est inf à un oiseau ce qui est absurde. Ces catégories
# n'ont rien d'ordinal et peut pénaliser la +part des modéles de ML sauf ceux basés sur les arbres
# de décision car ils ne sont pas sensibles aux relations d'ordre dans les données 
""" Pour éviter ça, il existe un autre type d'encodage, le one-hot
Avec cette technqiue, chaque catégorie ou classe est représentée de façon binaire dans une colonne 
qui lui est propre. On décompose ainsi la variable initiale en plusieurs sous variables créant donc
autant de colonnes qu'il y a de modalités. Les lago de ML ne peuvent plus donc les comparés dans 
une seule dimension. car il y a autant de dimension que de modalites. 
Pour faire ça dans scikitlearn, on a 3 transformer: LabelBinarizer(), MultilabelBinarizer() et 
OneHotEncoder()"""

                                # ENCODAGE ONEHOT

# LabelBinarizer et MultiLbelBinarizer
# il encode les y 
from sklearn.preprocessing import LabelBinarizer
y=np.array(['Chat','Chien','Chat','Oiseau'])
encoder= LabelBinarizer()
encoder.fit_transform(y)
"""Beaucoup de gens oensent qu'il présnete un inconvénient. Dans le cas où nous avons un très grand
nbre de ctaégories, le résulat donne un tableau extrêmement large et difficile à manipuler 
Mais ce n'est pas réellement un pb car bien qu'il soit très large il ne va pas perser très lourd sur la mémoire
de notre machine. La raison est que nous somme en présence d'une matrice creuse cad une matrice remplie en 
grande majorité de nbres 0. On peut donc compresser la matrice en ne prenant que les éléments dans un tab a
1 dim, leur colonnes dans un autre tab à une dim et leur ligne dans un autre à une dim. Pour faire 
un truc similaire sur scikit learn:"""
encoder= LabelBinarizer(sparse_output=True)
encoder.fit_transform(X)

# OneHotEncoder()
# il encode les X
# il fait l'ops précédante de compression par défaut
X=np.array([['Chat','Poils'],['Chien','Poils'],['Chat','Poils'],['Oiseau','Plume']])
from sklearn.preprocessing import OneHotEncoder
encoder=OneHotEncoder()
encoder.fit_transform(X)

y_train=np.array(['Chat','Chien','Chat','Oiseau'])
encoder=LabelEncoder()
encoder.fit_transform(y_train)
y_test=np.array(['Poisson'])
encoder.transform(y_test)
# ces encoder génèrent un erreur quand ils sont devant des données qu'ils n'ont jamais rencontré dans 
# le trainset. C'est pour quoi certains préfèrent créer leur propre fonction d'encodage plutôt que
# de dépendre ce celles de scikitlearn

                    """ Les transfromer de normalisation"""
""" """
# la normalisation facilite l'apprentissage des modèles

# NORMALISATION MIN MAX
""" elle consiste à tranformer chaque variable de telle sorte que ses valeurs soient toutes comprises
entre 0 et 1. Pour ça on soustrait à chaque variable le minim qu'on divise par l'étendue"""

from sklearn.preprocessing import MinMaxScaler
X=np.array([[70],[80],[120]])
scaler=MinMaxScaler()
scaler.fit_transform(X)
# ça peut donner l'impression qu'on perd de l'information alors qu'en réalité non car les normalisation 
# ont conservé les rapports de distance qu'il y avait dans nos données 
X_test=np.array([[90]])
scaler.transform(X_test)
# on met transform seulement sinon, si il y a fit, c'est comme si on developpe un new model
# Quand on va vouloir utiliser le modèle sur de nouvelles données, il faudra normaliser ces données
# en y appliquant la mm transformation càd il n'y a que le X test qui change dans le formule du haut

import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
iris=load_iris()
X=iris.data
plt.scatter(X[:,2],X[:,3])
plt.show()

X_minmax=MinMaxScaler().fit_transform(X)
plt.scatter(X[:,2],X[:,3],label='originaux')
plt.scatter(X_minmax[:,2],X_minmax[:,3],label='transformé')
plt.legend()
plt.show()

# STANDARDSCALER
# les données sont centrées reduites
from sklearn.preprocessing import StandardScaler
X=np.array([[70],[80],[120]])
scaler=StandardScaler()
scaler.fit_transform(X)

X_minmax=MinMaxScaler().fit_transform(X)
X_stdvmean=StandardScaler().fit_transform(X)
plt.scatter(X[:,2],X[:,3],label='originaux')
plt.scatter(X_minmax[:,2],X_minmax[:,3],label='transformé')
plt.scatter(X_stdvmean[:,2],X_stdvmean[:,3],label='standardisé')
plt.legend()
plt.show()
# pour remettre les prédiction à l'échelle initialle, inverse_tranform

# l'inconvénient des deux techniques précédentes c'est qu'elles sont sensibles aux valeurs abérrantes 
# qu'il pourrait y avaoir dans nos données 

X=iris.data
outliers=np.full((10,4),100) + np.random.randn()
X=np.vstack((X,outliers))
X_minmax=MinMaxScaler().fit_transform(X)
X_stdvmean=StandardScaler().fit_transform(X)

plt.scatter(X[:,2],X[:,3],label='originaux')
plt.scatter(X_minmax[:,2],X_minmax[:,3],label='transformé')
plt.scatter(X_stdvmean[:,2],X_stdvmean[:,3],label='standardisé')
plt.legend()
plt.show()

# les données qui ont subi la normalisation min max se retrouvent écrasé par la présence des outliers
# ce qui les rend difficile à exploiter pour créer un modèle de ML
# on a le mm pb avec ceux qui ont subi la standardisation pour avoir mean=0 var=1

# Ces deux méthodes ne sont pas efficaces quand on a des valeurs abbérantes; solution:

# ROBUSTSCALER

# on diminue notre valueur par la médiane moins sensibles aux outlier et on divise le tout par l'écart interquartile
from sklearn.preprocessing import RobustScaler

X=iris.data
outliers=np.full((10,4),100) + np.random.randn()
X=np.vstack((X,outliers))
X_minmax=MinMaxScaler().fit_transform(X)
X_stdvmean=StandardScaler().fit_transform(X)
X_robust=RobustScaler().fit_transform(X)
plt.figure(figsize=(12,5))
plt.scatter(X[:,2],X[:,3],label='originaux')
plt.scatter(X_minmax[:,2],X_minmax[:,3],label='transformé')
plt.scatter(X_stdvmean[:,2],X_stdvmean[:,3],label='standardisé')
plt.scatter(X_robust[:,2],X_robust[:,3],label='Robust')
plt.legend()
plt.show()

# NORMALIZER normalise les lignes du dataset et non les colonnes
    
                            """Le tranformer Polynomial Features"""
""" il crée des variables polynomiales à partir de nos variables existantes. 
Il ira ensuite chercher les coeffcicients a0 a1.. qui accompagenent 
ces variables qui ne sont rien d'autres que les éléments de la base canonique du Rindice degre
du polynome [X] C'est ce qu'on apelle faire du 
feature ingineering ça permet de développer des modèles de ML plus riches et plus sophistiqués."""

from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
x=np.array([[1],[2],[0.5]])
PolynomialFeatures(3).fit_transform(X)
# 3=degP

X=np.linspace(0, 4,100).reshape((100,1))
y=X**2+5*np.cos(X)+np.random.randn(100,1)
model=LinearRegression()

X_poly=PolynomialFeatures(3).fit_transform(X)
# il transforme les données par polynomialfeature
model.fit(X_poly,y)
# il entraine sur les données transformée par polynomialfeature
y_pred=model.predict(X_poly)
plt.scatter(X,y)
plt.plot(X,y_pred,c='r',lw=3)
plt.show()

# quand c'est plusierus variables, le transformer polynomialfeatures va créer toutes le combinaisons
# de variables possible pour créer un polynome
# Mais il ne faut pas oublier de normaliser les données après avoir utilisé polynomialfeatures car 
# elles ne sont pas sur la mm échelle

"""Transformer permettant de discrétiser"""
# Utile pour créer des catégories dans une variable

# le plus simple est binarizer qui permet de découpe en 2 catégories selon un seuil qu'on définit
# dans le transformer
from sklearn.preprocessing import Binarizer, KBinsDiscretizer
X=np.linspace(0,5,10).reshape((10,1))
X
np.hstack((X,Binarizer(threshold=3).fit_transform(X)))
# Tout ce qui est inférieur à 3 convertit en 0, supà 3 en 1 
KBinsDiscretizer(n_bins=6).fit_transform(X).toarray()
# elle découpe la variable en plus que 2 catégories
# il y également un dernier transformer qui est personnalisable

# PIPELINE
# Dans la pratique, on commence par découper le dataset en trainset et testset
""" Avec les données du trainset, on developpe une fonction de transformation ce qui permet de traiter 
les données pour ensuite entrainer un estimateur. Une fois cette étape terminée, on peut utiliser
le tranformer et l'estimateur tels qu'ils ont été développé pour transformer les données du test set
puis faire de nouvelles prédictions
En combinant ainsi un tranformer avec un estimateur, on obtient une pipeline cad une chaine de 
transformation"""
# Si on veuit reproduire:
from sklearn.model_selection import train_test_split
from sklearn.linear_model import SGDClassifier
x=iris.data
y=iris.target
x_train, x_test, y_train, y_test=train_test_split(x,y, test_size=0.2)

# Tranfsormer
scaler=StandardScaler()
x_new=scaler.fit_transform(x_train)
y_new=scaler.fit_transform(y_train)

# estimator
model=SGDClassifier()
model.fit(x_new,y_new)

#Test
model.score(scaler.fit_transform(x_test),scaler.fit_transform(y_test)) 

# l'erreur à ne pas commettre c'est de fit les données du test. on ne fait que les transformer ici
# l'autre erreur est de tranformer la target: c'est des var discrète donc les transformer n'a pas de sens pour le modèle
# CORRECT:
from sklearn.model_selection import train_test_split
from sklearn.linear_model import SGDClassifier
x=iris.data
y=iris.target
x_train, x_test, y_train, y_test=train_test_split(x,y, test_size=0.2)

# Tranfsormer
scaler=StandardScaler()
x_train_transformed=scaler.fit_transform(x_train)

# estimator
model=SGDClassifier(random_state=0)
model.fit(x_train_transformed,y_train)

# Test
x_test_tranformed=scaler.transform(x_test)
model.predict(x_test_tranformed).

""" Une façon plus simple d'écrire ce code est de regrouper le tranformer et l'estimateur dans une
pipeline une chaîne de transformation. On obtient ainsi un estimateur composite cad un estimateur 
composé de plusieurs éléments. Il dispose comme tous les autres estimateurs d'une méthode fit, d'une 
méthode prédict et d'une méthode score
Lorsqu'on utilise la méthode fit, tous les composantes de l'estimateur vont utiliser leur méthode fit
Ainsion développe le transfromer et l'estimateur d'un seul coup sur une seule ligne de code
idem pour la méthode prédict (le transformer transformet et l'estimateeur pédit)"""
from sklearn.pipeline import make_pipeline
model=make_pipeline(StandardScaler(),SGDClassifier())
model.fit(x_train,y_train)
model.predict(x_test)                            
# on obtient exactement la mm chose
# ça présente plusieurs avantages: c'est plus simple à use
# ça évite d'avoir des fuites de données ou des données mal transformées
# permet de faire des cross validations sur l'ensemble de la chaîne de transformation
# càd on peut faire appel à gridsearchcv. C'est là l'ingéniosité des pipeline

from sklearn.model_selection import GridSearchCV
model=make_pipeline(PolynomialFeatures(),StandardScaler(),SGDClassifier(random_state=0))
model
# on fait une mplyfeature et après on les normalise
params={'polynomialfeatures__degree':[2,3,4],'sgdclassifier__penalty':['l1','l2']}
grid=GridSearchCV(model,param_grid=params,cv=5)
# on crée une grille  de recheerche
grid.fit(x_train,y_train)
# on développe la grille
grid.best_params_
grid.best_estimator_                             
# ceci montre qu'on peut mettre plusieurs estimateurs
grid.score(x_test,y_test) #1

# Sans faire de preprocessing
model=SGDClassifier(random_state=0)
model.fit(x_train,y_train)
model.score(x_test,y_test) #0.86


























