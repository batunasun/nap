# eulode: «Хэрэглээний тоон аргууд», 22-р бүлэг, Зураг 22.3
# Хэрэглэх: from eulode_mod import eulode
import numpy as np


def eulode(dydt,tspan,y0,h,*args):
    """
    анхны нөхцөлтэй нэг ердийн дифференциал тэгшитгэлийг Эйлерийн аргаар бодно
    оролт:
        dydt = уламжлалыг тооцоолох функцийн нэр
        tspan = [ti,tf] массив; энд ti ба tf нь
                үл хамаарах хувьсагчийн
                анхны ба эцсийн утга
        y0 = хамаарагч хувьсагчийн анхны утга
        h = алхмын хэмжээ
        *args = dydt-д дамжуулах нэмэлт аргумент
    гаралт:
        t = үл хамаарах хувьсагчийн утгуудын массив
        y = хамаарагч хувьсагчийн утгуудын массив
    """
    ti = tspan[0] ; tf = tspan[1]
    if not(tf>ti+h): return 'upper limit must be greater than lower limit'
    t = []
    t.append(ti) # t массивыг ti-ээр эхлүүлэх
    nsteps = int((tf-ti)/h)
    for i in range(nsteps): # t-ийн үлдсэн утгуудыг нэмэх
        t.append(ti+(i+1)*h)
    n = len(t)
    if t[n-1] < tf: # t массив tf-д хүрээгүй эсэхийг шалгах
        t.append(tf)
        n = n+1
    y = np.zeros((n)) ; y[0] = y0 # y массивт анхны утга оноох
    for i in range(n-1):
        y[i+1] = y[i] + dydt(t[i],y[i],*args)*(t[i+1]-t[i]) # Эйлерийн алхам
    return t,y
