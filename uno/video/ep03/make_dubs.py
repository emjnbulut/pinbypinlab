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
    "खिलौना कार एक barrier के पास आती है। Light लाल है, और arm नीचे है।",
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
    "Arm असली barrier जैसे चले, झटके से नहीं। millis से हम इसे हर {दस|10} milliseconds में एक degree चलाते हैं, तो {नब्बे|90} degree में लगभग {सेकंड का नौ दसवाँ हिस्सा|0.9 सेकंड} लगता है।",
    "कहीं delay नहीं है, इसलिए arm चलते समय भी sensor सेकंड में लगभग {पंद्रह|15} बार नापता रहता है।",
    "चलिए test करें। कार पास आती है: लाल light, arm नीचे।",
    "{पंद्रह|15} centimeter से कम: arm smooth उठता है, और light हरी हो जाती है।",
    "कार निकल जाती है। {दो|2} सेकंड बाद arm फिर नीचे आता है, और light फिर लाल।",
    "Board restart हो, या servo काँपे, तो power देखें। छोटी servo चलते समय {आठ सौ|800} milliamps तक खींच सकती है, और computer का U S B port आमतौर पर लगभग {पाँच सौ|500} देता है।",
    "हल: servo को अपना {पाँच|5} volt का supply दें, और उसकी ground को Arduino की ground से जोड़ें।",
    "और servo घुरघुराए, तो वो किसी चीज़ से टकरा रहा है। इसमें बहुत current लगता है, इसलिए arm को चलने की जगह दें।",
    "रुकें और अपने शब्दों में कहें: barrier एक की जगह दो distances क्यों इस्तेमाल करता है?",
    "क्योंकि एक limit के पास reading काँपती है, और arm फड़कता। खोलने और बंद करने के बीच का gap उसे शांत रखता है।",
    "अब आप servo को किसी भी angle पर ले जा सकते हैं, millis से smooth चला सकते हैं, और दो limits से फड़कना रोक सकते हैं।",
    "अगली बार, sensor servo के ऊपर बैठेगा, और दोनों मिलकर एक radar बनेंगे जो आपकी screen पर बनाता है।",
    "Code, wiring और हर link description में है। आप servo से क्या automate करेंगे? Comments में बताएँ।",
]

PT = [
    "Um carrinho chega a uma cancela. Luz vermelha, braço baixo.",
    "Então o braço sobe sozinho, devagar e suave, e a luz fica verde.",
    "Hoje montamos esta cancela automática, com um sensor, um motorzinho e duas luzes.",
    "Este é o SG90, o micro servo de quase todo kit inicial. Não é um motor que só gira. Você diz um ângulo, e ele vai até lá.",
    "Imagine dizer a uma porta: abra a {noventa|90} graus. Ela vai até lá e fica, mesmo se você empurrar um pouco.",
    "Tecnicamente: a cada {vinte|20} milissegundos, a placa envia um pulso curto no fio de sinal. O tamanho dele define o ângulo. Cerca de {um|1} milissegundo é uma ponta, {um e meio|1,5} é o meio, {dois|2} é a outra ponta.",
    "No total ele gira cerca de {cento e oitenta|180} graus. E é rápido: sozinho, ele pula {noventa|90} graus em menos de um quinto de segundo.",
    "Vamos ligar. O servo tem três fios. Marrom no terra, vermelho em {cinco|5} volts, e laranja, o sinal, no pino {seis|6}.",
    "Sensor de distância: alimentação em {cinco|5} volts e terra, trig no pino {nove|9}, echo no pino {dez|10}.",
    "E dois LEDs, cada um com resistor de {duzentos e vinte|220} ohms: verde no pino {quatro|4}, vermelho no {dois|2}.",
    "Primeiro, só o servo. Inclua a biblioteca Servo, crie um servo e faça o attach no pino {seis|6}.",
    "Depois write recebe um ângulo em graus: {zero|0}, {noventa|90}, {cento e oitenta|180}. Escrevemos {zero|0} antes do attach, para o primeiro sinal já dizer {zero|0}.",
    "Troque {noventa|90} por {quarenta e cinco|45}. Para onde o braço aponta? Pause e chute.",
    "No meio entre deitado e reto para cima. E com os números originais, o braço varre {zero|0}, {noventa|90}, {cento e oitenta|180}, e volta.",
    "Agora a cancela. A regra parece simples: se algo estiver a menos de {quinze|15} centímetros, abra.",
    "Mas imagine um carro parado em {quinze|15}. A leitura oscila: {catorze|14}, {quinze|15}, {dezesseis|16}. Com um só limite, o braço tremeria: abre, fecha, abre.",
    "Por isso usamos dois limites. Abra abaixo de {quinze|15}, mas feche só acima de {vinte|20}. Como uma porta automática: abre quando você chega perto, e não fecha enquanto você ainda está ali.",
    "No código, são duas constantes. E mais uma: depois que o carro sai, espere {dois|2} segundos antes de fechar.",
    "O braço deve mover-se como uma cancela real, sem estalar. Com millis, avançamos {um|1} grau a cada {dez|10} milissegundos; {noventa|90} graus levam cerca de {nove décimos de segundo|0,9 segundo}.",
    "Sem delay em lugar nenhum, o sensor segue medindo cerca de {quinze|15} vezes por segundo, mesmo com o braço em movimento.",
    "Vamos testar. O carro chega: luz vermelha, braço baixo.",
    "A menos de {quinze|15} centímetros: o braço sobe suave, e a luz fica verde.",
    "O carro passa. {Dois|2} segundos depois, o braço desce, e a luz volta a ser vermelha.",
    "Se a placa reiniciar, ou o servo tremer, confira a energia. Um servo pequeno pode puxar até {oitocentos|800} miliamperes ao se mover, e a porta U S B de um computador costuma dar uns {quinhentos|500}.",
    "A solução: dê ao servo uma fonte própria de {cinco|5} volts, e ligue o terra dessa fonte ao terra do Arduino.",
    "E se o servo rosnar, ele está empurrando algo. Isso puxa muita corrente, então dê espaço ao braço.",
    "Pause e diga com suas palavras: por que a cancela usa duas distâncias em vez de uma?",
    "Porque perto de um único limite a leitura oscila, e o braço tremeria. Uma folga entre abrir e fechar o mantém calmo.",
    "Agora você sabe mover um servo para qualquer ângulo, movê-lo suave com millis, e evitar tremores com dois limites.",
    "Na próxima, o sensor vai em cima do servo, e juntos viram um radar que desenha na sua tela.",
    "O código, a ligação e todos os links estão na descrição. O que você automatizaria com um servo? Conte nos comentários.",
]

ES = [
    "Un carrito llega a una barrera. Luz roja, brazo abajo.",
    "Luego el brazo sube solo, lento y suave, y la luz se pone verde.",
    "Hoy armamos esta barrera automática, con un sensor, un motorcito y dos luces.",
    "Este es el SG90, el micro servo de casi todo kit inicial. No es un motor que solo gira. Le dices un ángulo, y va hasta ahí.",
    "Imagina decirle a una puerta: ábrete a {noventa|90} grados. Va hasta ahí y se queda, aunque la empujes un poco.",
    "Técnicamente: cada {veinte|20} milisegundos, la placa envía un pulso corto por el cable de señal. Su duración define el ángulo. Cerca de {un|1} milisegundo es un extremo, {uno y medio|1,5} es el centro, {dos|2} es el otro extremo.",
    "En total gira unos {ciento ochenta|180} grados. Y es rápido: por sí solo, salta {noventa|90} grados en menos de un quinto de segundo.",
    "Conectemos. El servo tiene tres cables. Marrón a tierra, rojo a {cinco|5} voltios, y naranja, la señal, al pin {seis|6}.",
    "Sensor de distancia: alimentación a {cinco|5} voltios y tierra, trig al pin {nueve|9}, echo al pin {diez|10}.",
    "Y dos LEDs, cada uno con resistencia de {doscientos veinte|220} ohmios: verde al pin {cuatro|4}, rojo al {dos|2}.",
    "Primero, solo el servo. Incluye la biblioteca Servo, crea un servo y hazle attach al pin {seis|6}.",
    "Luego write recibe un ángulo en grados: {cero|0}, {noventa|90}, {ciento ochenta|180}. Escribimos {cero|0} antes de attach, para que la primera señal ya diga {cero|0}.",
    "Cambia {noventa|90} por {cuarenta y cinco|45}. ¿Hacia dónde apunta el brazo? Pausa y adivina.",
    "A medio camino entre plano y vertical. Con los números originales, el brazo recorre {cero|0}, {noventa|90}, {ciento ochenta|180}, y vuelve.",
    "Ahora la barrera. La regla parece simple: si algo está a menos de {quince|15} centímetros, abre.",
    "Pero imagina un carro detenido justo en {quince|15}. La lectura parpadea: {catorce|14}, {quince|15}, {dieciséis|16}. Con un solo límite, el brazo temblaría: abre, cierra, abre.",
    "Por eso usamos dos límites. Abre por debajo de {quince|15}, pero cierra solo por encima de {veinte|20}. Como una puerta automática: se abre al acercarte, y no se cierra mientras sigues ahí.",
    "En el código, son dos constantes. Y una más: cuando el carro se va, espera {dos|2} segundos antes de cerrar.",
    "El brazo debe moverse sin saltos, como una barrera real. Con millis, avanza {un|1} grado cada {diez|10} milisegundos; {noventa|90} grados toman unos {nueve décimos de segundo|0,9 segundos}.",
    "Sin delay en ningún lado, el sensor sigue midiendo unas {quince|15} veces por segundo, incluso con el brazo en movimiento.",
    "Probemos. El carro se acerca: luz roja, brazo abajo.",
    "A menos de {quince|15} centímetros: el brazo sube suave, y la luz se pone verde.",
    "El carro pasa. {Dos|2} segundos después, el brazo baja, y la luz vuelve a ser roja.",
    "Si tu placa se reinicia, o el servo tiembla, revisa la energía. Un servo pequeño puede gastar hasta {ochocientos|800} miliamperios al moverse, y un puerto U S B de computadora suele dar unos {quinientos|500}.",
    "La solución: dale al servo su propia fuente de {cinco|5} voltios, y une su tierra con la tierra del Arduino.",
    "Y si el servo gruñe, está empujando contra algo. Eso consume mucha corriente, así que dale espacio al brazo.",
    "Pausa y dilo con tus palabras: ¿por qué la barrera usa dos distancias en vez de una?",
    "Porque cerca de un solo límite la lectura parpadea, y el brazo temblaría. Un margen entre abrir y cerrar lo calma.",
    "Ahora sabes mover un servo a cualquier ángulo, moverlo suave con millis, y evitar temblores con dos límites.",
    "La próxima, el sensor va encima del servo, y juntos se vuelven un radar que dibuja en tu pantalla.",
    "El código, el cableado y los enlaces están en la descripción. ¿Qué automatizarías con un servo? Cuéntalo en los comentarios.",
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
