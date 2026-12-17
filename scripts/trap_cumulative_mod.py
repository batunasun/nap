# trap_cumulative: «Хэрэглээний тоон аргууд», 19-р бүлэг
# Хэрэглэх: from trap_cumulative_mod import trap_cumulative
import numpy as np


def trap_cumulative(x,y):
    """
    жигд бус алхамтай өгөгдлийн трапецын дүрэм; хуримтлагдсан нийлбэрүүдийн массив буцаана
    Оролт:
    x = үл хамаарах хувьсагчийн утгуудын массив
    y = хамаарагч хувьсагчийн утгуудын массив
    Гаралт:
    s = нийлбэрүүдийн массив
    """
    n = len(x)
    if len(y) != n: return 'x and y arrays must be of equal length'
    for i in range(n-1):
        if x[i+1] < x[i]: return 'x array not in ascending order'
    s = np.zeros((n))
    for k in range(1,n):
        s[k] = s[k-1] + (x[k]-x[k-1])*(y[k]+y[k-1])/2
    return s
