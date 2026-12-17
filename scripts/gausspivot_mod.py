# gausspivot: «Хэрэглээний тоон аргууд», 9-р бүлэг, Зураг 9.6
# Хэрэглэх: from gausspivot_mod import gausspivot
import numpy as np


def maxrow(avec):
    # баганан векторын хамгийн их утгын
    # мөрийн индексийг тодорхойлох функц
    maxrowind = 0
    n = len(avec)
    amax = abs(avec[0])
    for i in range(1,n):
        if abs(avec[i]) > amax:
            amax = abs(avec[i])
            maxrowind = i
    return maxrowind


def gausspivot(A,b):
    """
    gausspivot: гол элементийг хэсэгчлэн сонгох Гауссын зайлуулах арга
    оролт:
      A = коэффициентийн матриц
      b = тогтмол вектор
    гаралт:
      x = шийдийн вектор
    """
    (n,m) = A.shape
    if n != m:
        return 'Coefficient matrix A must be square'
    nb = n+1
    # өргөтгөсөн матриц байгуулах
    Aug = np.hstack((A,b))
    # шууд зайлуулалт
    for k in range(n-1):
        # гол элементийг хэсэгчлэн сонгох
        imax = maxrow(Aug[k:n,k])
        ipr = imax + k
        if ipr != k: # гол элемент хамгийн их бол мөр солихгүй
            for j in range(k,nb): # k ба ipr мөрийг солих
                temp = Aug[k,j]
                Aug[k,j] = Aug[ipr,j]
                Aug[ipr,j] = temp
        for i in range(k+1,n):
            factor = Aug[i,k]/Aug[k,k]
            Aug[i,k:nb]=Aug[i,k:nb]-factor*Aug[k,k:nb]
    # буцаан орлуулалт
    x = np.zeros([n,1]) # хоосон x массив үүсгэх
    x = np.matrix(x) # matrix төрөлд хөрвүүлэх
    x[n-1]=Aug[n-1,nb-1]/Aug[n-1,n-1]
    for i in range(n-2,-1,-1):
        x[i]=(Aug[i,nb-1]-Aug[i,i+1:n]*x[i+1:n,0])/Aug[i,i]
    return x
