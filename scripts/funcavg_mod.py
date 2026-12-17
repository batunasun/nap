# funcavg: «Хэрэглээний тоон аргууд», 3-р бүлэг
# Хэрэглэх: from funcavg_mod import funcavg
import numpy as np


def funcavg(f, a, b, n):
    """
    өгсөн муж дахь функцийн дундаж утгыг тооцоолно
    numpy модулийг импортолсон байх шаардлагатай
    оролт:
    f = утгыг нь тооцоолох функц
    a = мужийн доод хязгаар
    b = мужийн дээд хязгаар
    n = завсрын тоо
    гаралт:
    favg = функцийн дундаж утга
    """
    x = np.linspace(a, b, n)
    y = f(x)
    favg = np.average(y)
    return favg
