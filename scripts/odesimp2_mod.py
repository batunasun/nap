# odesimp2: «Хэрэглээний тоон аргууд», 3-р бүлэг
# Хэрэглэх: from odesimp2_mod import odesimp2


def odesimp2(dydt, dt, ti, tf, yi, *args):
    """Эйлерийн аргаар дурын нэгдүгээр эрэмбийн ЕДТ бодох ерөнхий функц."""
    t = ti; y = yi; h = dt
    while True:
        if t + dt > tf:
            h = tf - t
        y = y + dydt(y, *args) * h
        t = t + h
        if t >= tf:
            break
    return y
