# quadadapt: «Хэрэглээний тоон аргууд», 20-р бүлэг, Зураг 20.6
# Хэрэглэх: from quadadapt_mod import quadadapt


def quadstep(func,a,b,tol,fa,fc,fb):
    h = b - a ; c = (a+b)/2
    fd = func((a+c)/2) ; fe = func((c+b)/2)
    q1 = h/6 * (fa + 4*fc + fb)
    q2 = h/12 * (fa + 4*fd + 2*fc + 4*fe + fb)
    if abs(q1-q2) < tol:
        q = q2 + (q2-q1)/15
    else:
        qa = quadstep(func,a,c,tol,fa,fd,fc)
        qb = quadstep(func,c,b,tol,fc,fe,fb)
        q = qa + qb
    return q


def quadadapt(func,a,b,tol=1.e-8):
    """
    f(x)-ийн a-аас b хүртэлх тодорхой интегралыг тооцоолно
    """
    c = (a+b)/2
    fa = func(a) ; fb = func(b) ; fc = func(c)
    q = quadstep(func,a,b,tol,fa,fc,fb)
    return q
