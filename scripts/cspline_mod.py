# cspline: «Хэрэглээний тоон аргууд», 18-р бүлэг, Зураг 18.6
# Хэрэглэх: from cspline_mod import cspline
import numpy as np


def tridiag(e,f,g,r):
    """
    tridiag: гурван диагональ коэффициентийн матрицтай n шугаман
    алгебрын тэгшитгэлийн системийг бодно
    оролт:
      e = n урттай доод диагоналийн вектор, эхний элемент = 0
      f = n урттай диагоналийн вектор
      g = n урттай дээд диагоналийн вектор, сүүлийн элемент = 0
      r = n урттай тогтмол вектор
    гаралт:
      x = n урттай шийдийн вектор
    """
    n = len(f)
    # шууд зайлуулалт
    x = np.zeros([n])
    for k in range(1,n):
        factor = e[k]/f[k-1]
        f[k] = f[k] - factor*g[k-1]
        r[k] = r[k] - factor*r[k-1]
    # буцаан орлуулалт
    x[n-1] = r[n-1]/f[n-1]
    for k in range(n-2,-1,-1):
        x[k] = ( r[k] - g[k]*x[k+1] )/f[k]
    return x


def cspline(x,y,xx):
    """
    Натурал захын нөхцөлтэй куб сплайн интерполяц
    оролт:
        x = үл хамаарах хувьсагчийн утгуудын массив
        y = хамаарагч хувьсагчийн утгуудын массив
        xx = интерполяц хийх оролтын утга
    гаралт:
        yy = y-ийн интерполяцилсан утга
    """
    n = len(x)
    if len(y) != n: return 'input arrays must be the same length'
    if xx < x[0] or xx > x[n-1]: return 'input value out of range of table'
    h = np.zeros((n-1)) # x завсруудын өргөн
    for i in range(n-1):
        h[i] = x[i+1] - x[i]
    df = np.zeros((n-1)) # y/h төгсгөлөг ялгаврууд
    for i in range(n-1):
        df[i] = (y[i+1]-y[i])/h[i]
    e = np.zeros((n)) # коэффициентийн матрицын диагоналиуд
    f = np.zeros((n))
    f[0] = 1 ; f[n-1] = 1
    g = np.zeros((n))
    for i in range(1,n-1):
        e[i] = h[i-1]
        f[i] = 2*(h[i-1] + h[i])
        g[i] = h[i]
    const = np.zeros((n)) # тогтмол вектор
    for i in range(1,n-1):
        const[i] = 3*(df[i]-df[i-1])
    c = tridiag(e,f,g,const) # гурван диагональ системийг бодох
    b = np.zeros((n-1)) # b коэффициентүүдийг тооцоолох
    for i in range(n-1):
        b[i] = (y[i+1]-y[i])/h[i]-h[i]/3*(2*c[i]+c[i+1])
    d = np.zeros((n-1)) # d коэффициентүүдийг тооцоолох
    for i in range(n-1):
        d[i] = (c[i+1]-c[i])/3/h[i]
    for i in range(n): # интерполяцийг тооцоолох
        if xx == x[i]: # яг тэнцүү эсэхийг шалгах
            return y[i]
        elif x[i] > xx: # завсрын дээд хязгаарыг шалгах
            i2 = i-1
            break
    yy = y[i2] + b[i2]*(xx-x[i2]) + c[i2]*(xx-x[i2])**2 + d[i2]*(xx-x[i2])**3
    return yy
