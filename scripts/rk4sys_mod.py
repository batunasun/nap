# rk4sys: «Хэрэглээний тоон аргууд», 22-р бүлэг, Зураг 22.8
# Хэрэглэх: from rk4sys_mod import rk4sys
import numpy as np


def rk4sys(dydt,tspan,y0,h=-1.,*args):
    """
    ердийн дифференциал тэгшитгэлийн системийг бодох
    дөрөвдүгээр эрэмбийн Рунге–Куттын арга
    оролт:
        dydt = уламжлалуудыг тооцоолох функцийн нэр
        tspan = үл хамаарах хувьсагчийн массив
        y0 = хамаарагч хувьсагчийн анхны утга
        h = алхмын хэмжээ (заавал биш)
        *args = dydt-д дамжуулах нэмэлт аргумент
    гаралт:
        t = үл хамаарах хувьсагчийн утгуудын массив
        y = хамаарагч хувьсагчийн утгуудын массив
    """
    if np.any(np.diff(tspan) < 0): return 'tspan times must be ascending'
    # зөвхөн ti ба tf өгөгдсөн эсэх, h-ийн утгыг шалгах
    if len(tspan) == 2 and h != -1.:
        ti = tspan[0] ; tf = tspan[1]
        nsteps = int((tf-ti)/h)
        t = []
        t.append(ti)
        for i in range(nsteps):  # t-ийн үлдсэн утгуудыг нэмэх
            t.append(ti+(i+1)*h)
        n = len(t)
        if t[n-1] < tf:  # t массив tf-д хүрээгүй эсэхийг шалгах
            t.append(tf)
            n = n+1
    else:
        n = len(tspan)  # tspan алхмын хугацаануудыг агуулсан бол энд
        t = tspan
    neq = len(y0)
    y = np.zeros((n,neq))  # хамаарагч хувьсагчдын 2 хэмжээст массив байгуулах
    for j in range(neq):
        y[0,j] = y0[j]  # эхний элементүүдэд анхны нөхцөлийг оноох
    for i in range(n-1):  # 4-р эрэмбийн РК
        hh = t[i+1] - t[i]
        k1 = dydt(t[i],y[i,:],*args)
        ymid = y[i,:] + k1*hh/2.
        k2 = dydt(t[i]+hh/2.,ymid,*args)
        ymid = y[i,:] + k2*hh/2.
        k3 = dydt(t[i]+hh/2.,ymid,*args)
        yend = y[i,:] + k3*hh
        k4 = dydt(t[i]+hh,yend,*args)
        phi = (k1 + 2.*(k2+k3) + k4)/6.
        y[i+1,:] = y[i,:] + phi*hh
    return t,y
