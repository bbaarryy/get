import matplotlib.pyplot as plt
import math
from copy import copy, deepcopy
import numpy as np

def fun(arrx,arry,ch):
    x = arrx
    y = arry

    xy_av = 0
    x_2_av = 0
    y_2_av = 0
    x_av=0
    y_av = 0
    for i in range(len(arrx)):
        x_av += x[i]
        y_av += y[i]
        xy_av += x[i] * y[i]
        x_2_av += x[i] * x[i]
        y_2_av += y[i] * y[i]
    
    x_av /= len(x)
    y_av /= len(y)
    xy_av /= len(x)
    x_2_av /= len(x)
    y_2_av /= len(x)

    a = (xy_av - x_av * y_av)/(x_2_av - x_av ** 2)
    b = y_av - a * x_av

    n = len(arry)
    sigma_a = 1/(n**(0.5))*( (y_2_av - y_av ** 2)/(x_2_av - x_av**2) - a*2 ) ** 0.5
    sigma_b = sigma_a * (x_2_av - x_av**2)**0.5

    print("Sigma_a: ", sigma_a)
    print("Sigma_b: ", sigma_b)

    hi = 0
    for i in range(len(arrx)):
        hi += (arry[i] - (a*arrx[i]+b))**2 / (0.1 / 10000)**2
    if(ch):
        print(("Hi: ", hi**0.5, len(arrx)))
    return(a,b,hi**0.5)

vs = [2,4,6,10,13,15,18,21,24,26,29,32,35,37,40]

As = [5.04, 4.96, 4.8, 4.64, 4.48, 4.4, 4.32, 4.18, 4.16, 4.13, 4.1, 4.0, 3.84, 3.8, 3.78]

Ts = [256, 6, 87, 52.8, 21.2, 51.8, 29.2, 13.2, 1.1, 20, 9.8, 0.8, 22, 7.4, 0.7] #nS

fis = []
for i in range(len(Ts)):
    fis.append(Ts[i]/1000 / (1/ vs[i]) * 2 * math.pi)
    if i > 0:
        while fis[i] <= fis[i-1]:
            fis[i] += 2 * math.pi


ks = []
alphas = []
YS = []
XS = []

final_y = []
final_x = []

for i in range(len(Ts)):
    alphas.append(1/5000 * math.log(5.4 / As[i]))
    ks.append(fis[i] / 5000)
    YS.append(ks[i]**2 - alphas[i]**2)
    XS.append((vs[i] * 1000)**2 * 6.28)
    final_y.append(alphas[i] * ks[i])
    final_x.append( (vs[i] * 1000) ** 1.5)

#a,b,hi = fun(final_x,final_y,0)
a,b,hi = fun(vs,fis,0)
print(a,b)


plt.figure()
# plt.subplot(2, 1, 1)
#plt.scatter(vs,As)
#plt.scatter(vs,fis)
plt.scatter(final_x, final_y)
plt.xlabel("v^3/2")
plt.ylabel("ka")
plt.grid()

# plt.subplot(2, 1, 2)  
# plt.scatter(vs,fis)
plt.show()


