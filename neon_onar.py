"""Neon'un doğruladığı kusurlu cümleleri yeniden ürettirir ve en iyi adayı yine Neon'a seçtirir (tur tur, temizlenene dek).

  python3 neon_onar.py yargi <paket no>
      yalnız konuşma tanımanın işaretlediği cümleleri Neon'a üçer kez tek başına dinletir; üçünde de temizse listeden düşer
  python3 neon_onar.py paket <konu> <paket no>... [--varyant v.json] [--tohum 10] [--adet 3]
      iterasyonlar/neon/<no>.kesin.json içindeki kusurlardan (ya da önceki turda açık kalanlardan) dist/is-<konu>.zip
  python3 neon_onar.py sec <konu>
      iterasyonlar/<konu>/ (sonuc.json, secilen/) adaylarını dinletir; temiz olanı paketteki cümlenin yerine koyar,
      paketin ornek.mp3 ve altyazi.srt dosyalarını yeniden kurar, açık kalanları <no>.acik.json'a yazar
  python3 neon_onar.py kes <konu> <kesim.json>
      GPU'suz onarım: ünsüz öbeğine giren fazla ünlüyü ("Delvi", "necmindir") ya da gereksiz durağı eldeki adaydan keser;
      iterasyonlar/<konu>/ altında yeni adaylar kurar, ardından `sec <konu>` çalıştırılır

kesim.json: {"<no>_<parça id>_s1_t<tohum>": {"ana": "<konu>/<aday id>", "at": [[baş, son], ...]}}  saniye; sınırlar kelime_zaman ve
10 ms'lik enerji dökümüyle bulunur, ünlünün başından sonraki ünsüzün kapanışına kadar alınır.
"at" yerine "dilim": [["<konu>/<aday id>", baş, son, kazanç], ...] yazılırsa dilimler uç uca eklenir: aynı paketteki temiz bir
söyleyiş kusurlu yerin üstüne konur. Ek yeri ünsüz kapanışındaki sessizliğe (ç, k, t, b) denk getirilir.
v.json: {"<no>:<parça id>": [[["eski", "yeni"], ...], ...]}  her öğe bir okunuş varyantı (değiştirme çiftleri).
Yalnız yayınlanmamış bölümlerde kullanılır. Sonuçlar deneyler/neon-onarim.tsv'ye eklenir; aynı kelimede tekrar tekrar kazanan
varyant metin/okunus.tsv'ye kural olarak alınır.
"""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

from neon_hakem import sade, tur_kos

KOK = Path(__file__).resolve().parent
sys.path.insert(0, str(KOK / "metin"))
from olcum import yanlis_kelimeler  # noqa: E402

NEON, SR = KOK / "iterasyonlar/neon", 48000
GUNCEL = {"seslendir.py": "colab/seslendir.py", "olcum.py": "metin/olcum.py"}  # eski paketten alınmaz
# Tek kelimelik cümle tek başına bozuk üretiliyor ("Önsöz" -> "bensöz"); bir cümlenin sonunda üretilip duraktan kesilir
TASIYICI = ["Erzurumlu İbrahim Hakkı, Marifetname. {}", "Birinci bölüm. {}"]
# Kusur cümlenin ilk kelimesindeyse ("Onlar" -> "on onlar") cümle bir taşıyıcının ardından üretilir, baş kısmı kesilir
BAS_TASIYICI = "Birinci bölüm. {}"
DEFTER = KOK / "deneyler/neon-onarim.tsv"


def oku(yol):
    return json.loads(Path(yol).read_text(encoding="utf-8"))


def yaz(yol, veri):
    Path(yol).write_text(json.dumps(veri, ensure_ascii=False, indent=1), encoding="utf-8")


def is_json(no):
    with zipfile.ZipFile(KOK / f"dist/is-ornek{no}.zip") as z:
        return json.loads(z.read("is.json"))


def kusurlular(no) -> dict[str, list[str]]:
    """parça id -> kusurlu kelimeler. Önceki turdan açık kalan varsa yalnız onlar; önemsizler (iki dinlemede de 1) atlanır."""
    if (NEON / f"{no}.acik.json").exists():
        return oku(NEON / f"{no}.acik.json")
    s = {}
    for b in oku(NEON / f"{no}.kesin.json"):
        if max(x["onem"] for x in b["bulgular"]) >= 2:
            s.setdefault(b["id"], []).append(b["kelime"])
    # Neon'un kaçırdığı, iki ASR hakeminin aynı duyduğu yanlış kelimeler
    for p in oku(KOK / f"iterasyonlar/ornek{no}/sonuc.json")["parcalar"]:
        for w, *_ in yanlis_kelimeler(p.get("hedef", p["okunus"]), p["duyulan"], p.get("ctc_duyulan") or ""):
            if sade(w) not in s.setdefault(p["id"], []):
                s[p["id"]].append(sade(w))
    return s


def paket(a):
    varyant = oku(a.varyant) if a.varyant else {}
    parcalar, temel = [], None
    for no in a.no:
        temel = is_json(no)
        asil = {p["id"]: p for p in temel["parcalar"]}
        for pid in kusurlular(no):
            if a.yalniz_varyant and f"{no}:{pid}" not in varyant:
                continue
            p = {k: v for k, v in asil[pid].items() if k in ("tur", "sayfa", "metin", "hedef", "okunus", "ara")}
            p.setdefault("hedef", p["okunus"])
            bolum = [c for c in re.split(r"(?<=[.;!?]) (?=[A-ZÇĞİÖŞÜÂÎÛ])", p["okunus"]) if c.strip()] if a.bol else []
            if len(bolum) > 1:  # benzer adlar art arda gelince model öncekini yineliyor: cümleler ayrı üretilir, sec birleştirir
                for k, c in enumerate(bolum):
                    for v, degis in enumerate([[]] + varyant.get(f"{no}:{pid}", [])):
                        okunus = c
                        for eski, yeni in degis:
                            okunus = okunus.replace(eski, yeni)
                        if v and okunus == c:
                            continue
                        parcalar += [{**p, "id": f"{no}_{pid}~{k}_v{v}_t{t}", "metin": c, "hedef": c, "okunus": okunus,
                                      "tohum_bas": t} for t in range(a.tohum, a.tohum + a.adet)]
                continue
            for v, degis in enumerate([[]] + varyant.get(f"{no}:{pid}", [])):
                if a.yalniz_varyant and not degis:
                    continue
                okunus = p["okunus"]
                for eski, yeni in degis:
                    assert eski in okunus, (pid, eski)
                    okunus = okunus.replace(eski, yeni)
                for t in range(a.tohum, a.tohum + a.adet):
                    parcalar.append({**p, "id": f"{no}_{pid}_v{v}_t{t}", "okunus": okunus, "tohum_bas": t})
            if len(p["okunus"].split()) > 1 and sade(p["okunus"].split()[0]) in kusurlular(no)[pid]:
                def basla(c):
                    return BAS_TASIYICI.format(c[0].replace("i", "İ").upper() + c[1:])
                parcalar += [{**p, "id": f"{no}_{pid}_b0_t{t}", "metin": basla(p["hedef"]), "hedef": basla(p["hedef"]),
                              "okunus": basla(okunus), "tohum_bas": t} for t in range(a.tohum, a.tohum + a.adet)]
            if len(p["okunus"].split()) == 1:
                for v, kalip in enumerate(TASIYICI):
                    c = kalip.format(p["okunus"][0].replace("i", "İ").upper() + p["okunus"][1:])
                    c += "." if c[-1].isalpha() else ""
                    parcalar += [{**p, "id": f"{no}_{pid}_k{v}_t{t}", "metin": c, "hedef": c, "okunus": c, "tohum_bas": t}
                                 for t in range(a.tohum, a.tohum + a.adet)]
    # Yan yana aynı cümle gelmesin: Neon komşu kesitleri karıştırmasın
    parcalar.sort(key=lambda p: p["id"].split("_")[::-1])
    is_ = {**temel, "konu": a.konu, "parcalar": parcalar}
    is_["ayar"] = {**temel["ayar"], "aday": 1, "kurtarma_aday": 0, "qwen_hakem": False, "ifade": False, "mfa": False}
    hedef = KOK / f"dist/is-{a.konu}.zip"
    with zipfile.ZipFile(KOK / f"dist/is-ornek{a.no[-1]}.zip") as g, zipfile.ZipFile(hedef, "w", zipfile.ZIP_DEFLATED) as z:
        for n in g.namelist():
            z.writestr(n, json.dumps(is_, ensure_ascii=False) if n == "is.json"
                       else (KOK / GUNCEL[n]).read_bytes() if n in GUNCEL else g.read(n))
    print(hedef, len(parcalar), "aday,", len({p['id'].rsplit('_', 2)[0] for p in parcalar}), "cümle",
          hashlib.md5(hedef.read_bytes()).hexdigest())


def coz(yol) -> np.ndarray:
    c = subprocess.run(["ffmpeg", "-v", "error", "-i", str(yol), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(c.stdout, np.float32)


def kur(no):
    """Paketin sesini ve altyazısını secilen/ klasöründen yeniden birleştirir (seslendir.py sonuyla aynı düzen)."""
    sys.path.insert(0, str(KOK / "video"))
    from uret import zaman
    d, sesler, srt, simdi = KOK / f"iterasyonlar/ornek{no}", [], [], 0.0
    for n, p in enumerate(is_json(no)["parcalar"], 1):
        x = coz(d / "secilen" / f"{p['id']}.opus")
        srt.append(f"{n}\n{zaman(simdi)} --> {zaman(simdi + len(x) / SR)}\n{p['metin']}\n")
        ara = np.zeros(int(p.get("ara", 0.5) * SR), np.float32)
        sesler += [x, ara]
        simdi += (len(x) + len(ara)) / SR
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af",
                    "loudnorm=I=-16:TP=-1:LRA=11", "-ar", str(SR), "-c:a", "libmp3lame", "-b:a", "128k",
                    str(d / "ornek.mp3")], input=np.concatenate(sesler).tobytes(), check=True)
    (d / "altyazi.srt").write_text("\n".join(srt), encoding="utf-8")
    print(f"ornek{no}: yeniden kuruldu, {simdi:.0f} sn")


def tasiyiciyi_kes(yol, cikti, bastan=False):
    """Taşıyıcının son (bastan: ilk) durağından sonrasını ayırır; durak ya da ardında kelime yoksa False."""
    x = coz(yol)
    n = SR // 100
    ses = np.sqrt(np.mean(x[:len(x) // n * n].reshape(-1, n) ** 2, axis=1)) > 0.0126  # 10 ms, -38 dB
    dolu = np.flatnonzero(ses)
    ara = [k for k in range(1, len(dolu)) if dolu[k] - dolu[k - 1] > 12] if len(dolu) else []
    ara = [k for k in ara if dolu[-1] - dolu[k] >= 25]  # kelimenin içindeki kısa kapanış durak sayılmaz
    if bastan:  # "Birinci bölüm." en az 0,6 sn sürer ve ardında belirgin bir durak vardır
        ara = [k for k in ara if dolu[k] - dolu[k - 1] > 18 and dolu[k - 1] - dolu[0] >= 60][:1]
        if ara and dolu[ara[0] - 1] - dolu[0] > 200:
            return False
    if not ara:
        return False
    y = x[max(0, dolu[ara[-1]] - 5) * n:min(len(x), (dolu[-1] + 8) * n)].copy()
    k = int(0.03 * SR)
    y[:k] *= np.linspace(0, 1, k)
    y[-k:] *= np.linspace(1, 0, k)
    cikti.parent.mkdir(exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "libopus",
                    "-b:a", "96k", str(cikti)], input=y.tobytes(), check=True)
    return True


def birlestir(yollar, cikti, ara=0.38):
    """Ayrı üretilen cümleleri baş ve sondaki sessizliği kırpıp eşit arayla birleştirir."""
    x = []
    for y in yollar:
        s = coz(y)
        dolu = np.flatnonzero(np.abs(s) > 0.0126)
        x += [s[max(0, dolu[0] - SR // 20):dolu[-1] + SR // 12], np.zeros(int(ara * SR), np.float32)]
    cikti.parent.mkdir(exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "libopus",
                    "-b:a", "96k", str(cikti)], input=np.concatenate(x[:-1]).tobytes(), check=True)


def yerlestir(no, pid, kaynak):
    """Temiz adayı paketteki cümlenin yerine koyar; ilk üretim secilen_ilk/ altında kalır."""
    y = KOK / f"iterasyonlar/ornek{no}/secilen/{pid}.opus"
    yedek = y.parent.parent / "secilen_ilk"
    yedek.mkdir(exist_ok=True)
    if not (yedek / y.name).exists():
        shutil.copy(y, yedek / y.name)
    shutil.copy(kaynak, y)


def kes(a):
    d = KOK / f"iterasyonlar/{a.konu}"
    (d / "secilen").mkdir(parents=True, exist_ok=True)
    k, parcalar = int(0.008 * SR), []  # 8 ms çapraz geçiş
    r = np.linspace(0, 1, k, dtype=np.float32)

    def ac(yol):
        konu, ad = yol.split("/")
        return coz(KOK / f"iterasyonlar/{konu}/secilen/{ad}.opus")
    for yeni, b in oku(a.kesim).items():
        konu, ana = b["ana"].split("/")
        kay = next(p for p in oku(KOK / f"iterasyonlar/{konu}/sonuc.json")["parcalar"] if p["id"] == ana)
        dilim, son = b.get("dilim"), 0
        if not dilim:  # kesilecek aralıkların dışında kalanlar
            dilim = []
            for bas, bit in sorted(b["at"]):
                dilim += [[b["ana"], son, bas]] if bas > 0 else []
                son = bit
            dilim.append([b["ana"], son, None])
        x = None
        for yol, bas, bit, *kazanc in dilim:
            s = ac(yol)[int(bas * SR):int(bit * SR) if bit else None] * (kazanc[0] if kazanc else 1)
            if x is None:
                x = np.concatenate([s[:k] * r, s[k:]]) if bas else s
            else:
                x = np.concatenate([x[:-k], x[-k:] * (1 - r) + s[:k] * r, s[k:]])
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "libopus",
                        "-b:a", "96k", str(d / "secilen" / f"{yeni}.opus")], input=x.astype(np.float32).tobytes(), check=True)
        # Konuşma tanıma yeniden çalıştırılmaz (GPU ister): ana adayın işaretleri kalır, son sözü sec'te Neon söyler
        parcalar.append(kay | {"id": yeni, "ana": b["ana"], "sure": round(len(x) / SR, 2)})
        print(yeni, parcalar[-1]["sure"], "sn")
    yaz(d / "sonuc.json", {"parcalar": parcalar})


def isaret_kalkar(k, kelimeler):
    """ASR işareti tek dinlemede kalkar mı: işaretli kelime hiç kusurlu duyulmadıysa (önem 1 bile) ve başka kelimede önem ≥ 2
    yoksa. Başka kelimedeki önem 1 notu sayılmaz: taramada da sayılmıyor, nazımda eski yazım yüzünden hep çıkıyor."""
    return bool(k.get("duydum")) and not any(
        b["onem"] >= 2 or any(w in sade(b["kelime"]) or sade(b["kelime"]) in w for w in kelimeler if sade(b["kelime"]))
        for b in k["kusurlar"])


def duyuldu_mu(kayitlar):
    """Kota biterse ya da Neon sesi alamazsa yarım sonuç yazılmaz; yeniden çalıştırınca biten dinlemeler atlanır."""
    n = sum(bool(k.get("duydum")) for k in kayitlar)
    if n < 0.9 * len(kayitlar):
        sys.exit(f"Neon {len(kayitlar)} kesitin yalnız {n} tanesini duydu (kota?); hiçbir dosya değiştirilmedi, sonra yeniden çalıştır")


def sec(a):
    d, cikti = KOK / f"iterasyonlar/{a.konu}", NEON / f"{a.konu}.jsonl"
    adaylar = {p["id"]: p for p in oku(d / "sonuc.json")["parcalar"]}
    tasiyan = {i for i in adaylar if i.split("_")[2][0] in "kb"}
    adaylar = {i: p for i, p in adaylar.items()
               if i not in tasiyan or tasiyiciyi_kes(d / "secilen" / f"{i}.opus", d / "kesik" / f"{i}.opus",
                                                    i.split("_")[2][0] == "b")}

    def ses(i):
        return d / ("kesik" if i in tasiyan else "secilen") / f"{i}.opus"
    isler = [{"id": i, "ses": str(ses(i))} for i in adaylar]
    asil = {no: {p["id"]: p for p in is_json(no)["parcalar"]} for no in {i.split("_")[0] for i in adaylar}}
    for x in isler:  # Neon'a varyant yazımı değil kitabın okunuşu verilir
        no, pid = x["id"].split("_")[:2]
        x["okunus"] = adaylar[x["id"]]["metin"] if "~" in pid else asil[no][pid]["okunus"]

    def agir(k):  # rahatsız edici kusur toplamı; duyulmadıysa elenir
        return sum(b["onem"] for b in k["kusurlar"] if b["onem"] >= 2) if k.get("duydum") else 99

    def hafif(k):
        return sum(b["onem"] for b in k["kusurlar"])

    kume = {}
    for i, p in adaylar.items():
        no, pid = i.split("_")[:2]
        if pid.split("~")[0] in kusurlular(no):  # önceki turda onarılan cümleye dokunulmaz
            kume.setdefault(f"{no}_{pid}", []).append(i)
        # Kelime kuralı üretimden sonra güncellenmiş olabilir: güncel hâliyle yeniden hesaplanır
        hedef = p["metin"] if "~" in pid or i in tasiyan else asil[no][pid].get("hedef", asil[no][pid]["okunus"])
        p["yanlis_kelime"] = yanlis_kelimeler(hedef, p["duyulan"], p.get("ctc_duyulan") or "")

    def kaba(i):
        p = adaylar[i]
        return len(p.get("yanlis_kelime") or []), p["kuyruk"] > 0.35, p["bosluk"] > 0.9, round(p["whisper"]["cer"], 2), -p.get("pq", 0)

    # Kota: ASR kuralı eler, Neon'a cümle başına en iyi üç aday gider (komşu kesitler farklı cümle olsun diye sırayla)
    kume = {c: sorted(v, key=kaba) for c, v in kume.items()}
    bul = {x["id"]: x for x in isler}
    ilk = {k["id"]: k for k in tur_kos([bul[v[n]] for n in range(3) for v in kume.values() if n < len(v)], cikti, 0, 45,
                                       a.model, a.kosut)}
    duyuldu_mu(ilk.values())
    sira = {c: sorted((i for i in v if i in ilk), key=lambda i: (agir(ilk[i]), kaba(i)[:4], hafif(ilk[i]), -ilk[i].get("dogallik", 0)))
            for c, v in kume.items()}

    def gecti(i):
        ks = [ilk[i]] + ([son[i]] if i in son else [])
        return all(agir(k) == 0 for k in ks) and not adaylar[i].get("yanlis_kelime")
    # En iyi aday tek başına bir daha dinletilir; kalırsa sıradaki
    son = {}
    for n in range(2):
        aday = [bul[v[n]] for v in sira.values() if n < len(v) and gecti(v[n]) and not any(i in son and gecti(i) for i in v[:n])]
        if aday:
            yeni = tur_kos(aday, cikti, 1, 0, a.model, a.kosut)
            duyuldu_mu(yeni)
            son.update({k["id"]: k for k in yeni})
    # Temizi çıkmayan cümlede adayı yalnız ASR kuralı elediyse ("rıtıl" söyleyişi) son sözü yargi'deki gibi Neon söyler:
    # tek başına üç dinlemenin üçünde de işaret kalkarsa aday temiz sayılır
    def isaretli(i):
        return [sade(w) for w, *_ in adaylar[i].get("yanlis_kelime") or []]
    sorulan = [bul[i] for v in sira.values() if not any(i in son and gecti(i) for i in v)
               for i in [i for i in v if isaretli(i) and isaret_kalkar(ilk[i], isaretli(i))][:1]]
    if sorulan:
        with ThreadPoolExecutor(3) as h:
            turlar = list(h.map(lambda t: tur_kos(sorulan, NEON / f"{a.konu}.yargi{t}.jsonl", t, 0, a.model, 6), range(3)))
        for x in sorulan:
            ks = [k for t in turlar for k in t if k["id"] == x["id"]]
            if len(ks) == 3 and all(isaret_kalkar(k, isaretli(x["id"])) for k in ks):
                adaylar[x["id"]]["yanlis_kelime"], son[x["id"]] = [], ks[0]
                print("ASR işareti Neon'la kalktı:", x["id"])
    acik, satirlar = {}, []
    # Bölünen cümle: her parçası temizse birleştirilir, bütünü bir kez daha dinletilir
    butun = {}
    for c, v in sira.items():
        if "~" in c:
            butun.setdefault(c.split("~")[0], {})[int(c.split("~")[1])] = next((i for i in v if i in son and gecti(i)), None)
    birlesik = []
    for c, parca in butun.items():
        no, pid = c.split("_")
        if all(parca.values()):
            birlestir([ses(parca[k]) for k in sorted(parca)], d / "birlesik" / f"{c}.opus")
            birlesik.append({"id": c, "ses": str(d / "birlesik" / f"{c}.opus"), "okunus": asil[no][pid]["okunus"]})
    dinlenen = {k["id"]: k for k in tur_kos(birlesik, cikti, 2, 0, a.model, a.kosut)} if birlesik else {}
    for c in butun:
        no, pid = c.split("_")
        if c in dinlenen and agir(dinlenen[c]) == 0:
            yerlestir(no, pid, d / "birlesik" / f"{c}.opus")
        else:
            acik.setdefault(no, {})[pid] = kusurlular(no).get(pid, [])
    for c, v in sira.items():
        no, pid = c.split("_")
        kelimeler = kusurlular(no).get(pid.split("~")[0], [])
        temiz = [i for i in v if i in son and gecti(i)]
        if temiz:
            if "~" not in pid:
                yerlestir(no, pid, ses(temiz[0]))
        elif "~" not in pid:
            acik.setdefault(no, {})[pid] = kelimeler
        varyantlar = {}
        for i in v:
            varyantlar.setdefault(i.split("_")[2], []).append(gecti(i))
        satirlar.append("\t".join([a.konu, no, pid, ",".join(kelimeler), temiz[0].split("_", 2)[2] if temiz else "AÇIK",
                                   " ".join(f"{k}:{sum(t)}/{len(t)}" for k, t in sorted(varyantlar.items())),
                                   adaylar[(temiz or v)[0]]["okunus"]]))
        print(satirlar[-1][:200])
    if not DEFTER.exists():
        DEFTER.write_text("tur\tpaket\tparça\tkusurlu kelime\tseçilen\ttemiz aday (varyant)\tokunuş\n", encoding="utf-8")
    with DEFTER.open("a", encoding="utf-8") as f:
        f.write("\n".join(satirlar) + "\n")
    for no in asil:
        # Bu turda bulunmayan açık cümleler listede kalır
        onceki = {pid: w for pid, w in kusurlular(no).items() if f"{no}_{pid}" not in sira and f"{no}_{pid}" not in butun}
        yaz(NEON / f"{no}.acik.json", onceki | acik.get(no, {}))
        kur(no)
    print("açık kalan:", sum(len(v) for v in acik.values()))


def yargi(a):
    """Yalnız ASR kuralının işaretlediği cümle GPU'ya gitmeden Neon'a sorulur. Üç ayrı dinlemenin üçünde de isaret_kalkar
    derse cümle listeden düşer. Duyulamayan cümle listede kalır."""
    no, d = a.no, KOK / f"iterasyonlar/ornek{a.no}"
    liste = kusurlular(no)
    neon = {b["id"] for b in oku(NEON / f"{no}.kesin.json") if max(x["onem"] for x in b["bulgular"]) >= 2}
    okunus = {p["id"]: p["okunus"] for p in oku(d / "sonuc.json")["parcalar"]}
    isler = [{"id": i, "ses": str(next((d / "secilen").glob(i + ".*"))), "okunus": okunus[i]} for i in liste if i not in neon]
    temiz = {x["id"] for x in isler}
    for t in range(3):  # kota: bir dinlemede kalan cümle sonrakilere gönderilmez
        kalan = [x for x in isler if x["id"] in temiz]
        if kalan:
            ks = tur_kos(kalan, NEON / f"{no}.yargi{t}.jsonl", t, 0, a.model, 12)
            temiz = {k["id"] for k in ks if k["id"] in temiz and isaret_kalkar(k, liste[k["id"]])}
    for x in isler:
        print(x["id"], ",".join(liste[x["id"]]), "TEMİZ, listeden düştü" if x["id"] in temiz else "kusurlu kalıyor")
    yaz(NEON / f"{no}.acik.json", {i: w for i, w in liste.items() if i not in temiz})


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    alt = ap.add_subparsers(dest="komut", required=True)
    p = alt.add_parser("paket")
    p.add_argument("konu")
    p.add_argument("no", nargs="+")
    p.add_argument("--varyant")
    p.add_argument("--yalniz-varyant", action="store_true",
                   help="sistemli hata turu: yalnız varyantı yazılan cümleler, asıl yazım olmadan")
    p.add_argument("--bol", action="store_true", help="cümleleri ayrı ayrı üret; sec temiz olanları birleştirir")
    p.add_argument("--tohum", type=int, default=10)
    p.add_argument("--adet", type=int, default=3)
    s = alt.add_parser("sec")
    s.add_argument("konu")
    s.add_argument("--model", default="gemini-4-neon-medium")
    s.add_argument("--kosut", type=int, default=16)
    c = alt.add_parser("kes")
    c.add_argument("konu")
    c.add_argument("kesim")
    y = alt.add_parser("yargi")
    y.add_argument("no")
    y.add_argument("--model", default="gemini-4-neon-medium")
    a = ap.parse_args()
    {"paket": paket, "sec": sec, "kes": kes, "yargi": yargi}[a.komut](a)
