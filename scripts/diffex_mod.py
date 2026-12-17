# diffex: «Хэрэглээний тоон аргууд», 4-р бүлэг
# Хэрэглэх: from diffex_mod import diffex
import numpy as np


def diffex(func, dfunc, x, n):
    dftrue = dfunc(x)
    h = 1
    H = np.zeros(n)
    D = np.zeros(n)
    E = np.zeros(n)
    H[0] = h
    D[0] = (func(x + h) - func(x - h)) / (2 * h)
    E[0] = abs(dftrue - D[0])
    for i in range(1, n):
        h = h / 10
        H[i] = h
        D[i] = (func(x + h) - func(x - h)) / (2 * h)
        E[i] = abs(dftrue - D[i])
    return H, D, E
