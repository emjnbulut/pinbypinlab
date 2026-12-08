"""DRAFT (English script not approved by the creator yet) - source of uno/video/ep03/dub/{hi,pt,es}.json.
The Turkish dub comes from uno/video/ep03/make_script.py via dub/tr.json.
HI: Hindi in Devanagari with common English tech words kept; PT: Brazilian Portuguese; ES: Latin-American Spanish.
Numbers are written once as {spoken|written}: dubs use the spoken words, make_subs_en.py uses the written digits.
Only SG90 keeps digits in dub texts; dubs are never sped up, so every segment must stay <= 1.05x EN chars
(<= 1.00x for HI).
Usage: python uno/video/ep03/make_dubs.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent
SCRIPT = json.loads((ROOT / "script.json").read_text(encoding="utf-8"))
IDS = [s["id"] for s in SCRIPT["segments"]]
ALLOWED_DIGITS = ("SG90",)
REQUIRED_TECH = ["SG90", "Servo", "write", "attach", "millis", "delay", "trig", "echo"]
AIM_MAX = {"hi": 1.00, "pt": 1.05, "es": 1.05}
HARD_MAX = 1.05
MARK = re.compile(r"\{([^{}|]*)\|([^{}|]*)\}")


def spoken(t):
    return MARK.sub(lambda m: m.group(1), t)


def written(t):
    return MARK.sub(lambda m: m.group(2), t)


HI = [
    "खिलौना कार barrier तक आती है। Light लाल, arm नीचे।",
    "फिर arm अपने आप उठता है, धीरे और smooth, और light हरी हो जाती है।",
    "आज हम ये automatic barrier बनाते हैं: एक sensor, एक छोटी motor और दो lights से।",
    "ये SG90 है, लगभग हर starter kit वाली micro servo। ये बस घूमती रहने वाली motor नहीं है। आप इसे angle बताते हैं, और ये वहीं पहुँच जाती है।",
    "सोचिए दरवाज़े से कहें: {नब्बे|90} degree तक खुलो। वो वहाँ जाकर रुकता है, थोड़ा धक्का दें तब भी।",
    "तकनीकी रूप से: हर {बीस|20} milliseconds में board signal wire पर एक छोटी pulse भेजता है। उसकी लंबाई angle तय करती है। लगभग {एक|1} millisecond एक छोर, {डेढ़|1.5} बीच, {दो|2} दूसरा छोर।",
    "कुल मिलाकर ये लगभग {एक सौ अस्सी|180} degree घूमती है। और तेज़ है: अपने आप, {नब्बे|90} degree एक सेकंड के पाँचवें हिस्से से कम में पहुँचती है।",
    "Wiring करें। Servo में तीन wires हैं। भूरी ground पर, लाल {पाँच|5} volt पर, और नारंगी, यानी signal, पिन {छह|6} पर।",
    "Distance sensor: इसके power pins {पाँच|5} volt और ground पर, trig पिन {नौ|9} पर, और echo पिन {दस|10} पर।",
    "और दो LEDs, हर एक {दो सौ बीस|220} ohm resistor से: हरी पिन {चार|4} पर, लाल पिन {दो|2} पर।",
    "पहले सिर्फ़ servo। Servo library जोड़ें, एक servo बनाएँ, और उसे पिन {छह|6} से attach करें।",
    "फिर write degrees में angle लेता है: {शून्य|0}, {नब्बे|90}, {एक सौ अस्सी|180}। attach से पहले हम {शून्य|0} लिखते हैं, ताकि पहला ही signal {शून्य|0} कहे।",
    "छोटा सवाल: {नब्बे|90} को {पैंतालीस|45} कर दें। Arm किधर इशारा करेगा? रुकें और अंदाज़ा लगाएँ।",
    "सपाट और सीधे ऊपर के ठीक बीच। और असली numbers से, arm {शून्य|0}, {नब्बे|90}, {एक सौ अस्सी|180} तक झूलता है, और लौटता है।",
    "अब barrier। नियम आसान लगता है: कुछ {पंद्रह|15} centimeter से पास हो, तो खोलो।",
    "अब सोचिए कार ठीक {पंद्रह|15} पर रुकी है। Reading काँपती है: {चौदह|14}, {पंद्रह|15}, {सोलह|16}। एक limit से arm फड़कता: खुला, बंद, खुला।",
    "इसलिए दो limits रखते हैं। {पंद्रह|15} से नीचे खोलो, पर बंद सिर्फ़ {बीस|20} से ऊपर करो। Automatic door जैसा: पास जाने पर खुलता है, आप खड़े हों तो बंद नहीं होता।",
    "Code में ये दो constants हैं। और एक और: कार जाने के बाद, बंद करने से पहले {दो|2} सेकंड रुकें।",
    "Arm असली barrier जैसे चले, झटके से नहीं। millis से हर {दस|10} milliseconds में एक degree, तो {नब्बे|90} degree में {एक सेकंड से थोड़ा कम|0.9 सेकंड}।",
    "कहीं delay नहीं है, इसलिए arm चलते समय भी sensor सेकंड में लगभग {पंद्रह|15} बार नापता रहता है।",
    "चलिए test करें। कार पास आती है: लाल light, arm नीचे।",
    "{पंद्रह|15} centimeter से कम: arm smooth उठता है, और light हरी हो जाती है।",
    "कार निकल जाती है। {दो|2} सेकंड बाद arm फिर नीचे आता है, और light फिर लाल।",
    "Board restart हो, या servo काँपे, तो power देखें। छोटी servo चलते समय {आठ सौ|800} milliamps तक खींच सकती है, और computer का U S B port आमतौर पर लगभग {पाँच सौ|500} देता है।",
    "हल: servo को अपना {पाँच|5} volt का supply दें, और उसकी ground को Arduino की ground से जोड़ें।",
    "और servo घुरघुराए, तो वो किसी चीज़ से टकरा रहा है। इसमें बहुत current लगता है, इसलिए arm को चलने की जगह दें।",
    "रुकें और अपने शब्दों में कहें: barrier एक की जगह दो distances क्यों इस्तेमाल करता है?",
    "क्योंकि एक limit के पास reading काँपती है, और arm फड़कता। खोलने और बंद करने के बीच का gap उसे शांत रखता है।",
    "अब आप servo को किसी भी angle पर ले जा सकते हैं, millis से smooth चला सकते हैं, और दो limits से फड़कना रोकते हैं।",
    "अगली बार, sensor servo के ऊपर बैठेगा, और दोनों मिलकर एक radar बनेंगे जो आपकी screen पर बनाता है।",
    "Code, wiring और हर link description में है। आप servo से क्या automate करेंगे? Comments में बताएँ।",
]

PT = [
    "Um carro chega à cancela. Luz vermelha, braço baixo.",
    "O braço sobe sozinho, suave, e a luz fica verde.",
    "Hoje montamos esta cancela com sensor, motorzinho e duas luzes.",
    "Este é o SG90, micro servo de quase todo kit. Não só gira: você diz o ângulo e ele vai até lá.",
    "Imagine dizer a uma porta: abra a {noventa|90} graus. Ela vai e fica, mesmo empurrada.",
    "A cada {vinte|20} milissegundos, um pulso no fio de sinal. O tamanho define o ângulo: {um|1} milissegundo, uma ponta; {um e meio|1,5}, o meio; {dois|2}, a outra.",
    "Gira uns {cento e oitenta|180} graus, rápido: pula {noventa|90} graus em menos de um quinto de segundo.",
    "Vamos ligar. O servo tem três fios. Marrom no terra, vermelho em {cinco|5} volts, e laranja, o sinal, no pino {seis|6}.",
    "Sensor de distância: alimentação em {cinco|5} volts e terra, trig no pino {nove|9}, echo no pino {dez|10}.",
    "Dois LEDs com resistor de {duzentos e vinte|220} ohms: verde no pino {quatro|4}, vermelho no {dois|2}.",
    "Só o servo: biblioteca Servo, crie um servo e faça attach no pino {seis|6}.",
    "Depois write recebe um ângulo em graus: {zero|0}, {noventa|90}, {cento e oitenta|180}. Escrevemos {zero|0} antes do attach, para o primeiro sinal já dizer {zero|0}.",
    "Troque {noventa|90} por {quarenta e cinco|45}. Para onde o braço aponta? Pause e chute.",
    "Meio caminho entre deitado e reto. Nos originais, varre {zero|0}, {noventa|90}, {cento e oitenta|180} e volta.",
    "Agora a cancela. Se algo estiver a menos de {quinze|15} centímetros, abra.",
    "Um carro parado em {quinze|15}: a leitura oscila, {catorze|14}, {quinze|15}, {dezesseis|16}. Com um só limite, o braço tremeria.",
    "Por isso dois limites: abra abaixo de {quinze|15}, feche só acima de {vinte|20}. Como uma porta automática: não fecha enquanto você está ali.",
    "Duas constantes no código e mais uma: saído o carro, espere {dois|2} segundos para fechar.",
    "O braço deve mover-se como cancela real. Com millis, um grau a cada {dez|10} milissegundos; {noventa|90} graus levam {nove décimos de segundo|0,9 segundo}.",
    "Sem delay, o sensor mede umas {quinze|15} vezes por segundo, mesmo com o braço se movendo.",
    "Teste: carro chega, luz vermelha, braço baixo.",
    "A menos de {quinze|15} centímetros: braço sobe, luz verde.",
    "Carro passa. {Dois|2} segundos depois, braço desce e luz vermelha.",
    "Se a placa reiniciar ou o servo tremer, confira a energia. Um servo pequeno puxa até {oitocentos|800} miliamperes; a U S B dá uns {quinhentos|500}.",
    "A solução: dê ao servo uma fonte própria de {cinco|5} volts, com terra ligado ao do Arduino.",
    "E se o servo rosnar, ele está empurrando algo. Isso puxa muita corrente, então dê espaço ao braço.",
    "Pause e diga com suas palavras: por que a cancela usa duas distâncias em vez de uma?",
    "Com um limite só, a leitura oscila e o braço treme. Uma folga entre abrir e fechar acalma.",
    "Agora você move um servo para qualquer ângulo, suave com millis, e evita tremores com dois limites.",
    "Na próxima, sensor e servo juntos viram um radar que desenha na tela.",
    "O código, a ligação e todos os links estão na descrição. O que você automatizaria com um servo? Conte nos comentários.",
]

ES = [
    "Llega un carro. Luz roja, barrera abajo.",
    "El brazo sube solo, suave, y la luz es verde.",
    "Hoy armamos esta barrera con sensor, motorcito y dos luces.",
    "Este es el SG90, el micro servo de casi todo kit. No solo gira: le dices un ángulo y va ahí.",
    "Dile a una puerta: ábrete a {noventa|90} grados. Va y se queda, aunque la empujes.",
    "Cada {veinte|20} milisegundos la placa manda un pulso por el cable de señal. Su ancho define el ángulo: {un|1} milisegundo, un extremo; {uno y medio|1,5}, el centro; {dos|2}, el otro.",
    "Gira unos {ciento ochenta|180} grados, y es rápido: salta {noventa|90} grados en menos de un quinto de segundo.",
    "Conectemos. El servo tiene tres cables. Marrón a tierra, rojo a {cinco|5} voltios, y naranja, la señal, al pin {seis|6}.",
    "Sensor de distancia: alimentación a {cinco|5} voltios y tierra, trig al pin {nueve|9}, echo al pin {diez|10}.",
    "Dos LEDs con resistor de {doscientos veinte|220} ohmios: verde al {cuatro|4}, rojo al {dos|2}.",
    "Primero el servo: biblioteca Servo, crea un servo y haz attach al pin {seis|6}.",
    "Luego write recibe un ángulo: {cero|0}, {noventa|90}, {ciento ochenta|180}. Ponemos {cero|0} antes de attach: parte en {cero|0}.",
    "Cambia {noventa|90} por {cuarenta y cinco|45}. ¿Adónde apunta? Pausa y adivina.",
    "A medio camino entre plano y vertical. Con los números originales, el brazo recorre {cero|0}, {noventa|90}, {ciento ochenta|180}, y vuelve.",
    "Ahora la barrera. Si algo está a menos de {quince|15} centímetros, abre.",
    "Pero un carro detenido en {quince|15}: la lectura parpadea, {catorce|14}, {quince|15}, {dieciséis|16}. Con un solo límite, el brazo temblaría.",
    "Por eso dos límites: abre bajo {quince|15}, cierra solo sobre {veinte|20}. Como una puerta automática: no se cierra mientras sigues ahí.",
    "Dos constantes en el código y una más: tras irse el carro, espera {dos|2} segundos.",
    "El brazo se mueve sin saltos. Con millis, un grado cada {diez|10} milisegundos; {noventa|90} grados toman {nueve décimos de segundo|0,9 segundos}.",
    "Sin delay, el sensor mide unas {quince|15} veces por segundo, incluso con el brazo moviéndose.",
    "Llega el carro: luz roja, brazo abajo.",
    "A menos de {quince|15} centímetros, brazo arriba y luz verde.",
    "El carro pasa. {Dos|2} segundos después, brazo abajo y luz roja.",
    "Si la placa se reinicia o el servo tiembla, revisa la energía. Un servo pequeño usa hasta {ochocientos|800} miliamperios; un puerto U S B da unos {quinientos|500}.",
    "Solución: fuente propia de {cinco|5} voltios, con la tierra unida a la del Arduino.",
    "Si el servo gruñe, empuja contra algo. Gasta mucha corriente: dale espacio al brazo.",
    "Pausa y dilo con tus palabras: ¿por qué la barrera usa dos distancias en vez de una?",
    "Con un límite la lectura parpadea y el brazo tiembla. Un margen entre ambos lo calma.",
    "Mueves un servo a cualquier ángulo, suave con millis y sin temblores con dos límites.",
    "La próxima, sensor sobre el servo: juntos son un radar que dibuja en pantalla.",
    "Código, cableado y enlaces en la descripción. ¿Qué automatizarías con un servo? Cuéntalo abajo.",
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
            if re.search(r"\d", c) or "{" in c:
                print(f"  DIGITS/MARKUP in {lang} {k}: {v}")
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
        seg = {k: spoken(v) for k, v in zip(IDS, lines)}
        langs[lang] = seg
        payload = {"draft": True, "voice": voice, "rate": "+0%", "segments": seg}
        (out / f"{lang}.json").write_text(json.dumps(payload, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("dubs written:", ", ".join(langs))
    failures = check(langs, english)
    if failures:
        raise SystemExit(f"{len(failures)} check failure(s)")
