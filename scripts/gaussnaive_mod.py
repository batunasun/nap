# gaussnaive: «Хэрэглээний тоон аргууд», 9-р бүлэг, Зураг 9.4
# Хэрэглэх: from gaussnaive_mod import gaussnaive
import numpy as np


def gaussnaive(A,b):
    """
    gaussnaive: энгийн Гауссын зайлуулах арга
    оролт:
      A = коэффициентийн матриц
      b = тогтмол вектор
    гаралт:
      x = шийдийн вектор
    """
    (n,m) = A.shape
    #n = nm[0]
    #m = nm[1]
    if n != m:
        return 'Coefficient matrix A must be square'
    nb = n+1
    # өргөтгөсөн матриц байгуулах
    Aug = np.hstack((A,b))
    # шууд зайлуулалт
    for k in range(n-1):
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
