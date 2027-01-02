"""
Hakem metin karşılaştırması: hedef okunuş ile ASR çıktısı arasındaki karakter / kelime hatası.

Colab'de (seslendir.py) ve yerelde (degerlendir.py, eski turları yeniden puanlama) aynı kod kullanılır.
Whisper duyduğunu günümüz imlâsıyla yazar; iki taraf da aynı biçime getirilir (esitle), böylece yalnız gerçek
seslendirme hatası sayılır. CTC çıktısı eşitlenmeden (harfi harfine) karşılaştırılır.
"""
import re

from okunus import GUNUMUZ, okunus, sayi_yazi


def normalize(text: str) -> str:
    text = re.sub(r"\d+", lambda m: " " + sayi_yazi(int(m.group(0))) + " " if len(m.group(0)) <= 6 else m.group(0), text)
    text = text.replace("İ", "i").replace("I", "ı").lower()
    text = text.translate(str.maketrans("îâû", "iau"))
    text = re.sub(r"[’'`‘]", "", text)
    return " ".join(re.sub(r"[^\wçğıöşü ]+", " ", text).split())


def esitle(metin: str) -> str:
    """Günümüz imlâsı + yazım farkları: çift ünsüz (Hakk/hak, hâssdır/hastır), izafet ünlüsü (huzurı/huzuru),
    eklerin kesme ve tireyle ayrılması (Ekber'den, daire-i)."""
    metin = re.sub(r"\b[Hh]z\.\s*", "Hazret-i ", metin)   # Whisper "Hazret-i"yi "Hz." diye kısaltıyor
    t = normalize(okunus(metin, [], GUNUMUZ))
    t = re.sub(r"([bcçdfgğhjklmnprsştvyz])\1", r"\1", t)   # çift ünsüz: hâssdır/hastır, Hakk/hak
    t = re.sub(r"(?<=\w)[ıiuü]\b", "i", t)
    return t


def distance(a, b) -> int:
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        prev, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            prev, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, prev + (x != y))
    return row[-1]


def hata(ref: str, hyp: str, esit: bool = False) -> dict:
    r, h = (esitle(ref), esitle(hyp)) if esit else (normalize(ref), normalize(hyp))
    rn, hn = r.replace(" ", ""), h.replace(" ", "")
    return {"cer": round(distance(rn, hn) / max(1, len(rn)), 4),   # boşluksuz: "fil hakika" = "filhakika"
            "wer": round(distance(r.split(), h.split()) / max(1, len(r.split())), 4)}


def yerel_hata(ifade: str, hyp: str, esit: bool = True) -> float:
    """İfadenin (ör. bir tamlama) duyulan metin içindeki en iyi eşleşmesinin karakter hatası (yarı-global hizalama:
    duyulan metinde başlangıç ve bitiş serbest). Boşluklar yok sayılır."""
    # İzafet ünlüsü (ı/i/u/ü) yazımı duyana göre değişir (Babı Ali / Babıali / Bab-ı Ali); dar ünlüler eşitlenir.
    dar = str.maketrans("ıuü", "iii")
    r = (esitle(ifade) if esit else normalize(ifade)).replace(" ", "").translate(dar)
    h = (esitle(hyp) if esit else normalize(hyp)).replace(" ", "").translate(dar)
    if not r:
        return 0.0
    onceki = [0] * (len(h) + 1)          # duyulan metnin her yerinden başlanabilir
    for i, x in enumerate(r, 1):
        simdi = [i] + [0] * len(h)
        for j, y in enumerate(h, 1):
            simdi[j] = min(onceki[j] + 1, simdi[j - 1] + 1, onceki[j - 1] + (x != y))
        onceki = simdi
    return round(min(onceki) / len(r), 4)


IZAFET = r"[\wâîûÂÎÛ‘’']+-(?:[ıiuü]|yı|yi)\s+[\wâîûÂÎÛ‘’']+"


def tamlamalar(metin: str) -> list[str]:
    import re as _re
    return _re.findall(IZAFET, metin)


def _sade_kelime(w: str) -> str:
    """Kelimeyi imlâ farklarından arındırır; gerçek ses hatası kalır (zilleti/zilledi, önsöz/ünsöz ayrı; oldı/oldu aynı)."""
    w = re.sub(r"[^a-zçğıöşü]", "", w.replace("I", "ı").replace("İ", "i").lower().translate(str.maketrans("âîûñ", "aiun")))
    w = w.replace("ğ", "")
    w = re.sub(r"(?<=[aeıioöuü])y(?![aeıioöuü])", "i", w)                                           # harkail/harkayl
    w = re.sub(r"[bdcg](?=l[ae]r)", lambda m: {"b": "p", "d": "t", "c": "ç", "g": "k"}[m.group(0)], w)  # virdler/virtler
    w = re.sub(r"([bcçdfgkpstşhz])\1", r"\1", w)                                                      # hulddür/huldür
    w = re.sub(r"[bcçdfgkpstşhz]{2,}", lambda m: m.group(0).translate(str.maketrans("bdcgz", "ptçks")), w)  # şirkden/şirkten
    w = re.sub(r"(.)\1", r"\1", w)
    w = re.sub(r"(?<=[aeıioöuü])[gy](?=[aeıioöuü])", "", w)                                          # oldugına/olduğuna
    w = re.sub(r"(.)\1", r"\1", w.replace("u", "ı").replace("ü", "i"))                              # bilür/bilir
    w = re.sub(r"ı(?=[^aeıioöuü]*$)", "i", w)                                                         # nurı/nuri
    return w[:-1] + w[-1:].translate(str.maketrans("bdcg", "ptçk"))


def _ayni(s: str, x: str) -> bool:
    """Aynı kelime mi? Sondaki çift ünsüzün arasına giren ünlü Türkçede olağan söyleyiştir (cism/cisim, fehm/fehem)."""
    return s == x or s == re.sub(r"(?<=[^aeıioöuü])[ie](?=[^aeıioöuü]$)", "", x) or x == re.sub(
        r"(?<=[^aeıioöuü])i(?=[^aeıioöuü]$)", "", s)                                                  # beyit/beyt


def _karsilik(ref: str, hyp: str) -> list[tuple[str, str]]:
    """Her hedef kelimenin duyulan metindeki karşılığı; harf düzeyinde hizalanır, bitişik/ayrı yazım fark sayılmaz."""
    import difflib

    def h(s):
        return re.sub(r"[^a-zçğıöşü]", "", s.replace("I", "ı").replace("İ", "i").lower().translate(str.maketrans("âîûñ", "aiun")))
    kelimeler = [w for w in (h(x) for x in ref.split()) if w]
    d = h(hyp)
    islem = difflib.SequenceMatcher(None, "".join(kelimeler), d, autojunk=False).get_opcodes()
    cikti, bas = [], 0
    for w in kelimeler:
        a, b, t = bas, bas + len(w), ""
        bas = b
        for tur, i1, i2, j1, j2 in islem:
            if tur == "insert":
                t += d[j1:j2] if a < i1 < b else ""
                continue
            s, e = max(a, i1), min(b, i2)
            if s < e:
                t += d[j1:j2] if tur != "equal" and i1 >= a and i2 <= b else d[min(j2, j1 + s - i1):min(j2, j1 + e - i1)]
        cikti.append((w, t))
    return cikti


def bolunen_sayilar(ref: str, whisper: str) -> list[list[str]]:
    """Sayının ortasındaki yersiz durak: "dokuz yüz doksan | iki bin" okunursa Whisper "990, 2487" ya da "990.2487"
    yazar. Kelimeler aynı kaldığı için CER bunu görmez. Yalnız hedefte arada noktalama yokken sayılır (deneyler/2026-12-23-neon.md, 38. bölüm)."""
    h, c = re.sub(r"\s+", " ", ref.lower()), []
    virgullu = re.finditer(r"(?=(?<![\d.])(\d[\d.]*), (\d[\d.]*))", whisper)
    noktali = re.finditer(r"(?<!\d)(\d{1,3})\.(\d{4,6})(?!\d)", whisper)
    for m in [*virgullu, *noktali]:
        sol, sag = (re.sub(r"\D", "", x) for x in m.groups())
        if max(len(sol), len(sag)) <= 9:
            sol, sag = sayi_yazi(int(sol)), sayi_yazi(int(sag))
            if re.search(rf"\b{sol} {sag}", h):
                c.append([sol.split()[-1], f"{m.group(1)}, {m.group(2)}", ""])
    return c


def yanlis_kelimeler(ref: str, whisper: str, ctc: str) -> list[list[str]]:
    """İki hakemin de hedeften farklı VE birbirine yakın duyduğu kelimeler: [hedef, whisper, ctc].

    Cümle ortalaması (cer) uzun cümlede tek yanlış kelimeyi gizliyor: 250 harfte "zilleti -> zilledi" %0,4 eder ve cümle
    temiz sayılır. 2026-12-23'te Gemini Neon'un iki dinlemede doğruladığı kusurlarla sınandı (deneyler/2026-12-23-neon.md)."""
    if not ctc:
        return []
    c = []
    for (w, x), (_, y) in zip(_karsilik(ref, whisper), _karsilik(ref, ctc)):
        s, a, b = _sade_kelime(w), _sade_kelime(x), _sade_kelime(y)
        if len(s) >= 3 and w != "ile" and not _ayni(s, a) and not _ayni(s, b) and distance(a, b) <= min(distance(s, a), distance(s, b)):
            c.append([w, x, y])
    return c + bolunen_sayilar(ref, whisper)
