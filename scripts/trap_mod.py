# trap: «Хэрэглээний тоон аргууд», 19-р бүлэг, Зураг 19.10
# Хэрэглэх: from trap_mod import trap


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
