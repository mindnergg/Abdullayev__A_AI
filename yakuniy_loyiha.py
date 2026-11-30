# Yakuniy loyiha — 4-karta. Kafe sharhlari

# 1-qadam. Karta
KARTA = 4
assert type(KARTA) is int and 1 <= KARTA <= 7
print("Karta:", KARTA)


# 2-qadam. Ma’lumot
from pathlib import Path
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline

df = pd.read_csv(Path(__file__).resolve().parent / "data" / "kafe.csv")
print("Qatorlar soni:", len(df))
print("Ustunlar:", df.columns.tolist())
print("Sinflar soni:", df["baho"].value_counts().sort_index().to_dict())
print(df.head().to_string(index=False))


# 3-qadam. Model
X_train, X_test, y_train, y_test = train_test_split(
    df["matn"], df["baho"], test_size=0.30, random_state=42, stratify=df["baho"]
)
IJOBIY_SOZLAR = set((
    "mazali yaxshi xushmuomala arzon xushbo'y toza shinam a'lo tez yumshoq "
    "yoqimli yangi mehribon yoqdi zo'r shirin sifatli qulay chiroyli arziydi "
    "mamnun ajoyib hamyonbop mukammal muloyim"
).split())
SALBIY_SOZLAR = set((
    "sovuq sekin qo'pol qimmat iflos mazasiz qattiq kelmayman yo'q baland "
    "qotib kichik beparvo yoqmadi eski yoqimsiz xato yomon yog'li sho'r "
    "achchiq tor shovqinli kech achindim buzildi sust bemaza kuygan noqulay jirkanch"
).split())


def belgila(matn):
    matn = matn.lower().replace("‘", "'").replace("’", "'").replace("ʻ", "'")
    sozlar = set(re.findall(r"[a-z]+(?:'[a-z]+)*", matn))
    ijobiy = ["ijobiybelgi"] * len(sozlar & IJOBIY_SOZLAR)
    salbiy = ["salbiybelgi"] * len(sozlar & SALBIY_SOZLAR)
    return " ".join([matn, *ijobiy, *salbiy])


model = make_pipeline(
    CountVectorizer(preprocessor=belgila, ngram_range=(1, 2)),
    LogisticRegression(max_iter=1000),
)
model.fit(X_train, y_train)
print(f"O‘qitish: {len(X_train)} ta. Test: {len(X_test)} ta.")


# 4-qadam. Tekshirish
bashoratlar = model.predict(X_test)
metrika = float(accuracy_score(y_test, bashoratlar))
metrika_nomi = "Aniqlik (accuracy)"
assert 0 <= metrika <= 1 and metrika_nomi.strip()
togri_soni = int((y_test.to_numpy() == bashoratlar).sum())
print(f"{metrika_nomi}: {metrika:.2%} ({togri_soni}/{len(y_test)})")


# 5-qadam. `ishlat` funksiyasi
def ishlat(sharh):
    if not isinstance(sharh, str) or not sharh.strip():
        raise ValueError("Bo‘sh bo‘lmagan sharh matnini kiriting.")
    return int(model.predict([sharh])[0])


# 6-qadam. Model qayerda adashdi?
xatolar = [
    {"sharh": sharh, "haqiqiy": int(haqiqiy), "bashorat": int(bashorat)}
    for sharh, haqiqiy, bashorat in zip(X_test, y_test, bashoratlar)
    if haqiqiy != bashorat
]
assert isinstance(xatolar, list) and len(xatolar) >= 2
for xato in xatolar:
    print(f"{xato['sharh']} → kutilgan: {xato['haqiqiy']}, model: {xato['bashorat']}")


# 7-qadam. Tahlil va himoya
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Kafe sharhini baholash")
    parser.add_argument("sharh", nargs="?", default="Ovqat juda mazali")
    args = parser.parse_args()

    print("\nModel qayerda va nega adashdi?")
    print("1. 'Bir soat kutdik' — haqiqiy baho 0, bashorat 1. "
          "Model kutish vaqti orqali ifodalangan norozilikni ajrata olmadi.")
    print("2. 'Lag‘mon xamir bo‘lib qolgan' — haqiqiy baho 0, bashorat 1. "
          "Iboraning salbiy ma’nosi kontekst orqali ifodalangan.")

    print("\nXulosa")
    print("CountVectorizer va LogisticRegression sharhlarni ikki sinfga ajratdi. "
          f"Testdagi {len(y_test)} ta sharhdan {togri_soni} tasi to‘g‘ri baholandi ({metrika:.2%}). "
          "Bilvosita shikoyatlarni ko‘proq yig‘ib, natijani yangi test to‘plamida o‘lchash mumkin.")

    natija = ishlat(args.sharh)
    izoh = {0: "salbiy", 1: "ijobiy"}
    print(f"\nHimoya namunasi: {args.sharh} → {natija} ({izoh[natija]})")
