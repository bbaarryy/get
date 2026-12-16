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

vs = [2,7,12,17,22,27,32,38]

As = [5.04, 4.96, 4.8, 4.64, 4.48, 4.4, 4.32, 4.18, 4.16, 4.13, 4.1, 4.0, 3.84, 3.8, 3.78]

Ts = [0.477,67.2,20.8,45.6,10.8,26.3,2.1,0.1] #nS

fis = []
for i in range(len(Ts)):
    fis.append(Ts[i]/1000 / (1/ vs[i]) * 2 * math.pi)
    if i > 0:
        while fis[i] <= fis[i-1]:
            fis[i] += 2 * math.pi



a,b,hi = fun(vs,fis,0)
# print(a,b)
e = [1,2,3,4,5,6,7]
xs = [[600,540,820,900,840,460,740],
      [820,680,820,700,780,730,780],
      [670,510,620,720,540,560,770]]

for i in range(len(xs)):
    plt.scatter(e,xs[i])


# plt.subplot(2, 1, 1)
#plt.scatter(vs,As)
#plt.scatter(vs,fis)
# plt.scatter(vs,fis)
plt.xlabel("Номер точки")
plt.ylabel("Амплитуда")
plt.grid()

# plt.subplot(2, 1, 2)  
# plt.scatter(vs,fis)
plt.show()


