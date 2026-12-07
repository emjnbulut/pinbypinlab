"""DRAFT (English script not approved by the creator yet) - source of uno/video/ep02/subs_en/{tr,hi,pt,es}.json.
Full subtitle translations timed to the ENGLISH audio (script.json subs_follow=en), written subtitle spelling (digits).
tr: script.json "tr" (full) with digit fixes. hi/pt/es: the dub texts from make_dubs.py (same meaning, not shortened for
speech in the English-audio case) with numbers, units and names in written form.
Usage: python uno/video/ep02/make_subs_en.py   (run make_dubs.py first)
"""
import json
from pathlib import Path

ROOT = Path(__file__).parent
SCRIPT = json.loads((ROOT / "script.json").read_text(encoding="utf-8"))
IDS = [s["id"] for s in SCRIPT["segments"]]

TR_FIX = {
    "s06": "Teknik olarak: sensör 40 kilohertzlik 8 kısa ses darbesi gönderir; bu, bizim duyamayacağımız kadar yüksek bir ses. Sonra yankının ne kadar sürede döndüğünü ölçer.",
    "s07": "Kart bu süreyi mikrosaniye cinsinden ölçer. 58'e bölerseniz santimetreyi bulursunuz. Ses gidip geri geliyor; 58 bunu zaten hesaba katıyor.",
    "s08": "Vadiden farkı şu: bu sensör sadece düz önüne, yaklaşık 15 derecelik dar bir koni içinde bakar; 2 santimetreden 4 metreye kadar.",
    "s09": "Hadi bağlayalım. Sensörün dört pini var. VCC 5 volta, GND toprağa, trig 9 numaralı pine, echo da 10 numaralı pine.",
    "s10": "Buzzer'ın artı bacağı 8 numaralı pine, diğer bacağı toprağa.",
    "s11": "Ve üç LED, her biri 220 ohmluk bir dirençle: yeşil 4 numaralı pine, sarı 3'e, kırmızı 2'ye. Uzun bacak pine doğru bakıyor.",
    "s12": "Önce sadece mesafe. trig'i 10 mikrosaniye HIGH yapın, sensör ölçüme başlar.",
    "s13": "Sonra pulseIn, echo'nun HIGH olmasını bekler ve ne kadar HIGH kaldığını mikrosaniye olarak döndürür. 30 milisaniye içinde bir şey dönmezse 0 döndürür.",
    "s14": "Küçük bir soru: elinizi 20 santimetre uzakta tutuyorsunuz. Serial Monitor hangi sayıyı gösterir? Durdurun ve tahmin edin.",
    "s15": "Tabii ki yaklaşık 20. Elinizi oynatın, sayı onu takip ediyor, saniyede 5 kez.",
    "s16": "Şimdi gerçek sensör. Mesafeyi bir trafik ışığındaki renkler gibi üç bölgeye ayırın. 50 santimetreden uzak: yeşil, sessizlik.",
    "s17": "50 ile 20 arası: sarı ve yaklaştıkça hızlanan bipler. 20'den yakın: kırmızı ve tek uzun ses.",
    "s18": "Mesafeyi ritme tek satır çeviriyor. map, 50 santimetreyi 600 milisaniyede bir bipe, 20 santimetreyi 150 milisaniyede bir bipe dönüştürür.",
    "s19": "Bipin kendisi tone: buzzer'a 1000 hertzlik bir ses dalgası gönderir, ta ki noTone onu durdurana kadar.",
    "s24": "Ve 20 santimetrede: kırmızı ve uzun ses. Dur!",
}

# written-form overrides for the dub texts (digits, units); every other segment is identical to the dub text.
HI_FIX = {
    "s06": "तकनीकी रूप से: sensor 40 kHz पर आवाज़ की 8 तेज़ pulses भेजता है, जो हम सुन नहीं सकते। फिर गूँज लौटने का समय नापता है।",
    "s07": "Board ये समय microseconds में नापता है। इसे 58 से भाग दें, तो centimeters मिलते हैं। आवाज़ जाती और लौटती है, और 58 इसे संभाल लेता है।",
    "s08": "घाटी से फ़र्क: ये sensor सिर्फ़ सीधे देखता है, लगभग 15 degree के पतले cone में, 2 cm से 4 मीटर तक।",
    "s09": "चलिए wiring करें। Sensor में चार pins हैं। VCC 5 V पर, GND ground पर, trig पिन 9 पर, और echo पिन 10 पर।",
    "s10": "Buzzer की plus टाँग पिन 8 पर, दूसरी ground पर।",
    "s11": "और तीन LEDs, हर एक 220 ohm resistor से: हरी पिन 4, पीली 3, लाल 2 पर। लंबी टाँग pin की ओर।",
    "s12": "पहले सिर्फ़ दूरी। Trig को 10 microseconds के लिए high करें, और sensor नापना शुरू करता है।",
    "s13": "फिर pulseIn echo के high होने का इंतज़ार करता है और बताता है वो कितनी देर high रहा, microseconds में। 30 milliseconds में कुछ न लौटे, तो 0 देता है।",
    "s14": "छोटा सवाल: हाथ 20 centimeter दूर है। Serial Monitor में कौन सा number दिखेगा? रुकें और अंदाज़ा लगाएँ।",
    "s15": "लगभग 20, बिल्कुल। हाथ हिलाएँ, number साथ चलता है, सेकंड में 5 बार।",
    "s16": "अब असली sensor। दूरी को तीन zones में बाँटें, traffic light के रंगों जैसे। 50 centimeter से दूर: हरा, चुप्पी।",
    "s17": "50 और 20 के बीच: पीला, और पास आने पर तेज़ होती बीप। 20 से पास: लाल, और एक लंबी आवाज़।",
    "s18": "एक line दूरी को लय बनाती है। map 50 centimeter को हर 600 milliseconds की बीप, और 20 को हर 150 की बीप बनाता है।",
    "s19": "बीप खुद tone है: ये buzzer को 1000 hertz की आवाज़ भेजता है, जब तक noTone रोके नहीं।",
    "s24": "और 20 centimeter पर: लाल, और लंबी आवाज़। रुको!",
}
PT_FIX = {
    "s06": "Tecnicamente: o sensor envia 8 pulsos rápidos de som a 40 quilohertz, agudos demais para ouvirmos. Depois mede quanto o eco demora.",
    "s07": "A placa mede esse tempo em microssegundos. Divida por 58 e você tem centímetros. O som vai e volta, e o 58 já cuida disso.",
    "s08": "A diferença do cânion: este sensor só olha para a frente, num cone estreito de uns 15 graus, de 2 centímetros a 4 metros.",
    "s09": "Vamos ligar. O sensor tem quatro pinos. VCC vai em 5 volts, GND no terra, trig no pino 9 e echo no pino 10.",
    "s10": "A perna positiva do buzzer vai no pino 8, a outra no terra.",
    "s11": "E três LEDs, cada um com um resistor de 220 ohms: verde no pino 4, amarelo no 3, vermelho no 2. A perna longa vai para o pino.",
    "s12": "Primeiro, só a distância. Coloque trig em alto por 10 microssegundos, e o sensor inicia uma medição.",
    "s13": "Depois o pulseIn espera o echo subir e devolve quanto tempo ele ficou alto, em microssegundos. Se nada voltar em 30 milissegundos, devolve 0.",
    "s14": "Pergunta rápida: sua mão está a 20 centímetros. Que número o Serial Monitor vai mostrar? Pause e chute.",
    "s15": "Uns 20, claro. Mexa a mão e o número a acompanha, 5 vezes por segundo.",
    "s16": "Agora o sensor de verdade. Divida a distância em três zonas, como as cores de um semáforo. Mais longe que 50 centímetros: verde, silêncio.",
    "s17": "Entre 50 e 20: amarelo, e bipes que aceleram ao chegar perto. Mais perto que 20: vermelho, e um som longo.",
    "s18": "Uma linha transforma distância em ritmo. O map leva 50 centímetros a um bipe a cada 600 milissegundos, e 20 a um a cada 150.",
    "s19": "O bipe em si é o tone: ele envia uma onda sonora de 1000 hertz ao buzzer, até o noTone parar.",
    "s24": "E a 20 centímetros: vermelho, e o som longo. Pare!",
}
ES_FIX = {
    "s06": "Técnicamente: el sensor envía 8 pulsos rápidos de sonido a 40 kilohertz, demasiado agudos para oírlos. Luego mide cuánto tarda el eco.",
    "s07": "La placa mide ese tiempo en microsegundos. Divídelo entre 58 y tienes centímetros. El sonido va y vuelve, y el 58 ya lo cubre.",
    "s08": "La diferencia con el cañón: este sensor solo mira al frente, en un cono estrecho de unos 15 grados, de 2 centímetros a 4 metros.",
    "s09": "Conectemos. El sensor tiene cuatro pines. VCC va a 5 voltios, GND a tierra, trig al pin 9 y echo al pin 10.",
    "s10": "La pata positiva del buzzer va al pin 8, la otra a tierra.",
    "s11": "Y tres LEDs, cada uno con resistencia de 220 ohmios: verde en el pin 4, amarillo en el 3, rojo en el 2. Pata larga hacia el pin.",
    "s12": "Primero, solo la distancia. Pon trig en alto 10 microsegundos, y el sensor inicia una medición.",
    "s13": "Luego pulseIn espera a que echo suba y devuelve cuánto tiempo estuvo alto, en microsegundos. Si no vuelve nada en 30 milisegundos, devuelve 0.",
    "s14": "Pregunta rápida: tienes la mano a 20 centímetros. ¿Qué número mostrará el Serial Monitor? Pausa y adivina.",
    "s15": "Unos 20, claro. Mueve la mano y el número la sigue, 5 veces por segundo.",
    "s16": "Ahora el sensor de verdad. Divide la distancia en tres zonas, como los colores de un semáforo. Más lejos de 50 centímetros: verde, silencio.",
    "s17": "Entre 50 y 20: amarillo, y pitidos que aceleran al acercarte. Más cerca de 20: rojo, y un sonido largo.",
    "s18": "Una línea convierte distancia en ritmo. map lleva 50 centímetros a un pitido cada 600 milisegundos, y 20 a uno cada 150.",
    "s19": "El pitido en sí es tone: envía una onda de sonido de 1000 hertz al buzzer, hasta que noTone la detiene.",
    "s24": "Y a 20 centímetros: rojo, y el sonido largo. ¡Alto!",
}


def build():
    import importlib.util
    spec = importlib.util.spec_from_file_location("make_dubs", ROOT / "make_dubs.py")
    md = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(md)
    out = {}
    out["tr"] = {s["id"]: TR_FIX.get(s["id"], s["tr"]) for s in SCRIPT["segments"]}
    for lang, lines, fix in (("hi", md.HI, HI_FIX), ("pt", md.PT, PT_FIX), ("es", md.ES, ES_FIX)):
        assert set(fix) <= set(IDS)
        seg = dict(zip(IDS, lines))
        seg.update(fix)
        out[lang] = seg
    return out


if __name__ == "__main__":
    d = ROOT / "subs_en"
    d.mkdir(exist_ok=True)
    for lang, seg in build().items():
        assert list(seg) == IDS, lang
        (d / f"{lang}.json").write_text(json.dumps({"lang": lang, "segments": seg}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("subs_en written: tr, hi, pt, es (31 segments each)")
