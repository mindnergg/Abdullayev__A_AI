[README.md](https://github.com/user-attachments/files/35639226/README.md)[Uploadi# Kafe sharhlarini tasniflash · 4-karta

Python loyihasi o‘zbek tilidagi kafe sharhlarini ikki sinfga ajratadi: `1` — ijobiy, `0` — salbiy. Model `CountVectorizer` va `LogisticRegression` yordamida sharhlardagi so‘zlar va ikki so‘zli birikmalar asosida bashorat qiladi.

## GitHub’dan yuklab olish va o‘rnatish

1. GitHub’dagi loyiha sahifasida **Code → Download ZIP** tugmasini bosing va ZIP faylni oching. Agar repozitoriyga loyiha alohida ZIP fayl sifatida joylangan bo‘lsa, o‘sha ZIP faylni ham oching.
2. VS Code’da **File → Open Folder** orqali `requirements.txt` fayli turgan papkani oching.
3. Python **3.11 yoki undan yangi** versiyasi o‘rnatilganini tekshiring va VS Code terminalida kutubxonalarni o‘rnating.

   ```powershell
   python --version
   python -m pip install -r requirements.txt
   ```

   Windows’da `python` buyrug‘i ishlamasa, buyruqlarda uning o‘rniga `py` ni ishlating.

## Terminalda ishga tushirish

Loyiha papkasidagi terminalda quyidagi buyruqni bajaring. Qo‘shtirnoq ichidagi matnni o‘z sharhingizga almashtirishingiz mumkin.

```powershell
python yakuniy_loyiha.py "Ovqat juda mazali"
```

Dastur modelni o‘qitadi, test aniqligi va xato misollarini chiqaradi, so‘ng kiritilgan sharh uchun natijani ko‘rsatadi. Yuqoridagi misolda oxirgi qator quyidagicha chiqadi.

```text
Himoya namunasi: Ovqat juda mazali → 1 (ijobiy)
```

## VS Code’da Jupyter daftarini ochish

1. VS Code’ga **Python** va **Jupyter** kengaytmalarini o‘rnating.
2. `Yakuniy_loyiha.ipynb` faylini oching va **Select Kernel** orqali kutubxonalarni o‘rnatgan Python muhitini tanlang.
3. **Run All** tugmasini bosing. Yangi sharhni sinash uchun oxirgi katakdagi `sharh` qiymatini o‘zgartiring va o‘sha katakni qayta ishga tushiring.

## Loyiha fayllari

| Fayl | Vazifasi |
| --- | --- |
| `yakuniy_loyiha.py` | Modelni terminalda o‘qitadi, tekshiradi va berilgan sharhni baholaydi. |
| `Yakuniy_loyiha.ipynb` | Loyihaning 7 qadami, kod, natija va xatolar tahlilini ko‘rsatadi. |
| `data/kafe.csv` | 60 ta sharh va ularning bahosini saqlaydi. Ustunlari — `matn` va `baho`. |
| `requirements.txt` | Kerakli Python kutubxonalari va versiyalarini belgilaydi. |

## Sinov natijasi

Model 42 ta sharhda o‘qitildi va 18 ta sharhda tekshirildi. Shu testdagi aniqlik **83,33% (15/18)**. Ijobiy va salbiy so‘zlar ro‘yxati dastlabki xatolar tahlilidan keyin qo‘shilgan. Yangi sharhlardagi aniqlikni baholash uchun alohida test to‘plami kerak.ng README.md…]()
