# csplinesm: «Хэрэглээний тоон аргууд», 18-р бүлэг, Зураг 18.12
# Хэрэглэх: from csplinesm_mod import csplinesm
import numpy as np


def csplinesm(x,y,xx,lam,sdest):
    mu = 2*(1-lam)/lam/3
    m = len(x)
    if len(y) != m: return 'x and y arrays must be the same length'
    n = m - 1
    h = np.zeros((n)) # x завсруудыг тооцоолох
    for i in range(n):
        h[i] = x[i+1] - x[i]
    # R ба Q' матрицын элементүүдийг тооцоолох
    p = np.zeros((n))
    for i in range(1,n):
        p[i] = 2*(h[i]+h[i-1])
    r = np.zeros((n))
    for i in range((n)):
        r[i] = 3/h[i]
    f = np.zeros((n))
    for i in range(1,n):
        f[i] = -3*(1/h[i-1]+1/h[i])
    # R матрицыг байгуулах
    R = np.zeros((n-1,n-1))
    for i in range(n-2):
        R[i,i] = p[i+1]
        R[i+1,i] = h[i+1]
        R[i,i+1] = h[i+1]
    R[n-2,n-2] = p[n-1]
    Qp = np.zeros((n-1,n+1))
    for i in range(n-2):
        Qp[i,i] = r[i]
        Qp[i,i+1] = f[i+1]
        Qp[i,i+2] = r[i+1]
    Qp[n-2,n-1] = f[n-1]
    Qp[n-2,n-2] = r[n-2]
    Qp[n-2,n] = r[n-1]
    # Q'-ээс Q-г гаргах
    Q = np.transpose(Qp)
    # сигмагийн үнэлгээний диагональ матриц
    SigMat = np.zeros((n+1,n+1))
    for i in range(n+1):
        SigMat[i,i] = sdest
    # c-г олох шугаман тэгшитгэлүүдийг байгуулах
    Qt = np.dot(Qp,SigMat)
    Qcoef = np.dot(Qt,Q)
    Qcoef = Qcoef*mu + R
    const = np.dot(Qp,y)
    # c-г бодож олох
    c = np.linalg.solve(Qcoef,const)
    # a-г бодож олох
    SigQ = np.dot(SigMat,Q)
    yc = np.dot(SigQ,c)
    yc = yc*mu
    a = y - yc
    # d ба b-г бодож олох
    d = np.zeros((n))
    b = np.zeros((n))
    cx = np.zeros((n+1))
    for i in range(1,n):
        cx[i] = c[i-1]
    for i in range(n):
        d[i] = (cx[i+1]-cx[i])/3/h[i]
        b[i] = (a[i+1]-a[i])/h[i] - (cx[i+1]+2*cx[i])*h[i]/3
    # интерполяцийг тооцоолох
    i2 = n-1
    for i in range(1,m): # xx-ийг агуулсан завсрыг олох
        if x[i] > xx:
            i2 = i-1
            break
    yy = a[i2] + b[i2]*(xx-x[i2]) + cx[i2]*(xx-x[i2])**2 + d[i2]*(xx-x[i2])**3
    # интерполяцилсан утга ба сплайны коэффициентийн массивуудыг буцаах
    return yy,a,b,cx,d
