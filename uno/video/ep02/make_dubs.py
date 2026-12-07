"""DRAFT (English script not approved by the creator yet) - source of uno/video/ep02/dub/{hi,pt,es}.json.
The Turkish dub comes from uno/video/ep02/make_script.py via dub/tr.json.
HI: Hindi in Devanagari with common English tech words kept; PT: Brazilian Portuguese; ES: Latin-American Spanish.
Spoken numbers are words (only HC-SR04 keeps digits); dubs are never sped up, so every segment must stay <= 1.05x EN chars
(<= 1.00x for HI).
Usage: python uno/video/ep02/make_dubs.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent
SCRIPT = json.loads((ROOT / "script.json").read_text(encoding="utf-8"))
IDS = [s["id"] for s in SCRIPT["segments"]]
ALLOWED_DIGITS = ("HC-SR04",)
REQUIRED_TECH = ["HC-SR04", "trig", "echo", "pulseIn", "tone", "noTone", "delay", "millis", "map", "Serial Monitor"]
AIM_MAX = {"hi": 1.00, "pt": 1.05, "es": 1.05}
HARD_MAX = 1.05

HI = [
    "खिलौना कार दीवार की ओर बढ़ रही है, और बीप तेज़ होती जा रही हैं।",
    "और बहुत पास आते ही, एक लंबी चेतावनी की आवाज़ और लाल light। बिल्कुल असली कार जैसी।",
    "आज हम ये parking sensor बनाते हैं: एक sensor, एक buzzer और तीन lights से।",
    "ये HC-SR04 है, लगभग हर starter kit वाला ultrasonic sensor। ये दो चाँदी जैसी आँखें camera नहीं हैं। एक छोटा speaker है, दूसरा छोटा microphone।",
    "सोचिए आप घाटी में चिल्लाकर गिनते हैं जब तक गूँज लौटे। जितना ज़्यादा इंतज़ार, दीवार उतनी दूर।",
    "तकनीकी रूप से: sensor चालीस kilohertz पर आवाज़ की आठ तेज़ pulses भेजता है, जो हम सुन नहीं सकते। फिर गूँज का समय नापता है।",
    "Board ये समय microseconds में नापता है। इसे अट्ठावन से भाग दें, तो centimeters मिलते हैं। आवाज़ जाती और लौटती है, अट्ठावन इसे संभाल लेता है।",
    "घाटी से फ़र्क: ये sensor सिर्फ़ सीधे देखता है, लगभग पंद्रह degree के पतले cone में, दो centimeter से चार मीटर तक।",
    "चलिए wiring करें। Sensor में चार pins हैं। V C C पाँच volt पर, G N D ground पर, trig पिन नौ पर, और echo पिन दस पर।",
    "Buzzer की plus टाँग पिन आठ पर, दूसरी ground पर।",
    "और तीन LEDs, हर एक दो सौ बीस ohm resistor से: हरी पिन चार, पीली तीन, लाल दो। लंबी टाँग pin की ओर।",
    "पहले सिर्फ़ दूरी। Trig को दस microseconds के लिए high करें, और sensor नापना शुरू करता है।",
    "फिर pulseIn echo के high होने का इंतज़ार करता है और बताता है वो कितनी देर high रहा, microseconds में। तीस milliseconds में कुछ न लौटे, तो शून्य।",
    "छोटा सवाल: हाथ बीस centimeter दूर है। Serial Monitor में कौन सा number दिखेगा? रुकें और अंदाज़ा लगाएँ।",
    "लगभग बीस, बिल्कुल। हाथ हिलाएँ, number साथ चलता है, सेकंड में पाँच बार।",
    "अब असली sensor। दूरी को तीन zones में बाँटें, traffic light के रंगों जैसे। पचास centimeter से दूर: हरा, चुप्पी।",
    "पचास और बीस के बीच: पीला, और पास आने पर तेज़ होती बीप। बीस से पास: लाल, और एक लंबी आवाज़।",
    "एक line दूरी को लय बनाती है। map पचास centimeter को हर छह सौ milliseconds की बीप, और बीस को हर एक सौ पचास की बीप बनाता है।",
    "बीप खुद tone है: ये buzzer को एक हज़ार hertz की आवाज़ भेजता है, जब तक noTone रोके नहीं।",
    "और यही trick है: लय के लिए delay नहीं। delay में board बीप के बीच रुक जाता, और नापना बंद हो जाता।",
    "इसकी जगह millis से घड़ी देखते हैं, जैसे खाना बनाते समय घड़ी देखना: अगली बीप का समय हुआ? नहीं, तो फिर नापें।",
    "चलिए test करें। कार दूर से शुरू: हरा, और शांत।",
    "पास आने पर: पीला, बीप शुरू, पहले धीमी, फिर और तेज़।",
    "और बीस centimeter पर: लाल, और लंबी आवाज़। रुको!",
    "आम हैरानी: इसे तकिए या sweater की ओर करें, तो शायद वो उसे देखे ही नहीं। नरम चीज़ें आवाज़ सोख लेती हैं, लौटाती नहीं।",
    "अगर buzzer सिर्फ़ click करे या एक ही बीप बजाए, तो शायद active वाला है। हमारा passive है: tone जो note भेजे, वही बजाता है।",
    "रुकें और अपने शब्दों में कहें: बीप की लय के लिए delay क्यों नहीं चल सकता?",
    "क्योंकि delay में board कुछ और नहीं करता, तो दूरी नापना रुक जाता, और बीप कार से पीछे रह जातीं।",
    "अब आप आवाज़ से दूरी नाप सकते हैं, उसे lights और बीप की लय बना सकते हैं, और millis से board को चुस्त रख सकते हैं।",
    "अगली बार, यही sensor एक छोटी servo motor से barrier खुद खोलेगा।",
    "Code, wiring और हर link description में है। घर में parking sensor कहाँ लगाएँगे? Comments में बताएँ।",
]

PT = [
    "Um carrinho de brinquedo vai à parede, e os bipes aceleram.",
    "E perto demais, um alerta longo e uma luz vermelha. Igual a um carro de verdade.",
    "Hoje montamos este sensor de estacionamento, com um sensor, um buzzer e três luzes.",
    "Este é o HC-SR04, o sensor ultrassônico de quase todo kit iniciante. Esses dois olhos prateados não são câmeras. Um é um alto-falante minúsculo, o outro um microfone.",
    "Imagine gritar num cânion e contar até o eco voltar. Quanto mais você espera, mais longe está a parede.",
    "Tecnicamente: o sensor envia oito pulsos rápidos de som a quarenta quilohertz, agudos demais para ouvirmos. Depois mede quanto o eco demora.",
    "A placa mede esse tempo em microssegundos. Divida por cinquenta e oito e você tem centímetros. O som vai e volta, e o cinquenta e oito já cuida disso.",
    "A diferença do cânion: este sensor só olha para a frente, num cone estreito de uns quinze graus, de dois centímetros a quatro metros.",
    "Vamos ligar. O sensor tem quatro pinos. V C C vai em cinco volts, G N D no terra, trig no pino nove e echo no pino dez.",
    "A perna positiva do buzzer vai no pino oito, a outra no terra.",
    "E três LEDs, cada um com um resistor de duzentos e vinte ohms: verde no pino quatro, amarelo no três, vermelho no dois. A perna longa vai para o pino.",
    "Primeiro, só a distância. Coloque trig em alto por dez microssegundos, e o sensor inicia uma medição.",
    "Depois o pulseIn espera o echo subir e devolve quanto tempo ele ficou alto, em microssegundos. Se nada voltar em trinta milissegundos, devolve zero.",
    "Pergunta rápida: sua mão está a vinte centímetros. Que número o Serial Monitor vai mostrar? Pause e chute.",
    "Uns vinte, claro. Mexa a mão e o número a acompanha, cinco vezes por segundo.",
    "Agora o sensor de verdade. Divida a distância em três zonas, como as cores de um semáforo. Mais longe que cinquenta centímetros: verde, silêncio.",
    "Entre cinquenta e vinte: amarelo, e bipes que aceleram ao chegar perto. Mais perto que vinte: vermelho, e um som longo.",
    "Uma linha transforma distância em ritmo. O map leva cinquenta centímetros a um bipe a cada seiscentos milissegundos, e vinte a um a cada cento e cinquenta.",
    "O bipe em si é o tone: ele envia uma onda sonora de mil hertz ao buzzer, até o noTone parar.",
    "E aqui está o truque: não usamos delay no ritmo. Com delay, a placa travaria entre os bipes e pararia de medir.",
    "Em vez disso, olhamos o relógio com millis, como espiar o relógio enquanto cozinha: já é hora do próximo bipe? Se não, meça de novo.",
    "Vamos testar. O carro começa longe: verde, e quieto.",
    "Mais perto: amarelo, bipes lentos, depois mais rápidos.",
    "E a vinte centímetros: vermelho, e o som longo. Pare!",
    "Surpresa comum: aponte para um travesseiro ou um suéter e ele pode nem enxergar. Coisas macias engolem o som em vez de devolver.",
    "E se seu buzzer só estala ou toca um bipe fixo, pode ser o ativo. O nosso é passivo: toca a nota que o tone enviar.",
    "Pause e explique com suas palavras: por que não podemos usar delay no ritmo dos bipes?",
    "Porque durante um delay a placa não faz mais nada, então pararia de medir a distância, e os bipes atrasariam em relação ao carro.",
    "Agora você sabe medir distância com som, transformá-la em luzes e ritmo de bipes, e manter a placa responsiva com millis.",
    "Na próxima, o mesmo sensor abre uma cancela sozinho, com um pequeno servo motor.",
    "O código, a ligação e todos os links estão na descrição. Onde você colocaria um sensor de estacionamento em casa? Conte nos comentários.",
]

ES = [
    "Un carrito rueda hacia la pared, y los pitidos aceleran.",
    "Y muy cerca, un sonido largo de alerta y luz roja. Igual que un carro real.",
    "Hoy armamos este sensor de estacionamiento, con un sensor, un buzzer y tres luces.",
    "Este es el HC-SR04, el sensor ultrasónico de casi todo kit inicial. Esos dos ojos plateados no son cámaras. Uno es un parlante diminuto, el otro un micrófono.",
    "Imagina gritar en un cañón y contar hasta que vuelva el eco. Mientras más esperas, más lejos está la pared.",
    "Técnicamente: el sensor envía ocho pulsos rápidos de sonido a cuarenta kilohertz, demasiado agudos para oírlos. Luego mide cuánto tarda el eco.",
    "La placa mide ese tiempo en microsegundos. Divídelo entre cincuenta y ocho y tienes centímetros. El sonido va y vuelve, y el cincuenta y ocho ya lo cubre.",
    "La diferencia con el cañón: este sensor solo mira al frente, en un cono estrecho de unos quince grados, de dos centímetros a cuatro metros.",
    "Conectemos. El sensor tiene cuatro pines. V C C va a cinco voltios, G N D a tierra, trig al pin nueve y echo al pin diez.",
    "La pata positiva del buzzer va al pin ocho, la otra a tierra.",
    "Y tres LEDs, cada uno con resistencia de doscientos veinte ohmios: verde en el pin cuatro, amarillo en el tres, rojo en el dos. Pata larga hacia el pin.",
    "Primero, solo la distancia. Pon trig en alto diez microsegundos, y el sensor inicia una medición.",
    "Luego pulseIn espera a que echo suba y devuelve cuánto tiempo estuvo alto, en microsegundos. Si no vuelve nada en treinta milisegundos, devuelve cero.",
    "Pregunta rápida: tienes la mano a veinte centímetros. ¿Qué número mostrará el Serial Monitor? Pausa y adivina.",
    "Unos veinte, claro. Mueve la mano y el número la sigue, cinco veces por segundo.",
    "Ahora el sensor de verdad. Divide la distancia en tres zonas, como los colores de un semáforo. Más lejos de cincuenta centímetros: verde, silencio.",
    "Entre cincuenta y veinte: amarillo, y pitidos que aceleran al acercarte. Más cerca de veinte: rojo, y un sonido largo.",
    "Una línea convierte distancia en ritmo. map lleva cincuenta centímetros a un pitido cada seiscientos milisegundos, y veinte a uno cada ciento cincuenta.",
    "El pitido en sí es tone: envía una onda de sonido de mil hertz al buzzer, hasta que noTone la detiene.",
    "Y aquí está el truco: no usamos delay para el ritmo. Con delay, la placa se congelaría entre pitidos y dejaría de medir.",
    "En cambio, revisamos el reloj con millis, como mirar el reloj mientras cocinas: ¿ya toca el siguiente pitido? Si no, mide otra vez.",
    "Probemos. El carro empieza lejos: verde, y en silencio.",
    "Más cerca: amarillo, pitidos lentos, luego más rápidos.",
    "Y a veinte centímetros: rojo, y el sonido largo. ¡Alto!",
    "Una sorpresa común: apúntalo a una almohada o un suéter y quizá ni lo vea. Lo suave se traga el sonido en vez de devolverlo.",
    "Y si tu buzzer solo hace clic o toca un pitido fijo, quizá es el activo. El nuestro es pasivo: toca la nota que tone le envíe.",
    "Pausa y dilo con tus palabras: ¿por qué no usar delay para el ritmo de los pitidos?",
    "Porque en un delay la placa no hace nada más, dejaría de medir, y los pitidos irían atrasados respecto al carro.",
    "Ahora sabes medir distancia con sonido, convertirla en luces y ritmo de pitidos, y mantener la placa receptiva con millis.",
    "La próxima, el mismo sensor abre una barrera solo, con un pequeño servomotor.",
    "Código, cableado y enlaces están en la descripción. ¿Dónde pondrías un sensor de estacionamiento en casa? Dilo en los comentarios.",
]


def check(langs, english):
    failures = []
    print("\n--- Per-segment length ratio vs EN (chars) ---")
    print(f"{'seg':<4} {'EN':>4}  " + "  ".join(f"{lg:>12}" for lg in langs))
    for sid in IDS:
        n = len(english[sid])
        cells = []
        for lg, seg in langs.items():
            r = len(seg[sid]) / n
            mark = "!" if r > AIM_MAX[lg] + 1e-9 else " "
            cells.append(f"{len(seg[sid]):3d} ({r:4.2f}){mark}")
        print(f"{sid:<4} {n:4d}  " + "  ".join(cells))
    print("\n--- Summary ---")
    for lang, seg in langs.items():
        ratios = {k: len(seg[k]) / len(english[k]) for k in english}
        worst = max(ratios, key=ratios.get)
        print(f"{lang}: max {ratios[worst]:.2f} ({worst}), mean {sum(ratios.values())/len(ratios):.2f}, limit {AIM_MAX[lang]:.2f}")
        for k, r in ratios.items():
            if r > AIM_MAX[lang] + 1e-9:
                print(f"  FAIL {lang} {k}: {r:.3f} ({len(seg[k])} vs {len(english[k])})")
                failures.append((lang, k, r))
        for k, v in seg.items():
            c = v
            for tok in ALLOWED_DIGITS:
                c = c.replace(tok, "")
            if re.search(r"\d", c):
                print(f"  DIGITS in {lang} {k}: {v}")
                failures.append((lang, k, "digits"))
        joined = "\n".join(seg.values())
        for term in REQUIRED_TECH:
            if term not in joined:
                print(f"  MISSING exact term '{term}' in {lang}")
                failures.append((lang, "missing", term))
    return failures


if __name__ == "__main__":
    english = {s["id"]: s["text"] for s in SCRIPT["segments"]}
    out = ROOT / "dub"
    out.mkdir(exist_ok=True)
    langs = {}
    for lang, voice, lines in (("hi", "hi-IN-MadhurNeural", HI), ("pt", "pt-BR-AntonioNeural", PT), ("es", "es-MX-JorgeNeural", ES)):
        assert len(lines) == len(IDS), (lang, len(lines), len(IDS))
        seg = dict(zip(IDS, lines))
        langs[lang] = seg
        payload = {"draft": True, "voice": voice, "rate": "+0%", "segments": seg}
        (out / f"{lang}.json").write_text(json.dumps(payload, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("dubs written:", ", ".join(langs))
    failures = check(langs, english)
    if failures:
        raise SystemExit(f"{len(failures)} check failure(s)")
