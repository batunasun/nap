# Номын Python функцүүд

«Хэрэглээний тоон аргууд» номын Хавсралт D-д жагсаасан 37 функц. Файл бүр нэг функцтэй бөгөөд код нь номынхтой ижил. Дуудахад хэрэгтэй туслах функцийг (жишээ нь `romberg`-т `trap`) мөн файлд нь хавсаргасан.

Файлын нэр бүр `_mod.py` гэж төгсөнө. Жишээ нь `bisect.py` гэвэл Python-ийн стандарт `bisect` модультай давхцах байсан.

## Ашиглах

```python
from bisect_mod import bisect

f = lambda x: x**3 - 6*x**2 + 11*x - 6.1
root, fx, ea, iters = bisect(f, 2.5, 3.5, es=1e-6)
print(root)
```

Google Colab дээр нэг файл татах:

```python
!wget -q https://raw.githubusercontent.com/batunasun/nap/main/scripts/bisect_mod.py
```

## Анхаарах зүйл

- `gaussnaive`, `gausspivot` функцэд баруун талын `b`-г **багана** хэлбэрээр өгнө: `np.array([[7.85], [-19.3], [71.4]])`.
- `GaussSeidel`, `newtmult` нь `maxit`-д хүрсэн ч анхааруулга өгдөггүй (эх номын кодын онцлог, 12-р бүлгийн тайлбарыг үзнэ үү). Үр дүнгээ орлуулж шалгаарай.
- `velocity1`-ийн тэгшитгэл, параметрүүд файл доторх `deriv` функцэд бичигдсэн.
