# GaussSeidel: «Хэрэглээний тоон аргууд», 12-р бүлэг, Зураг 12.2
# Хэрэглэх: from GaussSeidel_mod import GaussSeidel
import numpy as np


def GaussSeidel(A,b,es=1.e-7,maxit=50):
    """
    Шугаман алгебрын тэгшитгэлийн системийг
    релаксацигүй Гаусс-Зейделийн аргаар
    бодно
    Оролт:
    A = коэффициентийн матриц
    b = тогтмол вектор
    es = зогсоох шалгуур (анхдагч = 1.e-7)
    maxit = итерацийн хамгийн их тоо (анхдагч = 50)
    Гаралт:
    x = шийдийн вектор
    """
    n,m = np.shape(A)
    if n != m :
        return 'Coefficient matrix must be square'
    C = np.zeros((n,n))
    x = np.zeros((n,1))
    for i in range(n): # диагональ дээрээ тэгтэй C матриц байгуулах
        for j in range(n):
            if i != j:
                C[i,j] = A[i,j]
    d = np.zeros((n,1))
    for i in range(n): # C-ийн элементүүдийг A-ийн гол элементүүдэд хуваах
        C[i,0:n] = C[i,0:n]/A[i,i]
        d[i] = b[i]/A[i,i]
    ea = np.zeros((n,1))
    xold = np.zeros((n,1))
    for it in range(maxit): # Гаусс-Зейделийн арга
        for i in range(n):
            xold[i] = x[i] # нийлэлтийг шалгахад зориулж x-үүдийг хадгалах
        for i in range(n):
            x[i] = d[i] - C[i,:].dot(x) # x-үүдийг нэг нэгээр нь шинэчлэх
            if x[i] != 0:
                ea[i] = abs((x[i]-xold[i])/x[i]) # өөрчлөлтийн алдааг тооцоолох
        if np.max(ea) < es: # зогсоох шалгуур хангагдвал for давталтаас гарах
            break
    if it == maxit: # итерацийн дээд тоонд хүрсэн эсэхийг шалгах
        return 'maximum iterations reached'
    else:
        return x
