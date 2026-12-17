# TableLookup: «Хэрэглээний тоон аргууд», 18-р бүлэг
# Хэрэглэх: from TableLookup_mod import TableLookup


def TableLookup(x,y,xx):
    n = len(x)
    if n != len(y): return 'input arrays must be the same length'
    if xx < x[0] or xx > x[n-1]:
        return 'input value out of range of table'
    for i in range(n):
        if xx == x[i]: # яг тэнцүү эсэхийг шалгах
            return y[i]
        elif x[i] > xx: # завсрын дээд хязгаарыг шалгах
            i2 = i
            break
    xint = (xx-x[i2-1])/(x[i2]-x[i2-1])*(y[i2]-y[i2-1])+y[i2-1]
    return xint
