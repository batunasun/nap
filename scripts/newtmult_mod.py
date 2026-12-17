# newtmult: «Хэрэглээний тоон аргууд», 12-р бүлэг, Зураг 12.4
# Хэрэглэх: from newtmult_mod import newtmult
import numpy as np


def newtmult(fandJ,x0,es=1.e-7,maxit=20):
    """
    Шугаман бус алгебрын тэгшитгэлийн системийг Ньютон-Рафсоны аргаар бодно
    Оролт:
    fandJ = f ба Якобийн матрицын утгыг өгөх функцийн нэр
    x0 = x-ийн анхны таамгууд
    es = нийлэлтийн хүлцэл (анхдагч = 1.e-7)
    maxit = итерацийн хязгаар (анхдагч = 20)
    Гаралт:
    x = шийд
    f = шийд дэх функцийн утгууд
    ea = харьцангуй алдаа
    iter = хийсэн итерацийн тоо
    """
    n,m = np.shape(x0) # тэгшитгэлийн тоог n-д авах
    x = np.zeros((n,m))
    for i in range(n): # x-д анхны утга оноох
        x[i] = x0[i]
    for i in range(maxit):
        f,J = fandJ(x) # функцийн утгууд ба Якобианыг авах
        dx = np.linalg.inv(J).dot(f) # Ньютон-Рафсоны итераци
        x = x - dx
        ers = dx/x
        ea = max(abs(ers))
        if ea < es: break # нийлэлтийг шалгах
    if i == maxit:
        return 'iteration limit reached'
    else:
        return x,f,ea,i+1 # шийд амжилттай олдвол энд хүрнэ
