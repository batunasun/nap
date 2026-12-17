# TableLookup2: «Хэрэглээний тоон аргууд», 18-р бүлэг
# Хэрэглэх: from TableLookup2_mod import TableLookup2
import numpy as np


def TableLookup2(Row,Col,RowNames,ColNames,TableData):
    """
    Хоёр хэмжээст хүснэгтээс утга хайх функц.
    Оролт:
        Row = мөрийн массив дахь нэр
        Col = баганын массив дахь нэр
        RowNames = мөрийн нэрсийн массив
        ColNames = баганын нэрсийн массив
        TableData = хүснэгтийн өгөгдлийн хоёр хэмжээст массив
    Гаралт:
        TableValue = хүснэгтээс авсан утга
    """
    n = len(RowNames) ; m = len(ColNames)
    nt = np.size(TableData,0)
    mt = np.size(TableData,1)
    if n != nt or m != mt:
        return 'table information does not conform in size'
    ifind = False
    for i in range(n):
        if Row == RowNames[i]:
            isel = i
            ifind = True
            break
    if not ifind: return 'row name not found in table'
    jfind = False
    for j in range(m):
        if Col == ColNames[j]:
            jsel = j
            jfind = True
            break
    if not jfind: return 'column name not found in table'
    return TableData[isel,jsel]
