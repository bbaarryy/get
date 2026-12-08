import math
import numpy as np

matrix = [[1,1,1,1,1],
          [1,2,7,8,0],
          [1,4,49,64,0],
          [1,2**3,7**3,8**3,0],
          [1,2**5,7**5,8**5,0]]

for x in range(100)
import numpy as np
import matplotlib.pyplot as plt
import math

ts = [0, 0.5, 1, 3, 5, 10, 15, 20]
Ps = np.array([0, 4.5, 5.7, 7.7, 8.8, 10.4, 11.6, 12.3])

Ps *= 10 ** (-10)

A = 1.36 * 10**(-9)
B = 5.8 * 10 ** (-10)
C = 7.8 * 10 ** (-10)

alpha = 3
beta = 0.09

FS = []
for i in range(len(ts)):
    FS.append(A - B*math.e ** (-alpha * ts[i]) - C * math.e ** (-beta * ts[i]))

plt.plot(ts,Ps)
plt.plot(ts,FS)
plt.grid()
plt.show()
