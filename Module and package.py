# -*- coding: utf-8 -*-
"""
Created on Tue Jul 22 12:47:27 2025

@author: karel
"""

                                        """Modules et package"""
"""Un fichier qui contient un code et est enrégistré sur le disque dure de l'ordinateur eest appelé 
un module dans le vocable de python
Quand on met import, ça importe tout le module ce qui peut ralentire la machine
donc si on veut importer une partie du module, on écrit:from module import what i want.
un package est un packet de plusieurs modules comme matplotlib
c'est pourquoi on met souvent: import matplotlib.pyplot'
"""
from Projet_1 import fibonnacci
fibonnacci(3)
import Projet_1

import math
import random
import statistics
import os
import glob

# =============================================================================
# MATH
# =============================================================================
print(math.pi)
print(math.cos(2*math.pi))
print(statistics.mean(liste_des_carrés))
print(statistics.variance(liste_des_carrés))

# =============================================================================
# RANDOM
# =============================================================================
print(random.choice(liste_des_carrés))
print(random.choice(['Bachir','Aliou','Salman']))
# choisir aléatoirement qq chose dans cette séquence 
random.seed(0)
print(random.choice(['Bachir','Aliou','Salman']))
""" Pour définir de l'aléatoir qu'on peut maitriser. En effet c'est aléatoire mais on veut conserver 
cette valeur de l'aléatoire"""
random.seed(1)
print(random.random())
# génrère un nombre aléatoire entre O et 1 
print(random.randint(5, 7))# générer aléatoirement un entier entre 5 et 7 
print(random.randrange(100))# générer aléatoirement un entier entre 0 et 100é
print(random.sample(range(100),10))# elle retourne une liste comportant k ici 10 éléments choisis dans une population
print(random.sample(range(100),random.randrange(10)))
random.seed(1)
print(random.sample(range(100),10))
random.shuffle(liste_des_carrés)
# suffle permet de mélanger aléatoirement les données qu'on aurait eu dans une structure de donné comme une liste pr ex

# =============================================================================
# OS
# =============================================================================
os.getcwd()
# pour avoir le répertoir de travail

# =============================================================================
# GLOB
# =============================================================================
print(glob.glob("*"))
# elle retourne une liste qui contient tous les noms des fichiers que l'on a dans le répertoire de travail
print(glob.glob("*.txt"))
# pour les fichiers de type txt
filenames=glob.glob("*.txt")
for file in filenames:
    with open(file,'r') as f:
        print(f.read())
  
                                        """correction exo"""
with open('fichier.txt','r') as f:
    liste=f.readlines()
liste
# mais il y a le \n
with open('fichier.txt','r') as f:
    liste=f.read().splitlines()
liste
# bon
liste=[line for line in open('fichier.txt','r')]
liste=[line.strip for line in open('fichier.txt','r')]

# exo
dic={glob.glob("*.txt")[i]:open(glob.glob("*.txt")[i],'r') for i in range(len(glob.glob("*.txt")))}
print(dic)
# ça donne pas ce qu'on veut
                                                        """correction exo"""
filenames=glob.glob("*.txt")
dico={}
for file in filenames:
    with open(file,'r') as f:
        dico[file]=f.read().splitlines()
dico
# une des meilleures utilisation des dictionnaires



