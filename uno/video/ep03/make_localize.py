"""DRAFT (not approved by the creator yet) - source of uno/video/ep03/localize.json and youtube.md.
Chapter times come from build/schedule.json (placeholders 0:00 if it does not exist).
Usage: python uno/video/ep03/make_localize.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).parent
SCRIPT = json.loads((ROOT / "script.json").read_text(encoding="utf-8"))

CHAPTERS_EN = ["The result"] + [s["chapter"] for s in SCRIPT["segments"] if "chapter" in s]
assert CHAPTERS_EN == [
    "The result", "Meet the servo", "Wiring", "Step 1: move the servo",
    "Step 2: the barrier logic", "The test", "Common mistakes", "What's next",
], CHAPTERS_EN

TAG = " | Arduino Made Simple #3"
EP1 = "https://youtu.be/ZmSU1taUJ4s"
PLAYLIST = "https://www.youtube.com/playlist?list=PLMbQZyGaNr3M"
REPO = "https://github.com/emjnbulut/pinbypinlab"
CODE = REPO + "/tree/main/uno/lessons/03-automatic-barrier"
EP2 = "https://youtu.be/MsL4QmWWp00"  # Episode 2, scheduled 15 Dec 2026


def chapter_times():
    sp = ROOT / "build" / "schedule.json"
    if not sp.exists():
        return None
    sch = json.loads(sp.read_text(encoding="utf-8"))["segments"]
    times = [0.0] + [sch[s["id"]]["start"] for s in SCRIPT["segments"] if "chapter" in s]
    return [f"{int(t) // 60}:{int(t) % 60:02d}" for t in times]  # floor, as in Ep1


TITLES = {
    "en": "I Built an Automatic Parking Barrier with Arduino (Servo + HC-SR04)",
    "tr": "Arduino ile Otomatik Park Bariyeri Yaptım (Servo + HC-SR04)",
    "hi": "Arduino से Automatic Parking Barrier बनाया (Servo + HC-SR04)",
    "pt": "Construí uma Cancela Automática com Arduino (Servo + HC-SR04)",
    "es": "Construí una Barrera Automática con Arduino (Servo + HC-SR04)",
    "de": "Ich habe eine automatische Schranke mit Arduino gebaut (Servo + HC-SR04)",
    "fr": "J'ai construit une barrière automatique avec Arduino (Servo + HC-SR04)",
    "ar": "صنعت حاجز موقف سيارات آليًا بـ Arduino (Servo + HC-SR04)",
    "id": "Aku Bikin Palang Parkir Otomatis dengan Arduino (Servo + HC-SR04)",
    "ja": "Arduinoで自動パーキング遮断機を作った（サーボ + HC-SR04）",
    "ru": "Я собрал автоматический шлагбаум на Arduino (Servo + HC-SR04)",
    "vi": "Mình làm thanh chắn bãi xe tự động bằng Arduino (Servo + HC-SR04)",
}

HOOKS = {
    "en": (
        "Build an automatic parking barrier with Arduino Uno: an HC-SR04 ultrasonic sensor spots the car, an SG90 servo lifts the arm smoothly, and two LEDs show red and green.\n"
        "Covers how a servo takes an angle (a pulse every 20 ms, 1 to 2 ms), wiring, the Servo library, write and attach, why two limits (open below 15 cm, close above 20 cm) stop the arm from twitching, smooth motion with millis instead of delay, and servo power (800 mA vs a 500 mA USB port)."
    ),
    "tr": (
        "Arduino Uno ile otomatik park bariyeri yapın: HC-SR04 ultrasonik sensör arabayı fark eder, SG90 servo kolu yumuşakça kaldırır, iki LED kırmızı ve yeşili gösterir.\n"
        "Bir servonun açıyı nasıl aldığı (20 ms'de bir darbe, 1 ile 2 ms), bağlantılar, Servo kütüphanesi, write ve attach, kolun seğirmesini önleyen iki sınır (15 cm altında aç, 20 cm üstünde kapat), delay yerine millis ile yumuşak hareket ve servo gücü (800 mA'e karşı 500 mA'lik USB portu) bu videoda."
    ),
    "hi": (
        "Arduino Uno से automatic parking barrier बनाएँ: HC-SR04 ultrasonic sensor कार को पहचानता है, SG90 servo arm को smooth उठाता है, और दो LEDs लाल और हरा दिखाती हैं।\n"
        "इसमें servo angle कैसे लेता है (हर 20 ms में एक pulse, 1 से 2 ms), wiring, Servo library, write और attach, दो limits (15 cm से नीचे खोलो, 20 cm से ऊपर बंद करो) arm को फड़कने से कैसे रोकती हैं, delay की जगह millis से smooth motion, और servo की power (800 mA बनाम 500 mA वाला USB port) शामिल हैं।"
    ),
    "pt": (
        "Monte uma cancela de estacionamento automática com Arduino Uno: um sensor ultrassônico HC-SR04 detecta o carro, um servo SG90 levanta o braço com suavidade, e dois LEDs mostram vermelho e verde.\n"
        "Inclui como o servo recebe um ângulo (um pulso a cada 20 ms, de 1 a 2 ms), ligação, a biblioteca Servo, write e attach, por que dois limites (abrir abaixo de 15 cm, fechar acima de 20 cm) evitam que o braço trema, movimento suave com millis em vez de delay, e a alimentação do servo (800 mA contra uma porta USB de 500 mA)."
    ),
    "es": (
        "Arma una barrera de estacionamiento automática con Arduino Uno: un sensor ultrasónico HC-SR04 detecta el carro, un servo SG90 levanta el brazo con suavidad, y dos LEDs muestran rojo y verde.\n"
        "Incluye cómo el servo recibe un ángulo (un pulso cada 20 ms, de 1 a 2 ms), cableado, la biblioteca Servo, write y attach, por qué dos límites (abrir por debajo de 15 cm, cerrar por encima de 20 cm) evitan que el brazo tiemble, movimiento suave con millis en vez de delay, y la alimentación del servo (800 mA frente a un puerto USB de 500 mA)."
    ),
    "de": (
        "Baue eine automatische Parkschranke mit dem Arduino Uno: Ein HC-SR04-Ultraschallsensor erkennt das Auto, ein SG90-Servo hebt den Arm sanft, und zwei LEDs zeigen Rot und Grün.\n"
        "Mit dabei: wie ein Servo einen Winkel bekommt (alle 20 ms ein Impuls, 1 bis 2 ms), Verdrahtung, die Servo-Bibliothek, write und attach, warum zwei Grenzen (unter 15 cm öffnen, über 20 cm schließen) den Arm am Zucken hindern, sanfte Bewegung mit millis statt delay und die Stromversorgung des Servos (800 mA gegen einen USB-Port mit 500 mA)."
    ),
    "fr": (
        "Construisez une barrière de parking automatique avec l'Arduino Uno : un capteur à ultrasons HC-SR04 repère la voiture, un servo SG90 lève le bras en douceur, et deux LEDs affichent rouge et vert.\n"
        "Avec comment un servo reçoit un angle (une impulsion toutes les 20 ms, de 1 à 2 ms), le câblage, la bibliothèque Servo, write et attach, pourquoi deux limites (ouvrir sous 15 cm, fermer au-dessus de 20 cm) empêchent le bras de trembler, un mouvement fluide avec millis plutôt que delay, et l'alimentation du servo (800 mA contre un port USB de 500 mA)."
    ),
    "ar": (
        "اصنع حاجز موقف سيارات آليًا بلوحة Arduino Uno: يكتشف الحساس فوق الصوتي HC-SR04 السيارة، ويرفع سيرفو SG90 الذراع بسلاسة، ويعرض LED اثنان اللونين الأحمر والأخضر.\n"
        "يشرح الفيديو كيف يستقبل السيرفو الزاوية (نبضة كل 20 ms، من 1 إلى 2 ms)، والتوصيل، ومكتبة Servo، وwrite وattach، ولماذا يمنع حدّان (الفتح تحت 15 سم، والإغلاق فوق 20 سم) اهتزاز الذراع، والحركة السلسة باستخدام millis بدل delay، وتغذية السيرفو (800 mA مقابل منفذ USB بقدرة 500 mA)."
    ),
    "id": (
        "Bikin palang parkir otomatis dengan Arduino Uno: sensor ultrasonik HC-SR04 mendeteksi mobil, servo SG90 mengangkat lengan dengan mulus, dan dua LED menampilkan merah dan hijau.\n"
        "Membahas cara servo menerima sudut (satu pulsa tiap 20 ms, 1 sampai 2 ms), wiring, library Servo, write dan attach, kenapa dua batas (buka di bawah 15 cm, tutup di atas 20 cm) mencegah lengan berkedut, gerakan mulus dengan millis alih-alih delay, dan daya servo (800 mA dibanding port USB 500 mA)."
    ),
    "ja": (
        "Arduino Unoで自動パーキング遮断機を作ります：超音波センサーHC-SR04が車を見つけ、SG90サーボがアームをなめらかに持ち上げ、2つのLEDが赤と緑を示します。\n"
        "サーボが角度を受け取る仕組み（20msごとに1パルス、1〜2ms）、配線、Servoライブラリ、writeとattach、アームのぴくつきを防ぐ2つの限界（15cm未満で開き、20cm超で閉じる）、delayの代わりにmillisでなめらかに動かす方法、サーボの電源（800mAとUSBポートの500mA）も解説します。"
    ),
    "ru": (
        "Соберите автоматический шлагбаум на Arduino Uno: ультразвуковой датчик HC-SR04 замечает машину, сервопривод SG90 плавно поднимает стрелу, а два светодиода показывают красный и зелёный.\n"
        "Внутри: как сервопривод получает угол (импульс каждые 20 мс, от 1 до 2 мс), подключение, библиотека Servo, write и attach, почему две границы (открыть ближе 15 см, закрыть дальше 20 см) не дают стреле дёргаться, плавное движение через millis вместо delay и питание сервопривода (800 мА против 500 мА USB-порта)."
    ),
    "vi": (
        "Làm thanh chắn bãi xe tự động bằng Arduino Uno: cảm biến siêu âm HC-SR04 phát hiện xe, servo SG90 nâng cần mượt mà, và hai đèn LED hiển thị đỏ và xanh.\n"
        "Bao gồm cách servo nhận góc (một xung mỗi 20 ms, từ 1 đến 2 ms), đấu dây, thư viện Servo, write và attach, vì sao hai ngưỡng (mở dưới 15 cm, đóng trên 20 cm) giúp cần không bị giật, chuyển động mượt bằng millis thay vì delay, và nguồn cho servo (800 mA so với cổng USB 500 mA)."
    ),
}


def links(lang, labels):
    ep1, ep2, pl, code = labels
    return (
        f"{ep1}: {EP1}\n"
        f"{ep2}: {EP2}\n"
        f"{pl}: {PLAYLIST}\n"
        f"{code}: {CODE}\n"
        f"GitHub: {REPO}"
    )


LABELS = {
    "en": ("Episode 1 (Arduino Uno setup)", "Episode 2 (parking sensor)", "Arduino Made Simple playlist", "Code and wiring"),
    "tr": ("Bölüm 1 (Arduino Uno kurulumu)", "Bölüm 2 (park sensörü)", "Arduino Made Simple oynatma listesi", "Kodlar ve bağlantı şeması"),
    "hi": ("Episode 1 (Arduino Uno setup)", "Episode 2 (parking sensor)", "Arduino Made Simple playlist", "Code और wiring"),
    "pt": ("Episódio 1 (configuração do Arduino Uno)", "Episódio 2 (sensor de estacionamento)", "Playlist Arduino Made Simple", "Código e ligação"),
    "es": ("Episodio 1 (configuración del Arduino Uno)", "Episodio 2 (sensor de estacionamiento)", "Lista Arduino Made Simple", "Código y cableado"),
    "de": ("Folge 1 (Arduino-Uno-Einrichtung)", "Folge 2 (Parksensor)", "Arduino-Made-Simple-Playlist", "Code und Verdrahtung"),
    "fr": ("Épisode 1 (installation de l'Arduino Uno)", "Épisode 2 (radar de recul)", "Playlist Arduino Made Simple", "Code et câblage"),
    "ar": ("الحلقة 1 (إعداد Arduino Uno)", "الحلقة 2 (حساس ركن السيارة)", "قائمة تشغيل Arduino Made Simple", "الكود والتوصيل"),
    "id": ("Episode 1 (setup Arduino Uno)", "Episode 2 (sensor parkir)", "Playlist Arduino Made Simple", "Kode dan wiring"),
    "ja": ("第1回（Arduino Unoのセットアップ）", "第2回（パーキングセンサー）", "Arduino Made Simpleのプレイリスト", "コードと配線"),
    "ru": ("Выпуск 1 (настройка Arduino Uno)", "Выпуск 2 (парктроник)", "Плейлист Arduino Made Simple", "Код и схема подключения"),
    "vi": ("Tập 1 (cài đặt Arduino Uno)", "Tập 2 (cảm biến đỗ xe)", "Danh sách phát Arduino Made Simple", "Mã nguồn và sơ đồ đấu dây"),
}
LINKS = {lg: links(lg, LABELS[lg]) for lg in LABELS}

CHAPTER_HEADER = {
    "en": "Chapters (DRAFT - times to be filled after the edit):",
    "tr": "Bölümler (TASLAK - süreler kurgudan sonra eklenecek):",
    "hi": "अध्याय (DRAFT - समय edit के बाद भरे जाएँगे):",
    "pt": "Capítulos (RASCUNHO - tempos serão preenchidos após a edição):",
    "es": "Capítulos (BORRADOR - los tiempos se llenarán tras la edición):",
    "de": "Kapitel (ENTWURF - Zeiten werden nach dem Schnitt ergänzt):",
    "fr": "Chapitres (BROUILLON - minutage à remplir après le montage) :",
    "ar": "الفصول (مسودة - ستُضاف الأوقات بعد المونتاج):",
    "id": "Bab (DRAF - waktu akan diisi setelah proses edit):",
    "ja": "チャプター（下書き - 編集後に時刻を記入）：",
    "ru": "Главы (ЧЕРНОВИК - таймкоды будут добавлены после монтажа):",
    "vi": "Các chương (BẢN NHÁP - thời gian sẽ được điền sau khi dựng xong):",
}

CHAPTER_NAMES = {
    "en": CHAPTERS_EN,
    "tr": ["Sonuç", "Servo ile tanışın", "Bağlantılar", "Adım 1: servoyu hareket ettir", "Adım 2: bariyer mantığı", "Test", "Sık yapılan hatalar", "Sırada ne var"],
    "hi": ["नतीजा", "Servo से मिलिए", "Wiring", "Step 1: servo चलाएँ", "Step 2: barrier का logic", "Test", "आम गलतियाँ", "आगे क्या है"],
    "pt": ["O resultado", "Conheça o servo", "Ligação", "Passo 1: mover o servo", "Passo 2: a lógica da cancela", "O teste", "Erros comuns", "O que vem a seguir"],
    "es": ["El resultado", "Conoce el servo", "Cableado", "Paso 1: mover el servo", "Paso 2: la lógica de la barrera", "La prueba", "Errores comunes", "Qué sigue"],
    "de": ["Das Ergebnis", "Lerne den Servo kennen", "Verdrahtung", "Schritt 1: den Servo bewegen", "Schritt 2: die Schrankenlogik", "Der Test", "Häufige Fehler", "Wie es weitergeht"],
    "fr": ["Le résultat", "Faites connaissance avec le servo", "Câblage", "Étape 1 : bouger le servo", "Étape 2 : la logique de la barrière", "Le test", "Erreurs courantes", "La suite"],
    "ar": ["النتيجة", "تعرّف على السيرفو", "التوصيل", "الخطوة 1: تحريك السيرفو", "الخطوة 2: منطق الحاجز", "الاختبار", "أخطاء شائعة", "ماذا بعد"],
    "id": ["Hasilnya", "Kenalan dengan servo", "Wiring", "Langkah 1: gerakkan servo", "Langkah 2: logika palang", "Pengujian", "Kesalahan umum", "Selanjutnya"],
    "ja": ["完成イメージ", "サーボとは", "配線", "ステップ1：サーボを動かす", "ステップ2：遮断機のロジック", "テスト", "よくある間違い", "次回予告"],
    "ru": ["Результат", "Знакомство с сервоприводом", "Подключение", "Шаг 1: двигаем сервопривод", "Шаг 2: логика шлагбаума", "Проверка", "Частые ошибки", "Что дальше"],
    "vi": ["Kết quả", "Làm quen với servo", "Đấu dây", "Bước 1: điều khiển servo", "Bước 2: logic thanh chắn", "Chạy thử", "Lỗi thường gặp", "Tiếp theo là gì"],
}

CREDIT = (
    "Narration: Chatterbox TTS (Resemble AI, MIT), with the creator's own voice. "
    "Accent references: LibriVox (public domain) and Google FLEURS (CC BY 4.0). "
    "https://creativecommons.org/licenses/by/4.0/\n"
    "Music: Intergalactic (YouTube Audio Library, no attribution needed)."
)

HASHTAGS = "#Arduino #ArduinoUno #Servo #SG90 #Electronics"

TAGS = (
    "Arduino servo, SG90 servo Arduino, Arduino automatic barrier, Arduino parking barrier, Arduino Made Simple, "
    "HC-SR04 Arduino, Arduino ultrasonic sensor, Arduino Servo library, Arduino millis vs delay, "
    "Arduino Uno project, Arduino tutorial for beginners, servo motor tutorial, Arduino servo power supply, "
    "Arduino hysteresis, learn Arduino, Arduino beginner project, Arduino starter kit"
)
assert 15 <= len(TAGS.split(", ")) <= 25 and len(TAGS) <= 500

LANGS = "en tr hi pt es de fr ar id ja ru vi".split()
assert set(TITLES) == set(HOOKS) == set(LINKS) == set(CHAPTER_HEADER) == set(CHAPTER_NAMES) == set(LANGS)

if __name__ == "__main__":
    loc = {}
    times = chapter_times()
    for lang in LANGS:
        title = TITLES[lang] + TAG
        names = CHAPTER_NAMES[lang]
        assert len(names) == len(CHAPTERS_EN), (lang, len(names))
        assert len(title) <= 100, (lang, len(title), title)
        if times:
            header = CHAPTER_HEADER[lang].split("(")[0].split("（")[0].rstrip() + ":"
            ts = times
        else:
            header, ts = CHAPTER_HEADER[lang], ["0:00"] * len(names)
        block = header + "\n" + "\n".join(f"{t} {n}" for t, n in zip(ts, names))
        loc[lang] = {"title": title, "description": f"{HOOKS[lang]}\n\n{LINKS[lang]}\n\n{block}\n\n{CREDIT}\n\n{HASHTAGS}"}
    (ROOT / "localize.json").write_text(json.dumps(loc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    md = (
        f"# Episode 3 - {loc['en']['title']}\n\n"
        "> DRAFT - not approved by the creator yet. Music: Intergalactic (YouTube Audio Library, no attribution needed).\n\n"
        "Original language: English. Category: Education.\n\n"
        f"## English\n\n{loc['en']['title']}\n\n{loc['en']['description']}\n\n"
        f"## Turkish\n\n{loc['tr']['title']}\n\n{loc['tr']['description']}\n\n"
        f"## Tags\n\n{TAGS}\n\n"
        "## Upload checklist\n\n"
        "- Final EN video, 4 separate dub tracks (tr, hi, pt, es), 12 subtitle languages.\n"
        "- Studio: add the Episode 2 link (replace EP2_URL) once Ep2 is published; thumbnail A/B (A vs B), playlist Arduino Made Simple, not for kids, paid/AI = No, Education, English.\n"
        "- After upload: python tools/publish.py uno/video/ep03 <VIDEO_ID> (12 subs + titles/descriptions).\n"
    )
    (ROOT / "youtube.md").write_text(md, encoding="utf-8")
    print("ep03 metadata:", len(loc), "languages; chapters:", "real times" if times else "0:00 placeholders")
    print("title lengths:", {k: len(v["title"]) for k, v in loc.items()})
