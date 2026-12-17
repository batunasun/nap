# brentsimp: «Хэрэглээний тоон аргууд», 6-р бүлэг, Зураг 6.14
# Хэрэглэх: from brentsimp_mod import brentsimp
import numpy as np


eps = np.finfo(float).eps


def brentsimp(f,xl,xu):
    a = xl ; b = xu ; fa = f(a) ; fb = f(b)
    c = a ; fc = fa ; d = b - c ; e = d
    while True:
        if fb == 0: break
        if np.sign(fa) == np.sign(fb): # шаардлагатай бол цэгүүдийн байрыг солих
            a = c ; fa = fc ; d = b - c ; e = d
        if abs(fa) < abs(fb):
            c = b ; b = a ; a = c
            fc = fb ; fb = fa ; fa = fc
        m = (a-b)/2 # зогсох нөхцөлийг шалгаж, биелбэл гарах
        tol = 2 * eps * max(abs(b), 1.0)
        if abs(m) <= tol or fb == 0: break
        # нээлттэй арга эсвэл таллан хуваахыг сонгох
        if abs(e) >= tol and abs(fc) > abs(fb):
            s = fb/fc
            if a == c:
                # энд огтлогчийн арга
                p = 2*m*s
                q = 1 - s
            else:
                # энд урвуу квадрат интерполяц
                q = fc/fa ; r = fb/fa
                p = s * (2*m*q*(q-r)-(b-c)*(r-1))
                q = (q-1)*(r-1)*(s-1)
            if p > 0:
                q = -q
            else:
                p = -p
            if 2*p < 3*m*q - abs(tol*q) and p < abs(0.5*e*q):
                e = d ; d = p/q
            else:
                d = m ; e = m
        else:
            # энд таллан хуваах арга
            d = m ; e = m
        c = b ; fc = fb
        if abs(d) > tol:
            b = b + d
        else:
            b = b - np.sign(b-a)*tol
        fb = f(b)
    return b
