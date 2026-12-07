"""DRAFT (English script not approved by the creator yet) - source of uno/video/ep03/subs_en/{tr,hi,pt,es}.json.
Full subtitle translations timed to the ENGLISH audio (script.json subs_follow=en), written subtitle spelling (digits).
tr: script.json "tr" (full) with digit fixes. hi/pt/es: the dub texts from make_dubs.py (same meaning) in written form
(the {spoken|written} markers resolve to digits).
Usage: python uno/video/ep03/make_subs_en.py   (make_dubs.py is imported)
"""
import json
from pathlib import Path

ROOT = Path(__file__).parent
SCRIPT = json.loads((ROOT / "script.json").read_text(encoding="utf-8"))
IDS = [s["id"] for s in SCRIPT["segments"]]

TR_FIX = {
    "s05": "Bir kapıya şöyle dediğinizi düşünün: 90 dereceye açıl. Kapı oraya gelir ve orada durur; biraz itseniz bile.",
    "s06": "Teknik olarak: kart her 20 milisaniyede bir, sinyal kablosundan kısa bir darbe gönderir. Açıyı bu darbenin uzunluğu belirler. Yaklaşık 1 milisaniye bir uç, 1,5 orta, 2 ise diğer uçtur.",
    "s07": "Toplamda yaklaşık 180 derece döner. Üstelik hızlıdır: kendi haline bırakırsanız, 90 dereceyi saniyenin beşte birinden kısa sürede atlar.",
    "s08": "Hadi bağlayalım. Servonun üç kablosu var. Kahverengi toprağa, kırmızı 5 volta, turuncu yani sinyal ise 6 numaralı pine.",
    "s09": "Mesafe sensörü: güç pinleri 5 volta ve toprağa, trig 9 numaralı pine, echo ise 10 numaralı pine.",
    "s10": "Ve iki LED, her biri 220 ohmluk bir dirençle: yeşil 4 numaralı pine, kırmızı 2 numaralı pine.",
    "s11": "Önce sadece servo. Servo kütüphanesini ekleyin, bir servo oluşturun ve onu 6 numaralı pine bağlayın.",
    "s12": "Sonra write, derece cinsinden bir açı alır: 0, 90, 180. attach'ten önce 0 yazıyoruz; böylece ilk sinyal bile 0 der.",
    "s13": "Kısa bir soru: 90'ı 45 yapın. Kol nereyi gösterir? Durdurun ve tahmin edin.",
    "s14": "Yatay ile dik arasının tam ortasını. Orijinal sayılarla ise kol 0, 90, 180 der ve geri döner.",
    "s15": "Şimdi bariyer. Kural basit görünüyor: bir şey 15 santimetreden yakınsa, aç.",
    "s16": "Ama tam 15'te duran bir araba düşünün. Ölçüm titreşir: 14, 15, 16. Tek bir sınırla kol seğirirdi: aç, kapat, aç.",
    "s17": "Bu yüzden iki sınır kullanıyoruz. 15'in altında aç, ama yalnızca 20'nin üstünde kapat. Otomatik bir kapı gibi: yaklaşınca açılır, siz hâlâ oradayken kapanmaz.",
    "s18": "Kodda bunlar iki sabit. Bir tane daha var: araba gittikten sonra kapatmadan önce 2 saniye bekle.",
    "s19": "Kol gerçek bir bariyer gibi hareket etmeli, birden fırlamamalı. millis ile her 10 milisaniyede bir derece ilerletiyoruz; böylece 90 derece yaklaşık saniyenin onda dokuzu sürüyor.",
    "s20": "Hiçbir yerde delay yok; bu yüzden sensör, kol hareket ederken bile saniyede yaklaşık 15 kez ölçmeye devam ediyor.",
    "s22": "15 santimetrenin altında: kol yumuşakça kalkıyor ve ışık yeşile dönüyor.",
    "s23": "Araba geçiyor. 2 saniye sonra kol geri iniyor ve ışık yine kırmızı.",
    "s24": "Kartınız yeniden başlıyorsa ya da servo titriyorsa, güce bakın. Küçük bir servo hareket ederken 800 miliampere kadar akım çekebilir; bilgisayarın USB portu ise genelde 500 civarı verir.",
    "s25": "Çözüm: servoya ayrı bir 5 voltluk güç kaynağı verin ve o kaynağın toprağını Arduino'nun toprağına bağlayın.",
}


def build():
    import importlib.util
    spec = importlib.util.spec_from_file_location("make_dubs", ROOT / "make_dubs.py")
    md = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(md)
    assert set(TR_FIX) <= set(IDS)
    out = {"tr": {s["id"]: TR_FIX.get(s["id"], s["tr"]) for s in SCRIPT["segments"]}}
    for lang, lines in (("hi", md.HI), ("pt", md.PT), ("es", md.ES)):
        out[lang] = {k: md.written(v).replace("U S B", "USB") for k, v in zip(IDS, lines)}
    return out


if __name__ == "__main__":
    d = ROOT / "subs_en"
    d.mkdir(exist_ok=True)
    for lang, seg in build().items():
        assert list(seg) == IDS, lang
        (d / f"{lang}.json").write_text(json.dumps({"lang": lang, "segments": seg}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("subs_en written: tr, hi, pt, es (31 segments each)")
