# goldmin: «Хэрэглээний тоон аргууд», 7-р бүлэг, Зураг 7.7
# Хэрэглэх: from goldmin_mod import goldmin
import numpy as np


def goldmin(f,xl,xu,Ea=1.e-7,maxit=30):
    """
    f(x)-ийн минимумыг алтан огтлолын хайлтаар олно
    оролт:
      f = функцийн нэр
      xl = доод анхны таамаг
      xu = дээд анхны таамаг
      Ea = абсолют харьцангуй алдааны шалгуур (анхдагч = 1.e-7)
      maxit = итерацийн хамгийн их тоо (анхдагч = 30)
    гаралт:
      xopt = минимумын байрлал
      f(xopt) = минимум дахь функцийн утга
      ea = хүрсэн абсолют харьцангуй алдаа
      i+1 = шаардагдсан итерацийн тоо
    """
    phi = (1+np.sqrt(5))/2
    d = (phi - 1)*(xu-xl)
    x1 = xl + d ; f1 = f(x1)
    x2 = xu - d ; f2 = f(x2)
    for i in range(maxit):
        xint = xu - xl
        if f1 < f2:
            xopt = x1
            xl = x2
            x2 = x1
            f2 = f1
            x1 = xl + (phi-1)*(xu-xl)
            f1 = f(x1)
        else:
            xopt = x2
            xu = x1
            x1 = x2
            f1 = f2
            x2 = xu - (phi-1)*(xu-xl)
            f2 = f(x2)
        if xopt != 0:
            ea = (2-phi)*abs(xint/xopt)
        if ea <= Ea: break
    return xopt,f(xopt),ea,i+1
