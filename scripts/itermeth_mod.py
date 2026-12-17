# itermeth: «Хэрэглээний тоон аргууд», 4-р бүлэг, Зураг 4.2
# Хэрэглэх: from itermeth_mod import itermeth
import math


def itermeth(x, es=1e-4, maxit=50):
    """
    Экспоненциал функцийн Маклорены цувааны задаргаа (math модуль шаардлагатай)
    Оролт:
        x = цувааг тооцоолох утга
        es = зогсоох шалгуур (анхдагч = 1e-4)
        maxit = итерацийн хамгийн их тоо (анхдагч = 50)
    Гаралт:
        fx = функцийн үнэлсэн утга
        ea = ойролцоо харьцангуй алдаа (%)
        iter = итерацийн тоо
    """
    # Эхлүүлэлт
    iter = 1 ; sol = 1 ; ea = 100
    # Итерацийн тооцоолол
    while True:
        solold = sol
        sol = sol + x**iter / math.factorial(iter)
        iter = iter + 1
        if sol != 0: ea = abs((sol - solold) / sol) * 100
        if ea < es or iter == maxit: break
    fx = sol
    return fx, ea, iter
