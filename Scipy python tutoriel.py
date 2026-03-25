"""
Created on Thu Jul 24 15:54:05 2025

@author: karel"""
"""interpolate"""

import numpy as np
import matplotlib.pyplot as plt
x=np.linspace(0, 10, 10)
y=x**2
plt.scatter(x,y)
plt.show()
# on souhaite interpoler cad placer plus de points entre les points du graphes 

from scipy.interpolate import interp1d
f=interp1d(x,y,kind='linear')
new_x=np.linspace(0,10,30)
result= f(new_x)
plt.scatter(x,y)
plt.scatter(new_x,result, c='r')
plt.show()
""" attention à ce que l'interpolation ne cache pas la réalité"""
x=np.linspace(0, 10, 10)
y=np.sin(x)
plt.scatter(x,y)
plt.show()
f=interp1d(x,y,kind='cubic')
new_x=np.linspace(0,10,50)
result= f(new_x)
plt.scatter(x,y)
plt.scatter(new_x,result, c='r')
plt.show()
# l'interpolation cubique est plus adaptée dans ce cas 

"""optimize"""
x=np.linspace(0, 2, 100)
y=1/3*x**3-3/5*x**2+2+np.random.randn(x.shape[0])/20
plt.scatter(x,y)
plt.show()
# developper un modèle stat qui rentre bien dans le nuage 
def f(x,a,b,c,d):
    return a*x**3+b*x**2+c*x+d
from scipy import optimize
optimize.curve_fit(f,x,y)
# cela retourne 2 tableaux numps: la première contient les différents paramètres optimimal du modèle
# le 2e retourne la matrice de covariance 
param, param_cov=optimize.curve_fit(f,x,y)
# on enrégistre ces deux tableaux dans des variables
plt.scatter(x,y)
plt.scatter(x,f(x,param[0],param[1],param[2],param[3]),c='g',lw=3)
plt.show()
                                """minimize"""
def f(x):
    return x**2+15*np.sin(x)
x=np.linspace(-10,10,100)
plt.plot(x,f(x))
plt.show()

optimize.minimize(f,x0=-8)
""" à partir de x0, minimie=ze va exécuter un alhorithme de minimization ,
 qui converge vers le premier min qu'il rencontre. Ce qui est le plus important dans le résultat, 
 c'est le x qui ressort mais ici, on a un minimum local"""
x0=-5
result=optimize.minimize(f,x0=x0).x
plt.scatter(result,f(result))
plt.scatter(x0,f(x0))
plt.show()

def f(x):
    return np.sin(x[0])+np.cos(x[0]+x[1])*np.cos(x[0])
x=np.linspace(-3,3,100)
y=np.linspace(-3,3,100)
x, y=np.meshgrid(x, y)
plt.contour(x,y,f(np.array([x,y])),20)
plt.colorbar()
plt.show()
# ici, on initialise avec 2 points puisqu'on travaille en 2D
x0=np.zeros((2,))
plt.scatter(x0[0],x0[1],marker='+',c='r',s=100)
plt.show()
optimize.minimize(f, x0=x0)
result=optimize.minimize(f, x0=x0).x
plt.figure(figsize=(12,10))
plt.contour(x,y,f(np.array([x,y])),20)
plt.colorbar()
plt.scatter(x0[0],x0[1],marker='+',c='r',s=100)
plt.scatter(result[0], result[1], c='g', s=100)
plt.show()
print(result)
# [-0.78539918 -2.3561934 ]

x0=np.array([0,0.5])
# [-2.35619513  2.35618884]

                                """signal fft"""
                                
x=np.linspace(0,20,100)
y=x+4*np.sin(x)+np.random.randn(x.shape[0])
plt.plot(x,y)
plt.show()
# cette fonction a une tendance 

from scipy import signal
new_y=signal.detrend(y)
# pour enlever la tendance, il suffit de faire passer la fonction y tendancialisée dans le signal.detrend
plt.plot(x,y)
plt.plot(x,new_y)
plt.show()


"""Une tranformation de fourier esst une technique qui permet d'extraire et d'analyser les fréquences 
présentes dans un signal périodique. Le résultat donne un graphique appelé spectre"""
x=np.linspace(0, 30,1000)
y=3*np.sin(x)+2*np.sin(5*x)+np.sin(10*x)
plt.plot(x,y)
plt.show()

from scipy import fftpack
fourier=fftpack.fft(y)
power=np.abs(fourier)
frequences=fftpack.fftfreq(y.size)
plt.plot(np.abs(frequences),power)
plt.show()
































































