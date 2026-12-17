# romberg: «Хэрэглээний тоон аргууд», 20-р бүлэг, Зураг 20.2
# Хэрэглэх: from romberg_mod import romberg
import numpy as np


def trap(func,a,b,n=100):
    """
    Нийлмэл трапецын дүрмийн квадратур
    Оролт:
    func = интегралчлах функцийн нэр
    a,b = интегралчлалын хязгаарууд
    n = хэрчмийн тоо (анхдагч = 100)
    Гаралт:
    I = интегралын үнэлгээ
    """
    if b <= a: return 'upper bound must be greater than lower bound'
    x = a
    h = (b-a)/n
    s = func(a)
    for i in range(n-1):
        x = x + h
        s = s + 2*func(x)
    s = s + func(b)
    I = (b-a)*s/2/n
    return I


def romberg(func,a,b,es=1.e-8,maxit=30):
    """
    Ромбергийн интегралчлалын квадратур
    оролт:
        func = интегралчлах функцийн нэр
        a, b = интегралчлалын хязгаарууд
        es = хүссэн харьцангуй алдаа (анхдагч = 1.e-8)
        maxit = итерацийн хязгаар (анхдагч = 30)
    гаралт:
        q = интегралын үнэлгээ
        ea = хүрсэн ойролцоо харьцангуй алдаа
        iter = хийсэн итерацийн тоо
    """
    n = 1
    I = np.zeros((2*maxit,maxit+1))
    I[0,0] = trap(func,a,b,n)
    for iter in range(1,maxit+1):
        n = 2**iter
        I[iter,0] = trap(func,a,b,n)
        for k in range(1,iter+1):
            j = iter-k
            I[j,k] = (4**(k)*I[j+1,k-1] - I[j,k-1])/(4**(k)-1)
        ea = abs((I[0,iter]-I[1,iter-1])/I[0,iter])
        if ea <= es: break
    q = I[0,iter]
    return q,ea,iter
