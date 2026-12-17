# odesimp: «Хэрэглээний тоон аргууд», 3-р бүлэг
# Хэрэглэх: from odesimp_mod import odesimp


def odesimp(dydt, dt, ti, tf, yi):
    t = ti; y = yi; h = dt
    while True:
        if t + dt > tf:
            h = tf - t
        y = y + dydt(y) * h
        t = t + h
        if t >= tf:
            break
    return y
