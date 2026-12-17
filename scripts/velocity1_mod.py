# velocity1: «Хэрэглээний тоон аргууд», 3-р бүлэг
# Хэрэглэх: from velocity1_mod import velocity1


def deriv(v):
    g = 9.81; m = 68.1; cd = 0.25
    return g - (cd / m) * v * abs(v)


def velocity1(dt, ti, tf, vi):
    t = ti; v = vi
    n = int((tf - ti) / dt)
    for i in range(n):
        dvdt = deriv(v)
        v = v + dvdt * dt
        t = t + dt
    return v
