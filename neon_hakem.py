"""Gemini Neon ses hakemi: klipleri tek tek dinletir; doğallık puanı ve kelime düzeyinde kusur listesi toplar.

Kullanım: python3 neon_hakem.py <isler.json> <cikti.jsonl> [--tekrar 2] [--model gemini-4-neon-medium] [--kosut 6]
isler.json: [{"id": "...", "ses": "/tam/yol.opus", "okunus": "beklenen okunuş"}]

- Her klip kendi geçici klasöründe, adsız (klip.mp3) sunulur: model puanlara ya da başka dosyalara bakamaz.
- Neon bazen sesi alamaz; "duydum": false dönen ya da hata veren çağrı bir kez yinelenir, yine olmazsa kayda geçer.
- Tek dinlemenin bulgusu güvenilir değildir; `ortak` yalnız en az iki bağımsız dinlemede aynı kelimede çıkan kusurları verir.
- Biten (id, tekrar) çiftleri atlanır, yarıda kalırsa kaldığı yerden sürer.
"""
import argparse
import json
import re
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Lock

AGY = Path.home() / ".gemini/bin/agy"
TURLER = ["yanlis_kelime", "yutma", "yanlis_uzatma", "yanlis_vurgu", "yanlis_durak", "takilma", "teknik"]
KLIP = {"type": "object", "required": ["no", "duydum", "dogallik", "kusurlar"], "properties": {
    "no": {"type": "integer"},
    "duydum": {"type": "boolean"},
    "dogallik": {"type": "number"},
    "kusurlar": {"type": "array", "items": {
        "type": "object", "required": ["tur", "kelime", "duyulan", "saniye", "onem"], "properties": {
            "tur": {"type": "string", "enum": TURLER}, "kelime": {"type": "string"}, "duyulan": {"type": "string"},
            "saniye": {"type": "number"}, "onem": {"type": "integer"}}}}}}
SEMA = {"type": "object", "required": ["klipler"], "properties": {"klipler": {"type": "array", "items": KLIP}}}
ISTEM = """{yol} dosyasını aç ve doğrudan dinle. Terminal komutu çalıştırma, başka dosya okuma.
Dosyada bir Türkçe sesli kitaptan, aralarında 1 saniye sessizlik olan kısa kesitler var. Kesitler ve okunması beklenen metinler:
{liste}

Her kesiti ötekilerden bağımsız değerlendir, her numara için bir kayıt ver. Aradaki sessizlikler kusur değildir.
Metin Osmanlıca kelimeler ya da eski şiir içerebilir; metinde yazıldığı gibi okunan eski kelime kusur değildir.
Yalnız duyduğuna dayan:
- dogallik: 1 (çok yapay) ile 5 (tamamen insan gibi) arası, ondalıklı olabilir.
- kusurlar: açıkça duyduğun kusurlar. kelime: metindeki kelime aynen; duyulan: gerçekte duyduğun; saniye: dosyanın başından; onem: 1 küçük, 2 rahatsız edici, 3 anlamı bozuyor. Kusur yoksa boş liste ver, listeyi doldurmaya çalışma.
- Kesitte konuşma yoksa ya da ham sesi duyamıyorsan duydum: false yaz."""


def sade(k: str) -> str:
    k = k.replace("I", "ı").replace("İ", "i").lower().translate(str.maketrans("âîûñ", "aiun"))
    return re.sub(r"[^a-zçğıöşü]", "", k)


def sure(ses: str) -> float:
    c = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", ses],
                       capture_output=True, text=True, check=True)
    return float(c.stdout)


def grupla(isler: list[dict], sinir: float) -> list[list[dict]]:
    """Ardışık klipleri toplam süre sınırına kadar aynı çağrıya koyar; sınırı tek başına aşan klip yalnız gider."""
    gruplar, toplam = [], 0.0
    for i in isler:
        s = sure(i["ses"]) + 1.0
        if gruplar and toplam + s <= sinir:
            gruplar[-1].append(i)
            toplam += s
        else:
            gruplar.append([i])
            toplam = s
    return gruplar


def konusma_var(ses: str) -> bool:
    """Neon sessiz klibe de "duydum" deyip puan veriyor (2026-12-23 sınavı); sessizlik burada, ölçümle elenir."""
    c = subprocess.run(["ffmpeg", "-i", ses, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True)
    m = re.search(r"max_volume: (-?[\d.]+|-inf) dB", c.stderr)
    return bool(m) and m.group(1) != "-inf" and float(m.group(1)) > -40


def dinle(grup: list[dict], tekrar: int, model: str) -> list[dict]:
    """Bir çağrıda birkaç klip: kotayı klip süresi değil çağrı sayısı belirliyor."""
    kayitlar = [{"id": i["id"], "tekrar": tekrar, "model": model, "duydum": False} for i in grup]
    with tempfile.TemporaryDirectory(prefix="neon_") as d:
        satir, girdi, bas = [], [], 0.0
        for n, i in enumerate(grup, 1):
            if not konusma_var(i["ses"]):
                kayitlar[n - 1]["hata"] = "sessiz klip"
                continue
            girdi.append(i["ses"])
            satir.append(f"{n}. ({bas:.0f}. saniyeden başlayarak) «{i['okunus']}»")
            kayitlar[n - 1]["bas"] = round(bas, 2)
            bas += sure(i["ses"]) + 1.0
        klip = Path(d) / "klip.mp3"
        if girdi:
            suz = "".join(f"[{n}:a]aresample=48000,aformat=channel_layouts=mono,apad=pad_dur=1[a{n}];" for n in range(len(girdi)))
            suz += "".join(f"[a{n}]" for n in range(len(girdi))) + f"concat=n={len(girdi)}:v=0:a=1[o]"
            subprocess.run(["ffmpeg", "-v", "error", "-y", *[x for g in girdi for x in ("-i", g)], "-filter_complex", suz,
                            "-map", "[o]", "-b:a", "128k", str(klip)], check=True)
        for _ in range(2):
            if not satir:
                break
            try:
                c = subprocess.run([str(AGY), "--model", model, "--add-dir", d, "--output-format", "json",
                                    "--disable-slash-commands", "--json-schema", json.dumps(SEMA),
                                    "-p=" + ISTEM.format(yol=klip, liste="\n".join(satir))],
                                   capture_output=True, text=True, timeout=240, cwd=d, stdin=subprocess.DEVNULL)
                dis = json.loads(c.stdout)
                cevap = dis.get("structured_output") or dis.get("response")
                if isinstance(cevap, str):
                    cevap = json.loads(re.search(r"\{.*\}", cevap, re.S).group(0))
                for k in cevap["klipler"]:
                    n = k.pop("no")
                    if 1 <= n <= len(grup) and kayitlar[n - 1].get("hata") != "sessiz klip":
                        kayitlar[n - 1].pop("hata", None)
                        kayitlar[n - 1].update(k)
                if sum(k["duydum"] for k in kayitlar) >= len(satir):
                    break
            except Exception as e:  # noqa: BLE001
                for k in kayitlar:
                    if not k["duydum"]:
                        k.setdefault("hata", f"{type(e).__name__}: {str(e)[:200]}")
    return kayitlar


def ortak(kayitlar: list[dict]) -> list[dict]:
    """Aynı klibin bağımsız dinlemelerinde en az iki kez aynı kelimede bulunan kusurlar."""
    say = {}
    for k in kayitlar:
        if not k.get("duydum"):
            continue
        for b in k.get("kusurlar", []):
            for w in {sade(w) for w in b["kelime"].split()} - {""}:
                say.setdefault(w, {})[k["tekrar"]] = b
    return [{"kelime": w, "dinleme": len(v), "bulgular": list(v.values())} for w, v in say.items() if len(v) >= 2]


def tur_kos(isler, cikti: Path, tekrar: int, saniye: float, model: str, kosut: int) -> list[dict]:
    """Verilen klipleri bir kez dinletir (biten atlanır); bu tekrarın bütün kayıtlarını döner."""
    def oku():
        return [json.loads(s) for s in cikti.read_text(encoding="utf-8").splitlines()] if cikti.exists() else []
    biten = {k["id"] for k in oku() if k["tekrar"] == tekrar and k.get("duydum")}
    gruplar, kilit = grupla([i for i in isler if i["id"] not in biten], saniye), Lock()

    def calis(g):
        ks = dinle(g, tekrar, model)
        with kilit, cikti.open("a", encoding="utf-8") as f:
            f.writelines(json.dumps(k, ensure_ascii=False) + "\n" for k in ks)

    with ThreadPoolExecutor(kosut) as h:
        list(h.map(calis, gruplar))
    son = {k["id"]: k for k in oku() if k["tekrar"] == tekrar and k["id"] in {i["id"] for i in isler}}
    print(f"dinleme {tekrar}: {sum(bool(k.get('duydum')) for k in son.values())}/{len(isler)} klip, {len(gruplar)} çağrı", flush=True)
    return list(son.values())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("isler", help='isler.json ya da içinde sonuc.json ve secilen/ olan paket klasörü')
    ap.add_argument("cikti")
    ap.add_argument("--model", default="gemini-4-neon-medium")
    ap.add_argument("--kosut", type=int, default=12)
    ap.add_argument("--saniye", type=float, default=45, help="tarama çağrısında en uzun toplam ses")
    a = ap.parse_args()
    yol, cikti = Path(a.isler), Path(a.cikti)
    if yol.is_dir():
        isler = [{"id": p["id"], "okunus": p["okunus"], "ses": str(next((yol / "secilen").resolve().glob(p["id"] + ".*")))}
                 for p in json.loads((yol / "sonuc.json").read_text(encoding="utf-8"))["parcalar"]]
    else:
        isler = json.loads(yol.read_text(encoding="utf-8"))
    # 1. tarama: birleşik kesitler ucuz; 2. doğrulama: yalnız şüpheliler, tek başına
    tarama = tur_kos(isler, cikti, 0, a.saniye, a.model, a.kosut)
    duyulan = sum(bool(k.get("duydum")) for k in tarama)
    if duyulan < 0.9 * len(isler):  # kota bitmişse duyulmayanları tek tek sormak boşa çağrıdır
        raise SystemExit(f"Neon {len(isler)} klibin yalnız {duyulan} tanesini duydu (kota?); doğrulama yapılmadı, sonra yeniden çalıştır")
    supheli = {k["id"] for k in tarama if k.get("kusurlar") or not k.get("duydum")}
    dogrulama = tur_kos([i for i in isler if i["id"] in supheli], cikti, 1, 0, a.model, a.kosut)
    metin, kesin = {i["id"]: i["okunus"] for i in isler}, []
    for i in sorted(supheli):
        for b in ortak([k for k in tarama + dogrulama if k["id"] == i]):
            kesin.append({"id": i, "okunus": metin[i], **b})
    cikti.with_suffix(".kesin.json").write_text(json.dumps(kesin, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"şüpheli {len(supheli)}, iki dinlemede doğrulanan kusur {len(kesin)}")
    for b in kesin:
        print(b["id"], b["kelime"], "|", " / ".join(f"{x['tur']}:{x['duyulan']} ({x['onem']})" for x in b["bulgular"]))


if __name__ == "__main__":
    main()
