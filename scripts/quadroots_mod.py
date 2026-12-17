# quadroots: «Хэрэглээний тоон аргууд», 3-р бүлэг
# Хэрэглэх: from quadroots_mod import quadroots


def quadroots(a, b, c):
    """
    Квадрат тэгшитгэлийн бодит болон комплекс язгуурыг олно.
    Оролт: a, b, c коэффициентүүд
    Гаралт: r1, i1, r2, i2 (1 ба 2-р язгуурын бодит ба төсөөллийн хэсэг)
    """
    import math
    if a == 0:
        # Тусгай тохиолдлууд
        if b != 0:
            r1 = -c / b
            return r1
        else:
            print('Trivial solution. Try again.')
    else:
        # Квадрат тэгшитгэлийн томьёо
        d = b**2 - 4 * a * c
        if d >= 0:
            # Бодит язгуурууд
            r1 = (-b + math.sqrt(d)) / (2 * a)
            r2 = (-b - math.sqrt(d)) / (2 * a)
            i1 = 0
            i2 = 0
        else:
            # Комплекс язгуурууд
            r1 = -b / (2 * a)
            i1 = math.sqrt(abs(d)) / (2 * a)
            r2 = r1
            i2 = -i1
        return r1, i1, r2, i2
