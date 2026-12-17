# trapuneq: «Хэрэглээний тоон аргууд», 19-р бүлэг, Зураг 19.14
# Хэрэглэх: from trapuneq_mod import trapuneq


def trapuneq(x,y):
    """
    жигд бус алхамтай өгөгдөлд зориулсан трапецын дүрэм
    Оролт:
    x = үл хамаарах хувьсагчийн утгуудын массив
    y = хамаарагч хувьсагчийн утгуудын массив
    Гаралт:
    s = интегралын үнэлгээ
    """
    n = len(x)
    if len(y) != n: return 'x and y arrays must be of equal length'
    for i in range(n-1):
        if x[i+1] < x[i]: return 'x array not in ascending order'
    s = 0
    for k in range(0,n-1):
        s = s + (x[k+1]-x[k])*(y[k+1]+y[k])/2
    return s
