"""YouTube yükleme adımlarını (video/youtube_yukle.js A-E) bir bölüm için .playwright-mcp/yt_{A,B,C,D,E}.js olarak yazar.

Kullanım: python3 video/yt_hazirla.py <kitap> <no>   -> dosya yollarını da yazdırır (mp4, jpg, srt)
"""
import json
import re
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
kitap, no = sys.argv[1], sys.argv[2]
bilgi = json.loads((KOK / "kitaplar" / kitap / "kitap.json").read_text(encoding="utf-8"))
v = bilgi["video"]
slug = v["bolumler"][no]["slug"]
md = (KOK / "kitaplar" / kitap / "yukleme-bilgileri.md").read_text(encoding="utf-8")
blok = md.split("## " + slug)[1].split("\n---\n")[0]
b = {"baslik": re.search(r"\*\*Başlık:\*\* (.*)", blok).group(1), "acik": blok.split("**Açıklama:**\n\n")[1].strip(),
     "liste": re.sub(r"\s*\(.*\)$", "", v.get("oynatma_listesi", "")),
     "etiketler": v.get("etiketler_yt", "sesli kitap,Mârifetnâme,Marifetname,Erzurumlu İbrahim Hakkı,tasavvuf,sadeleştirilmiş,Osmanlıca")}
kod = (KOK / "video" / "youtube_yukle.js").read_text(encoding="utf-8")
parcalar = re.split(r"\n// ([A-E])\n", kod)
for ad, govde in zip(parcalar[1::2], parcalar[2::2]):
    (KOK / ".playwright-mcp" / f"yt_{ad}.js").write_text(govde.replace("__BILGI", json.dumps(b, ensure_ascii=False)), encoding="utf-8")
d = KOK / "dist" / f"{kitap}-video"
print(d / f"{slug}.mp4", d / f"{slug}-kucukresim.jpg", d / f"{slug}.srt", sep="\n")
