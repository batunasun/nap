# TableLookupBin: «Хэрэглээний тоон аргууд», 18-р бүлэг
# Хэрэглэх: from TableLookupBin_mod import TableLookupBin


def TableLookupBin(x,y,xx):
    n = len(x)
    if n != len(y): return 'input arrays must be the same length'
    if xx < x[0] or xx > x[n-1]:
        return 'input value out of range of table'
    iL = 0 ; iU = n-1
    while True:
        if iU - iL <= 1: break # индексийн зөрүү 1 болоход гарах
        iM = int((iL+iU)/2) # дунд цэгийн индексийг тооцоолох
        if x[iM] == xx: # яг тэнцүү эсэхийг шалгах
            return y[iM]
        elif x[iM] < xx: # дээд эсвэл доод индексийг өөрчлөх
            iL = iM
        else:
            iU = iM
    xint = (xx-x[iL])/(x[iU]-x[iL])*(y[iU]-y[iL])+y[iL]
    return xint
