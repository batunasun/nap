# loess: «Хэрэглээний тоон аргууд», 18-р бүлэг, Зураг 18.15
# Хэрэглэх: from loess_mod import loess
import numpy as np


def sortdist(dist,n):
    """
    dist массивыг оруулан эрэмбэлэх аргаар (insertion sort)
    эрэмбэлж sdist массивт хийх функц;
    зайнуудын анхны индексүүд ind-д хадгалагдана
    """
    pos = np.zeros((n),dtype=bool)
    ind = np.zeros((n),dtype=np.int16)
    sdist = np.zeros((n))
    for i in range(n):
        pos[i] = False
    maxdist = np.max(dist)
    for i in range(n):
        mindist = maxdist
        for j in range(n):
            if dist[j] <= mindist and not pos[j]:
                mindist = dist[j]
                minloc = j
        sdist[i] = mindist
        ind[i] = minloc
        pos[minloc] = True
    return sdist,ind


def loess(x0,x,y,alpha):
    """
    {x,y} цуваанд loess гөлгөршүүлэлт хийнэ
    Оролт:
        x0 = интерполяц хийх үл хамаарах хувьсагчийн утга
        x = үл хамаарах хувьсагчийн цуваа
        y = хамаарагч хувьсагчийн цуваа
        alpha = 0-ээс 1-ийн хоорондох гөлгөршүүлэх параметр
    Гаралт:
        ys = y-ийн гөлгөршүүлсэн утгууд
    """
    n = len(x)
    if n != len(y): return 'x and y series must be of same length'
    k = int(alpha*n) # loess-д хэдэн өгөгдөл ашиглах вэ?
    # зайн массивыг тооцоолох
    dist = np.zeros((n))
    for i in range(n):
        dist[i] = abs(x0-x[i])
    # зайн массивыг дагалдах индексийн
    # массивын хамт эрэмбэлэх
    sdist,ind = sortdist(dist,n)
    # x0-д хамгийн ойр x ба y өгөгдлийг ялгаж авах
    Nx = np.zeros((k))
    Ny = np.zeros((k))
    for i in range(k):
        Nx[i] = x[ind[i]]
        Ny[i] = y[ind[i]]
    # жин тооцоолох утгыг хамгийн
    # хол зайд үндэслэн оноох
    delx0 = sdist[k]
    # sdist массивын үлдсэн хэсгийг тэглэх
    for i in range(k,n):
        sdist[i] = 0
    # жингүүд ба жингийн диагональ
    # матрицыг тооцоолох
    z = np.zeros((k))
    w = np.zeros((k))
    for i in range(k):
        z[i] = sdist[i]/delx0
        w[i] = (1-z[i]**3)**3
    W = np.zeros((k,k))
    for i in range((k)):
        W[i,i] = w[i]
    # X матрицыг байгуулах
    X = np.zeros((k,3))
    for i in range(k):
        X[i,0] = Nx[i]**2
        X[i,1] = Nx[i]
        X[i,2] = 1
    # нормаль тэгшитгэлүүдийн
    # коэффициентийн матриц ба
    # тогтмол векторыг зохиох
    Xt = np.transpose(X)
    XtW = np.dot(Xt,W)
    Xcoef = np.dot(XtW,X)
    const = np.dot(XtW,Ny)
    # нормаль тэгшитгэлүүдийг бодох
    b = np.linalg.solve(Xcoef,const)
    # коэффициентүүдийг интерполяцад ашиглах
    yhat0 = b[0]*x0**2 + b[1]*x0 + b[2]
    return yhat0
