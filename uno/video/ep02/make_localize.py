"""DRAFT (not approved by the creator yet) - source of uno/video/ep02/localize.json and youtube.md.
Chapter times come from build/schedule.json (placeholders 0:00 if it does not exist).
Usage: python uno/video/ep02/make_localize.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).parent
SCRIPT = json.loads((ROOT / "script.json").read_text(encoding="utf-8"))

CHAPTERS_EN = ["The result"] + [s["chapter"] for s in SCRIPT["segments"] if "chapter" in s]
assert CHAPTERS_EN == [
    "The result", "How it measures distance", "Wiring", "Step 1: read the distance",
    "Lights and beeps", "The test", "Common mistakes", "What's next",
], CHAPTERS_EN

TAG = " | Arduino Made Simple #2"
EP1 = "https://youtu.be/ZmSU1taUJ4s"
PLAYLIST = "https://www.youtube.com/playlist?list=PLMbQZyGaNr3M"
REPO = "https://github.com/emjnbulut/pinbypinlab"
CODE = REPO + "/tree/main/uno/lessons/02-parking-sensor"


def chapter_times():
    sp = ROOT / "build" / "schedule.json"
    if not sp.exists():
        return None
    sch = json.loads(sp.read_text(encoding="utf-8"))["segments"]
    times = [0.0] + [sch[s["id"]]["start"] for s in SCRIPT["segments"] if "chapter" in s]
    return [f"{int(t) // 60}:{int(t) % 60:02d}" for t in times]  # floor, as in Ep1


TITLES = {
    "en": "I Built a Car Parking Sensor with Arduino (HC-SR04)",
    "tr": "Arduino ile Araba Park Sensörü Yaptım (HC-SR04)",
    "hi": "Arduino से Car Parking Sensor बनाया (HC-SR04)",
    "pt": "Construí um Sensor de Estacionamento com Arduino (HC-SR04)",
    "es": "Construí un Sensor de Estacionamiento con Arduino (HC-SR04)",
    "de": "Ich habe einen Parksensor mit Arduino gebaut (HC-SR04)",
    "fr": "J'ai construit un radar de recul avec Arduino (HC-SR04)",
    "ar": "صنعت حساس ركن السيارة بـ Arduino (HC-SR04)",
    "id": "Aku Bikin Sensor Parkir Mobil dengan Arduino (HC-SR04)",
    "ja": "Arduinoでパーキングセンサーを作った（HC-SR04）",
    "ru": "Я собрал парктроник на Arduino (HC-SR04)",
    "vi": "Mình làm cảm biến đỗ xe bằng Arduino (HC-SR04)",
}

HOOKS = {
    "en": (
        "Build a car parking sensor with Arduino Uno: an HC-SR04 ultrasonic sensor measures distance, a passive buzzer beeps faster as the car gets closer, and three LEDs show green, yellow and red zones.\n"
        "Covers how ultrasonic echo timing works (40 kHz, 8 pulses, divide by 58), wiring, pulseIn, map, tone and noTone, and why millis beats delay for beep rhythm."
    ),
    "tr": (
        "Arduino Uno ile araba park sensörü yapın: HC-SR04 ultrasonik sensör mesafeyi ölçer, pasif buzzer yaklaştıkça daha hızlı biper, üç LED yeşil, sarı ve kırmızı bölgeleri gösterir.\n"
        "Ultrasonik yankı süresinin nasıl çalıştığı (40 kHz, 8 darbe, 58'e bölme), bağlantılar, pulseIn, map, tone ve noTone, ve bip ritmi için millis'in neden delay'den iyi olduğu bu videoda."
    ),
    "hi": (
        "Arduino Uno से car parking sensor बनाएँ: HC-SR04 ultrasonic sensor दूरी नापता है, passive buzzer पास आने पर तेज़ बीप करता है, और तीन LEDs हरा, पीला और लाल zone दिखाती हैं।\n"
        "इसमें ultrasonic echo timing कैसे काम करती है (40 kHz, 8 pulses, 58 से भाग), wiring, pulseIn, map, tone और noTone, और बीप की लय के लिए millis, delay से बेहतर क्यों है, शामिल हैं।"
    ),
    "pt": (
        "Monte um sensor de estacionamento com Arduino Uno: um sensor ultrassônico HC-SR04 mede a distância, um buzzer passivo apita mais rápido conforme o carro se aproxima, e três LEDs mostram as zonas verde, amarela e vermelha.\n"
        "Inclui como funciona o tempo do eco ultrassônico (40 kHz, 8 pulsos, divisão por 58), ligação, pulseIn, map, tone e noTone, e por que millis é melhor que delay no ritmo dos bipes."
    ),
    "es": (
        "Arma un sensor de estacionamiento con Arduino Uno: un sensor ultrasónico HC-SR04 mide la distancia, un buzzer pasivo pita más rápido al acercarse el carro, y tres LEDs muestran las zonas verde, amarilla y roja.\n"
        "Incluye cómo funciona el tiempo del eco ultrasónico (40 kHz, 8 pulsos, dividir entre 58), cableado, pulseIn, map, tone y noTone, y por qué millis es mejor que delay para el ritmo de los pitidos."
    ),
    "de": (
        "Baue einen Parksensor mit dem Arduino Uno: Ein HC-SR04-Ultraschallsensor misst die Entfernung, ein passiver Buzzer piept schneller, je näher das Auto kommt, und drei LEDs zeigen grüne, gelbe und rote Zonen.\n"
        "Mit der Funktionsweise der Ultraschall-Echozeit (40 kHz, 8 Impulse, durch 58 teilen), Verdrahtung, pulseIn, map, tone und noTone und warum millis für den Piepton-Rhythmus besser ist als delay."
    ),
    "fr": (
        "Construisez un radar de recul avec l'Arduino Uno : un capteur à ultrasons HC-SR04 mesure la distance, un buzzer passif bipe plus vite à mesure que la voiture approche, et trois LEDs affichent les zones verte, jaune et rouge.\n"
        "Avec le fonctionnement du temps d'écho ultrasonore (40 kHz, 8 impulsions, division par 58), le câblage, pulseIn, map, tone et noTone, et pourquoi millis vaut mieux que delay pour le rythme des bips."
    ),
    "ar": (
        "اصنع حساس ركن سيارة بلوحة Arduino Uno: يقيس الحساس فوق الصوتي HC-SR04 المسافة، ويصدر البازر السلبي صفّارات أسرع كلما اقتربت السيارة، وتعرض ثلاثة LED المناطق الخضراء والصفراء والحمراء.\n"
        "يشرح الفيديو كيف يعمل قياس زمن الصدى فوق الصوتي (40 كيلوهرتز، 8 نبضات، القسمة على 58)، والتوصيل، وpulseIn وmap وtone وnoTone، ولماذا يتفوق millis على delay في إيقاع الصفّارات."
    ),
    "id": (
        "Bikin sensor parkir mobil dengan Arduino Uno: sensor ultrasonik HC-SR04 mengukur jarak, buzzer pasif berbunyi makin cepat saat mobil mendekat, dan tiga LED menampilkan zona hijau, kuning, dan merah.\n"
        "Membahas cara kerja waktu gema ultrasonik (40 kHz, 8 pulsa, dibagi 58), wiring, pulseIn, map, tone dan noTone, serta kenapa millis lebih baik daripada delay untuk irama bip."
    ),
    "ja": (
        "Arduino Unoでパーキングセンサーを作ります：超音波センサーHC-SR04が距離を測り、パッシブブザーは近づくほど速く鳴り、3つのLEDが緑・黄・赤のゾーンを示します。\n"
        "超音波のこだま時間の仕組み（40kHz、8パルス、58で割る）、配線、pulseIn、map、toneとnoTone、そしてビープのリズムにdelayよりmillisが向いている理由も解説します。"
    ),
    "ru": (
        "Соберите парктроник на Arduino Uno: ультразвуковой датчик HC-SR04 измеряет расстояние, пассивный зуммер пищит чаще по мере приближения машины, а три светодиода показывают зелёную, жёлтую и красную зоны.\n"
        "Внутри: как работает время эха ультразвука (40 кГц, 8 импульсов, деление на 58), подключение, pulseIn, map, tone и noTone, и почему millis лучше delay для ритма сигналов."
    ),
    "vi": (
        "Làm cảm biến đỗ xe bằng Arduino Uno: cảm biến siêu âm HC-SR04 đo khoảng cách, buzzer thụ động bíp nhanh hơn khi xe lại gần, và ba đèn LED hiển thị vùng xanh, vàng và đỏ.\n"
        "Bao gồm cách đo thời gian tiếng vang siêu âm (40 kHz, 8 xung, chia cho 58), đấu dây, pulseIn, map, tone và noTone, và vì sao millis tốt hơn delay cho nhịp bíp."
    ),
}


def links(lang, labels):
    ep1, pl, code = labels
    return (
        f"{ep1}: {EP1}\n"
        f"{pl}: {PLAYLIST}\n"
        f"{code}: {CODE}\n"
        f"GitHub: {REPO}"
    )


LABELS = {
    "en": ("Episode 1 (Arduino Uno setup)", "Arduino Made Simple playlist", "Code and wiring"),
    "tr": ("Bölüm 1 (Arduino Uno kurulumu)", "Arduino Made Simple oynatma listesi", "Kodlar ve bağlantı şeması"),
    "hi": ("Episode 1 (Arduino Uno setup)", "Arduino Made Simple playlist", "Code और wiring"),
    "pt": ("Episódio 1 (configuração do Arduino Uno)", "Playlist Arduino Made Simple", "Código e ligação"),
    "es": ("Episodio 1 (configuración del Arduino Uno)", "Lista Arduino Made Simple", "Código y cableado"),
    "de": ("Folge 1 (Arduino-Uno-Einrichtung)", "Arduino-Made-Simple-Playlist", "Code und Verdrahtung"),
    "fr": ("Épisode 1 (installation de l'Arduino Uno)", "Playlist Arduino Made Simple", "Code et câblage"),
    "ar": ("الحلقة 1 (إعداد Arduino Uno)", "قائمة تشغيل Arduino Made Simple", "الكود والتوصيل"),
    "id": ("Episode 1 (setup Arduino Uno)", "Playlist Arduino Made Simple", "Kode dan wiring"),
    "ja": ("第1回（Arduino Unoのセットアップ）", "Arduino Made Simpleのプレイリスト", "コードと配線"),
    "ru": ("Выпуск 1 (настройка Arduino Uno)", "Плейлист Arduino Made Simple", "Код и схема подключения"),
    "vi": ("Tập 1 (cài đặt Arduino Uno)", "Danh sách phát Arduino Made Simple", "Mã nguồn và sơ đồ đấu dây"),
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
    "tr": ["Sonuç", "Mesafeyi nasıl ölçer", "Bağlantılar", "Adım 1: mesafeyi oku", "Işıklar ve biperler", "Test", "Sık yapılan hatalar", "Sırada ne var"],
    "hi": ["नतीजा", "ये दूरी कैसे नापता है", "Wiring", "Step 1: दूरी पढ़ें", "Lights और बीप", "Test", "आम गलतियाँ", "आगे क्या है"],
    "pt": ["O resultado", "Como ele mede a distância", "Ligação", "Passo 1: ler a distância", "Luzes e bipes", "O teste", "Erros comuns", "O que vem a seguir"],
    "es": ["El resultado", "Cómo mide la distancia", "Cableado", "Paso 1: leer la distancia", "Luces y pitidos", "La prueba", "Errores comunes", "Qué sigue"],
    "de": ["Das Ergebnis", "Wie er die Entfernung misst", "Verdrahtung", "Schritt 1: Entfernung lesen", "Lichter und Pieptöne", "Der Test", "Häufige Fehler", "Wie es weitergeht"],
    "fr": ["Le résultat", "Comment il mesure la distance", "Câblage", "Étape 1 : lire la distance", "Lumières et bips", "Le test", "Erreurs courantes", "La suite"],
    "ar": ["النتيجة", "كيف يقيس المسافة", "التوصيل", "الخطوة 1: قراءة المسافة", "الأضواء والصفّارات", "الاختبار", "أخطاء شائعة", "ماذا بعد"],
    "id": ["Hasilnya", "Cara mengukur jarak", "Wiring", "Langkah 1: baca jarak", "Lampu dan bip", "Pengujian", "Kesalahan umum", "Selanjutnya"],
    "ja": ["完成イメージ", "距離を測る仕組み", "配線", "ステップ1：距離を読む", "ライトとビープ音", "テスト", "よくある間違い", "次回予告"],
    "ru": ["Результат", "Как он измеряет расстояние", "Подключение", "Шаг 1: читаем расстояние", "Свет и сигналы", "Проверка", "Частые ошибки", "Что дальше"],
    "vi": ["Kết quả", "Cách đo khoảng cách", "Đấu dây", "Bước 1: đọc khoảng cách", "Đèn và tiếng bíp", "Chạy thử", "Lỗi thường gặp", "Tiếp theo là gì"],
}

CREDIT = (
    "Narration: Chatterbox TTS (Resemble AI, MIT), with the creator's own voice. "
    "Accent references: LibriVox (public domain) and Google FLEURS (CC BY 4.0). "
    "https://creativecommons.org/licenses/by/4.0/\n"
    "Music: Intergalactic (YouTube Audio Library, no attribution needed)."
)

HASHTAGS = "#Arduino #ArduinoUno #HCSR04 #Electronics #ParkingSensor"

TAGS = (
    "Arduino parking sensor, HC-SR04 Arduino, Arduino ultrasonic sensor, Arduino Made Simple, "
    "Arduino distance sensor, Arduino buzzer tone, Arduino pulseIn, Arduino millis vs delay, "
    "Arduino Uno project, Arduino tutorial for beginners, car parking sensor DIY, Arduino LED traffic light, "
    "Arduino passive buzzer, learn Arduino, Arduino beginner project, Arduino starter kit"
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
        f"# Episode 2 - {loc['en']['title']}\n\n"
        "> DRAFT - not approved by the creator yet. Music: Intergalactic (YouTube Audio Library, no attribution needed).\n\n"
        "Original language: English. Category: Education.\n\n"
        f"## English\n\n{loc['en']['title']}\n\n{loc['en']['description']}\n\n"
        f"## Turkish\n\n{loc['tr']['title']}\n\n{loc['tr']['description']}\n\n"
        f"## Tags\n\n{TAGS}\n\n"
        "## Upload checklist\n\n"
        "- Final EN video, 4 separate dub tracks (tr, hi, pt, es), 12 subtitle languages.\n"
        "- Studio: thumbnail A/B (A vs B), playlist Arduino Made Simple, not for kids, paid/AI = No, Education, English.\n"
        "- After upload: python tools/publish.py uno/video/ep02 <VIDEO_ID> (12 subs + titles/descriptions).\n"
    )
    (ROOT / "youtube.md").write_text(md, encoding="utf-8")
    print("ep02 metadata:", len(loc), "languages; chapters:", "real times" if times else "0:00 placeholders")
    print("title lengths:", {k: len(v["title"]) for k, v in loc.items()})
