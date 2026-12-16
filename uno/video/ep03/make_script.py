"""Source of uno/video/ep03/script.json (and dub/tr.json). Usage: python uno/video/ep03/make_script.py

DRAFT v1 (8 Dec 2026, NOT reviewed by the creator).
Arduino Made Simple #3 - "I Built an Automatic Parking Barrier with Arduino (Servo + HC-SR04)".
Facts: uno/research/SOURCES_EP3.md (SG90 datasheet + TowerPro page, Arduino Servo library api.md/readme.md/Servo.h,
Arduino servo-motors guide, Arduino power pins page) + SOURCES_EP2.md for the HC-SR04.
Sketches: uno/lessons/03-automatic-barrier (Step1ServoSweep, Barrier) - all PASS in uno/sim.
Wiring (sketch constants): SG90 brown GND, red 5V, orange signal pin 6; HC-SR04 trig 9, echo 10 (digital only, so the
Servo library's Timer 1 is no problem); LEDs via 220 ohm: green 4, red 2.
Barrier logic (Barrier.ino): open below 15 cm, close only above 20 cm (hysteresis) and 2 s after the object left;
servo ramps 1 degree every 10 ms with millis (90 degrees ~0.9 s); ~15 measurements per second.
Not said (SOURCES_EP3 'unverified' / 'do not say'): no promise that USB 5 V is always enough, no idle-current numbers,
no claim that read() reports the real angle, no "servo only works on PWM pins".
Same rules as ep01/ep02: result first, no dead time before 0:30, max 2 new ideas (servo angle + two-limit rule),
everyday example -> objective meaning -> limit, PRIMM prediction, common mistakes, explain in own words.
Standalone episode: no "last episode" recall; the parking-sensor episode is linked in the description.
"""
import json
from pathlib import Path

S = []


def s(id, vis, text, tr, dub=None, sub=None, **kw):
    d = {"id": id, "vis": vis, "text": text}
    if sub:
        d["sub"] = sub
    d["tr"] = tr
    d["dub"] = dub or tr
    d.update(kw)
    S.append(d)


# ---- cold open (result first)
s("s01", "b3d:cold_car", "A toy car drives up to a barrier. The light is red, and the arm is down.",
  "Oyuncak bir araba bir bariyere yaklaşıyor. Işık kırmızı, kol kapalı.", music="results", scene="cold")
s("s02", "b3d:cold_open", "Then the arm lifts by itself, slowly and smoothly, and the light turns green.",
  "Sonra kol kendiliğinden kalkıyor, yavaşça ve yumuşakça. Işık da yeşile dönüyor.", music="results", scene="cold")
s("s03", "b3d:cold_title", "Today we build this automatic barrier, with one sensor, one small motor and two lights.",
  "Bugün bu otomatik bariyeri yapıyoruz: bir sensör, küçük bir motor ve iki ışıkla.", music="results", scene="cold")

# ---- chapter: meet the servo
s("s04", "b3d:servo_intro", "This is the SG90, the micro servo from almost every starter kit. It's not a motor that "
  "just spins. You tell it an angle, and it goes there.",
  "Bu SG90, neredeyse her başlangıç setinde olan mikro servo. Sadece dönüp duran bir motor değil. Ona bir açı "
  "söylersiniz, o da o açıya gider.",
  "Bu Es Ge doksan, neredeyse her başlangıç setinde olan mikro servo. Sadece dönüp duran bir motor değil. Ona bir açı "
  "söylersiniz, o da o açıya gider.", chapter="Meet the servo")
s("s05", "b3d:servo_door", "Think of telling a door: open to ninety degrees. It swings there and holds, even if you "
  "push it a little.",
  "Bir kapıya şöyle dediğinizi düşünün: doksan dereceye açıl. Kapı oraya gelir ve orada durur; biraz itseniz bile.")
s("s06", "b3d:servo_pulse", "Technically: every twenty milliseconds, the board sends a short pulse on the signal "
  "wire. Its length sets the angle. About one millisecond is one end, one and a half is the middle, two is the other "
  "end.",
  "Teknik olarak: kart her yirmi milisaniyede bir, sinyal kablosundan kısa bir darbe gönderir. Açıyı bu darbenin "
  "uzunluğu belirler. Yaklaşık bir milisaniye bir uç, bir buçuk orta, iki ise diğer uçtur.")
s("s07", "mc:range", "In total it turns about one hundred eighty degrees. And it's fast: on its own, it snaps ninety "
  "degrees in less than a fifth of a second.",
  "Toplamda yaklaşık yüz seksen derece döner. Üstelik hızlıdır: kendi haline bırakırsanız, doksan dereceyi saniyenin "
  "beşte birinden kısa sürede atlar.")

# ---- chapter: wiring
s("s08", "b3d:wire_servo", "Let's wire it. The servo has three wires. The brown wire goes to ground, red to five volts, and "
  "orange, the signal, to pin six.",
  "Hadi bağlayalım. Servonun üç kablosu var. Kahverengi toprağa, kırmızı beş volta, turuncu yani sinyal ise altı "
  "numaralı pine.", chapter="Wiring", pad=0.11)  # 15 Dec: seed-4 retake is 0.11 s shorter; pad keeps later timings
s("s09", "b3d:wire_hc", "The distance sensor: its power pins go to five volts and ground, trig to pin nine, and echo "
  "to pin ten.",
  "Mesafe sensörü: güç pinleri beş volta ve toprağa, trig dokuz numaralı pine, echo ise on numaralı pine.",
  "Mesafe sensörü: güç pinleri beş volta ve toprağa, trig dokuz numaralı pine, eko ise on numaralı pine.")
s("s10", "b3d:wire_leds", "And two LEDs, each through a two hundred twenty ohm resistor: green on pin four, red on "
  "pin two.",
  "Ve iki LED, her biri iki yüz yirmi ohmluk bir dirençle: yeşil dört numaralı pine, kırmızı iki numaralı pine.")

# ---- chapter: step 1
s("s11", "ide:step1_code", "First, just the servo. Include the Servo library, create a servo, and attach it to pin "
  "six.",
  "Önce sadece servo. Servo kütüphanesini ekleyin, bir servo oluşturun ve onu altı numaralı pine bağlayın.",
  chapter="Step 1: move the servo")
s("s12", "ide:step1_write", "Then write takes an angle in degrees: zero, ninety, one hundred eighty. We write zero "
  "before attach, so the very first signal already says zero.",
  "Sonra write, derece cinsinden bir açı alır: sıfır, doksan, yüz seksen. attach'ten önce sıfır yazıyoruz; böylece "
  "ilk sinyal bile sıfır der.",
  "Sonra rayt, derece cinsinden bir açı alır: sıfır, doksan, yüz seksen. Ataçtan önce sıfır yazıyoruz; böylece ilk "
  "sinyal bile sıfır der.")
s("s13", "mc:predict", "Quick question: change ninety to forty-five. Where will the arm point? Pause and guess.",
  "Kısa bir soru: doksanı kırk beş yapın. Kol nereyi gösterir? Durdurun ve tahmin edin.", pad=3.0)
s("s14", "b3d:step1_sweep", "Halfway between flat and straight up. And with the original numbers, the arm sweeps zero, "
  "ninety, one hundred eighty, and back.",
  "Yatay ile dik arasının tam ortasını. Orijinal sayılarla ise kol sıfır, doksan, yüz seksen der ve geri döner.")

# ---- chapter: the barrier logic
s("s15", "mc:rule", "Now the barrier. The rule sounds simple: if something is closer than fifteen centimeters, open.",
  "Şimdi bariyer. Kural basit görünüyor: bir şey on beş santimetreden yakınsa, aç.",
  chapter="Step 2: the barrier logic")
s("s16", "mc:jitter", "But picture a car stopping right at fifteen. The reading flickers: fourteen, fifteen, sixteen. "
  "With one limit, the arm would twitch: open, close, open.",
  "Ama tam on beşte duran bir araba düşünün. Ölçüm titreşir: on dört, on beş, on altı. Tek bir sınırla kol seğirirdi: "
  "aç, kapat, aç.")
s("s17", "mc:two_limits", "So we use two limits. Open below fifteen, but close only above twenty. Like an automatic "
  "door: it opens when you step close, and it doesn't close while you're still standing there.",
  "Bu yüzden iki sınır kullanıyoruz. On beşin altında aç, ama yalnızca yirminin üstünde kapat. Otomatik bir kapı "
  "gibi: yaklaşınca açılır, siz hâlâ oradayken kapanmaz.")
s("s18", "ide:barrier_code", "In the code, those are two constants. And one more: after the car leaves, wait two "
  "seconds before closing.",
  "Kodda bunlar iki sabit. Bir tane daha var: araba gittikten sonra kapatmadan önce iki saniye bekle.", pad=0.9)
s("s19", "ide:smooth_code", "The arm should move like a real barrier, not snap. With millis, we move it one degree "
  "every ten milliseconds, so ninety degrees take about nine tenths of a second.",
  "Kol gerçek bir bariyer gibi hareket etmeli, birden fırlamamalı. millis ile her on milisaniyede bir derece "
  "ilerletiyoruz; böylece doksan derece yaklaşık saniyenin onda dokuzu sürüyor.",
  "Kol gerçek bir bariyer gibi hareket etmeli, birden fırlamamalı. Millis ile her on milisaniyede bir derece "
  "ilerletiyoruz; böylece doksan derece yaklaşık saniyenin onda dokuzu sürüyor.")
s("s20", "ide:smooth_code2", "There's no delay anywhere, so the sensor keeps measuring about fifteen times a second, "
  "even while the arm moves.",
  "Hiçbir yerde delay yok; bu yüzden sensör, kol hareket ederken bile saniyede yaklaşık on beş kez ölçmeye devam "
  "ediyor.",
  "Hiçbir yerde dilay yok; bu yüzden sensör, kol hareket ederken bile saniyede yaklaşık on beş kez ölçmeye devam "
  "ediyor.")

# ---- chapter: the test
s("s21", "b3d:test_approach", "Let's test it. The car comes closer: red light, arm down.",
  "Hadi test edelim. Araba yaklaşıyor: kırmızı ışık, kol kapalı.", chapter="The test")
s("s22", "b3d:test_open", "Under fifteen centimeters: the arm rises smoothly, and the light turns green.",
  "On beş santimetrenin altında: kol yumuşakça kalkıyor ve ışık yeşile dönüyor.")
s("s23", "b3d:test_close", "The car drives through. Two seconds later, the arm comes back down, and the light is red "
  "again.",
  "Araba geçiyor. İki saniye sonra kol geri iniyor ve ışık yine kırmızı.")

# ---- chapter: common mistakes
s("s24", "mc:mistake_power", "If your board restarts, or the servo shakes, check the power. A small servo can draw up "
  "to eight hundred milliamps while it moves, and a computer's USB port usually gives about five hundred.",
  "Kartınız yeniden başlıyorsa ya da servo titriyorsa, güce bakın. Küçük bir servo hareket ederken sekiz yüz "
  "miliampere kadar akım çekebilir; bilgisayarın USB portu ise genelde beş yüz civarı verir.",
  "Kartınız yeniden başlıyorsa ya da servo titriyorsa, güce bakın. Küçük bir servo hareket ederken sekiz yüz "
  "miliampere kadar akım çekebilir; bilgisayarın Yu Es Be portu ise genelde beş yüz civarı verir.",
  chapter="Common mistakes")
s("s25", "mc:mistake_power2", "The fix: give the servo its own five-volt supply, and connect that supply's ground to "
  "the Arduino's ground.",
  "Çözüm: servoya ayrı bir beş voltluk güç kaynağı verin ve o kaynağın toprağını Arduino'nun toprağına bağlayın.")
s("s26", "mc:mistake_growl", "And if the servo growls, it's pushing against something. That draws a lot of current, so "
  "give the arm room to move.",
  "Servo hırlıyorsa da bir şeye dayanıyordur. Bu çok akım çeker; o yüzden kola hareket edecek yer bırakın.")
s("s27", "mc:explain", "Pause and say it in your own words: why does the barrier use two distances instead of one?",
  "Durdurun ve kendi cümlelerinizle söyleyin: bariyer neden tek bir mesafe yerine iki mesafe kullanıyor?", pad=3.0)
s("s28", "mc:explain_answer", "Because near a single limit, the reading flickers, and the arm would twitch. A gap "
  "between open and close keeps it calm.",
  "Çünkü tek bir sınırın yakınında ölçüm titreşir ve kol seğirirdi. Açma ile kapatma arasındaki boşluk onu sakin "
  "tutar.")

# ---- close
s("s29", "mc:recap", "Now you can move a servo to any angle, move it smoothly with millis, and keep a system from "
  "twitching with two limits.",
  "Artık bir servoyu istediğiniz açıya götürebilir, millis ile yumuşakça hareket ettirebilir ve iki sınırla bir "
  "sistemin seğirmesini önleyebilirsiniz.", chapter="What's next")
s("s30", "b3d:next_teaser", "Next time, the sensor rides on top of the servo, and together they become a radar that "
  "draws on your screen.",
  "Bir sonraki bölümde sensör servonun üstüne biniyor ve ikisi birlikte ekranınıza çizen bir radara dönüşüyor.",
  music="results")
s("s31", "b3d:outro", "The code, the wiring and every link are in the description. What would you automate with a "
  "servo? Tell me in the comments.",
  "Kodlar, bağlantı şeması ve bütün linkler açıklamada. Siz bir servoyla neyi otomatik yapardınız? Yorumlarda yazın.",
  music="results")

# Turkish dub fit pass (8 Dec): these lines ran 3-58 % longer than the English slot (dub.py --report); dubs are never
# sped up, so only the spoken Turkish is shortened (meaning kept). The TR subtitle keeps the full sentence.
DUB_FIT = {
    "s01": "Oyuncak araba bariyere yaklaşıyor. Işık kırmızı, kol kapalı.",
    "s02": "Sonra kol kendiliğinden, yavaşça kalkıyor ve ışık yeşile dönüyor.",
    "s04": "Bu Es Ge doksan, hemen her setteki mikro servo. Sadece dönen bir motor değil: açı söylersiniz, oraya gider.",
    "s05": "Bir kapıya doksan dereceye açıl dediğinizi düşünün. Oraya gelir ve durur, itseniz bile.",
    "s06": "Teknik olarak: kart her yirmi milisaniyede sinyal kablosuna kısa bir darbe yollar. Açıyı darbenin uzunluğu "
           "belirler: bir milisaniye bir uç, bir buçuk orta, iki diğer uç.",
    "s07": "Toplam yaklaşık yüz seksen derece döner. Üstelik hızlıdır: doksan dereceyi saniyenin beşte birinden kısa sürede atlar.",
    "s10": "Ve iki LED, her biri iki yüz yirmi ohmluk dirençle: yeşil dört numaralı pine, kırmızı ikiye.",
    "s15": "Şimdi bariyer. Kural basit: bir şey on beş santimetreden yakınsa, aç.",
    "s16": "Ama tam on beşte duran bir araba düşünün. Ölçüm titrer: on dört, on beş, on altı. Tek sınırla kol seğirir: aç, kapat, aç.",
    "s17": "Bu yüzden iki sınır var. On beşin altında aç, ama ancak yirminin üstünde kapat. Otomatik kapı gibi: yaklaşınca "
           "açılır, oradayken kapanmaz.",
    "s19": "Kol gerçek bir bariyer gibi kalkmalı, fırlamamalı. Millis ile her on milisaniyede bir derece ilerletiyoruz; "
           "doksan derece yaklaşık saniyenin onda dokuzu sürer.",
    "s20": "Hiçbir yerde dilay yok; sensör, kol hareket ederken bile saniyede on beş kez kadar ölçmeye devam eder.",
    "s24": "Kartınız yeniden başlıyorsa ya da servo titriyorsa, güce bakın. Küçük bir servo hareket ederken sekiz yüz "
           "miliampere kadar çekebilir; bilgisayarın Yu Es Be portu ise genelde beş yüz verir.",
    "s25": "Çözüm: servoya ayrı bir beş voltluk kaynak verin, o kaynağın toprağını Arduino'nun toprağına bağlayın.",
    "s26": "Servo hırlıyorsa bir şeye dayanıyordur. Bu çok akım çeker; kola hareket edecek yer bırakın.",
    "s29": "Artık servoyu istediğiniz açıya götürüp millis ile yumuşakça oynatabilir, iki sınırla seğirmeyi önleyebilirsiniz.",
}
for _d in S:
    if _d["id"] in DUB_FIT:
        _d["dub"] = DUB_FIT[_d["id"]]

script = {"episode": "uno03", "series": "Arduino Made Simple", "mc_prefix": "uno03",
          "title": "I Built an Automatic Parking Barrier with Arduino (Servo + HC-SR04) | Arduino Made Simple #3",
          "version": 1, "draft": True, "lead_in": 0.4, "sting_after": None, "bumpers": False, "scene_gap": 0.6,
          "dub_stretch": False, "think_ticks": True, "segments": S}
here = Path(__file__).parent
(here / "script.json").write_text(json.dumps(script, ensure_ascii=False, indent=1), encoding="utf-8")
(here / "dub").mkdir(exist_ok=True)
(here / "dub" / "tr.json").write_text(json.dumps({"lang": "tr", "segments": {x["id"]: x["dub"] for x in S}},
                                                 ensure_ascii=False, indent=1), encoding="utf-8")
words = sum(len(x["text"].split()) for x in S)
print(f"{len(S)} segments, {words} EN words, ~{words / 145:.1f} min at 145 wpm (+ pauses)")
