# 📚 Quarto Book Template

Монгол хэл дээр цахим ном, сурах бичиг, сургалтын материал бүтээхэд зориулсан **Quarto Book** загвар.

🌐 [GitHub Repository](https://github.com/batunasun/quarto-book-template)

## ✨ Онцлог

- 🇲🇳 Монгол хэлний тохиргоо
- 🌗 Light / Dark mode
- 📱 Гар утсанд зохицсон дизайн
- 🔢 Математикийн томьёо, дугаарлалт
- 📊 Зураг, хүснэгт, эшлэл
- 💻 R болон Python кодын дэмжлэг
- 🌐 GitHub Pages-д нийтлэх боломж

## 🚀 Шинэ ном үүсгэх

1. GitHub дээр **Use this template** ашиглах эсвэл төслийн хавтсыг хуулах.
2. `_quarto.yml` файлд номын нэр, зохиогч, бүлгүүдийг тохируулах.
3. `index.qmd` файлд номын танилцуулгыг бичих.
4. Шинэ `.qmd` бүлгүүд нэмэх.
5. `images/` хавтасны зураг, логог солих.
6. Номыг бүтээж шалгах.

```bash
quarto render
quarto preview
```

## 🌐 GitHub Pages-д нийтлэх

Номыг бүтээж нийтлэх:

```bash
quarto publish gh-pages
```

Өмнө нь бүтээсэн номыг нийтлэх:

```bash
quarto render
quarto publish gh-pages --no-render
```

GitHub Actions ашиглан автоматаар нийтлэх бол
`.github/workflows/publish.yml` файлын тохиргоог шалгана.

## 📁 Үндсэн файлууд

| Файл | Зориулалт |
|---|---|
| `_quarto.yml` | Номын үндсэн тохиргоо |
| `index.qmd` | Нүүр хуудас |
| `1.qmd` | Жишээ бүлэг |
| `custom.css` | Номын дизайн |
| `references.bib` | Ном зүй |
| `images/` | Зураг, лого |
| `.github/workflows/` | Автомат нийтлэлт |

## 🛠 Шаардлагатай программ

- [Quarto](https://quarto.org/)
- [Positron](https://positron.posit.co/) эсвэл [VS Code](https://code.visualstudio.com/)
- [Git](https://git-scm.com/) болон GitHub бүртгэл
- R эсвэл Python (тухайн хэлний код ажиллуулах бол)

## 👤 Зохиогч

**Д. Батнасан**

Математикийн тэнхим, ахлах багш
