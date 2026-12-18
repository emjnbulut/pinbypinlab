"""Draft v2, 18 Dec 2026. Run python uno/video/ep04/make_script.py.

Arduino Made Simple #4. See uno/research/SOURCES_EP4.md and uno/lessons/04-radar.
Capture pc/radar.html directly. Keep Demo visible when using sample readings.
Scene tags below are shot requests for SHOTS.md.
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


# Cold open. Begin mid-sweep so the car registers immediately.
s("s01", "real:uno04_blip", "See that green arc? One toy car can do that.",
  "Şu yeşil yayı gördünüz mü? Tek bir oyuncak araba böyle bir iz bırakabilir.", music="results", scene="cold")
s("s02", "real:uno04_sweep", "This radar runs in your browser. Let's connect an Arduino and see how two numbers "
  "put that car on the screen.",
  "Bu radar tarayıcınızda çalışıyor. Gelin, Arduino'yu bağlayalım ve iki sayıyla arabanın ekranda nasıl belirdiğini görelim.",
  music="results", scene="cold")

# Build
s("s03", "b3d:parts", "You'll need an Arduino Uno, a small motor called a servo, and an ultrasonic distance sensor. "
  "It measures distance using sound.",
  "Bir Arduino Uno, servo denen küçük bir motor ve ultrasonik mesafe sensörü gerekiyor. Bu sensör mesafeyi sesle ölçüyor.",
  chapter="Mount the sensor")
s("s04", "b3d:mount", "With the power off, mount the sensor on the rotating arm of the servo. Leave enough slack "
  "for the wires to swing freely.",
  "Güç kapalıyken sensörü servonun dönen koluna sabitleyin. Kabloları biraz gevşek bırakın ki sensör rahatça dönebilsin.")
s("s05", "b3d:wire_servo", "Use a separate five volt supply for the servo. Connect red to positive and brown to "
  "negative, also called ground.",
  "Servo için ayrı bir beş voltluk güç kaynağı kullanın. Kırmızıyı artı uca, kahverengiyi de toprak dediğimiz eksi uca bağlayın.",
  chapter="Wiring")
s("s06", "b3d:wire_signal", "Connect that ground to ground on the Uno too. The orange wire carries the signal "
  "from pin six.",
  "Güç kaynağının eksi ucunu Uno'nun toprak pinine de bağlayın. Turuncu kablo sinyali altı numaralı pinden alıyor.")
s("s07", "b3d:wire_hc", "Connect the sensor to five volts and ground on the Uno. Pin nine triggers the sound. "
  "Pin ten reads the echo.",
  "Sensörün güç uçlarını Uno'nun beş volt ve toprak pinlerine bağlayın. Dokuzuncu pin ses gönderimini başlatır. "
  "Onuncu pin yankıyı okur.")
s("s08", "mc:wiring", "Check your connections here, then power the servo and connect the Uno to your computer "
  "with a data cable.",
  "Bağlantılarınızı bu şemadan kontrol edin. Ardından servoya güç verin ve Uno'yu bir veri kablosuyla bilgisayarınıza bağlayın.")

# Radar.ino
s("s09", "ide:sweep", "Open the Radar sketch from the lesson link. The code steps from fifteen to a hundred "
  "and sixty-five degrees, one degree at a time.",
  "Ders bağlantısından Radar kodunu açın. Kod, on beş dereceden yüz altmış beş dereceye kadar birer derece ilerliyor.",
  chapter="Step 1: Sweep and measure")
s("s10", "b3d:turn", "Which angle comes next? A hundred and sixty-four. The code skips the angle it just measured "
  "at each end of the sweep.",
  "Peki sıradaki açı kaç? Yüz altmış dört derece. Kod her iki uçta da az önce ölçüm yaptığı açıyı atlayıp geri dönüyor.")
s("s11", "ide:scan", "At each step, the Uno tells the servo where to point. It waits thirty milliseconds for "
  "the motor to settle, then measures distance.",
  "Her adımda Uno servoya hedef açıyı bildiriyor. Motorun durması için otuz milisaniye bekliyor, sonra mesafeyi ölçüyor.")
s("s12", "mc:timing", "That's just the wait before measuring. This fast scan can mix up echoes. The sensor guide "
  "recommends more than sixty milliseconds between sound bursts.",
  "Bu sadece ölçümden önceki bekleme süresi. Böyle hızlı tarayınca yankılar karışabilir. Sensörün kılavuzuna göre "
  "iki ses gönderimi arasında altmış milisaniyeden fazla süre olmalı.")
s("s13", "ide:timeout", "There's a separate time limit for the echo. If the measurement times out after thirty milliseconds, "
  "the code sends zero for distance.",
  "Bir de yankı için süre sınırı var. Ölçüm otuz milisaniye içinde tamamlanmazsa kod mesafe olarak sıfır gönderiyor.")

# Serial
s("s14", "mc:notebook", "Imagine calling out measurements while a friend writes them down. You say which way "
  "you're pointing, then how far away the car is.",
  "Siz ölçümleri söylerken bir arkadaşınızın da yazdığını düşünün. Önce hangi yöne baktığınızı, ardından arabanın "
  "ne kadar uzakta olduğunu söylüyorsunuz.", chapter="Step 2: Send one line per reading")
s("s15", "mc:serial", "Your computer gets those numbers through a serial port. That's a connection that carries "
  "the text one character at a time.",
  "Bilgisayarınız bu sayıları seri porttan alıyor. Bu bağlantı, metindeki karakterleri sırayla iletiyor.")
s("s16", "ide:baud", "Your friend can ask you to slow down. Here, both ends need the same speed. The sketch "
  "sets it to ninety-six hundred baud.",
  "Arkadaşınız daha yavaş konuşmanızı isteyebilir. Burada iki tarafın hız ayarı aynı olmalı. Kodda bu hız dokuz bin altı yüz baud.",
  "Arkadaşınız daha yavaş konuşmanızı isteyebilir. Burada iki tarafın hız ayarı aynı olmalı. Kodda bu hız dokuz bin altı yüz bod.")
s("s17", "ide:print", "Watch the line grow. The first print writes the angle label. The next adds the angle we "
  "asked for, here ninety degrees.",
  "Satırın nasıl oluştuğuna bakın. İlk print, açı etiketini yazıyor. İkincisi servodan istediğimiz açıyı ekliyor. "
  "Bu örnekte doksan derece.")
# On the wire: angle:<deg>,distance:<cm> followed by the line ending from Serial.println.
s("s18", "ide:println", "Then we add the distance in centimeters. The Uno sends angle colon ninety, "
  "comma, distance colon twenty-nine. The last command also ends the line, like pressing Enter.",
  "Sonra mesafeyi santimetre cinsinden ekliyoruz. Uno “angle:90,distance:29” satırını gönderiyor. "
  "Son komut bir de Enter tuşuna basmışız gibi alt satıra geçiyor.",
  "Sonra mesafeyi santimetre cinsinden ekliyoruz. Uno engıl iki nokta doksan, virgül, "
  "distıns iki nokta yirmi dokuz satırını gönderiyor. Son komut bir de Enter tuşuna basmışız gibi alt satıra geçiyor.",
  sub="Then we add the distance in centimeters. The Uno sends “angle:90,distance:29”. "
      "The last command also ends the line, like pressing Enter.")
s("s19", "mc:predict", "Quick question. The angle stays the same, but the car moves closer. Which number gets smaller?",
  "Kısa bir soru. Açı aynı kalıyor, araba yaklaşıyor. Hangi sayı küçülür?", pad=3.0)
s("s20", "mc:answer", "The second one, the distance. Here's how we draw the blip. At ninety degrees, point "
  "straight up. Count out twenty-nine centimeters from the center. A closer car puts the mark on that same line, nearer the center.",
  "İkinci sayı, yani mesafe. Şimdi noktayı yerleştirelim. Doksan derecede çizgi tam yukarı bakıyor. Merkezden "
  "yirmi dokuz santimetre ilerleyelim. Araba yaklaşınca nokta aynı çizgi üzerinde merkeze doğru kayıyor.")

# On the computer
s("s21", "ide:monitor", "In the Arduino editor, select your Uno and its port, then upload the sketch. Open Serial "
  "Monitor to see the incoming lines.",
  "Arduino editöründe Uno'yu ve bağlı olduğu portu seçip kodu yükleyin. Gelen satırları görmek için Seri Monitör'ü açın.",
  chapter="Step 3: Read the scan on your computer")
s("s22", "mc:mistake_baud", "Seeing scrambled characters? Check the speed in the monitor. Set it to ninety-six "
  "hundred baud to match the sketch.",
  "Ekranda anlamsız karakterler mi var? Monitördeki hızı kontrol edin. Koddaki gibi dokuz bin altı yüz baud seçin.",
  "Ekranda anlamsız karakterler mi var? Monitördeki hızı kontrol edin. Koddaki gibi dokuz bin altı yüz bod seçin.",
  scene="mistake", pad=0.4)
s("s23", "ide:plotter", "Want a graph? Close the monitor and open Serial Plotter at the same speed. You get "
  "two traces, one for each label.",
  "Grafiği görmek ister misiniz? Monitörü kapatıp Seri Çizici'yi aynı hızda açın. Her etiket için bir çizgi görürsünüz.",
  pad=0.4)
s("s24", "real:uno04_open", "Now for the green sweep. Save radar dot H T M L from the lesson link and open it "
  "on your computer in Chrome or Edge.",
  "Şimdi yeşil radar ekranına geçelim. Ders bağlantısından radar.html dosyasını indirin ve bilgisayarınızda Chrome ya da Edge ile açın.",
  "Şimdi yeşil radar ekranına geçelim. Ders bağlantısından radar nokta he te me le dosyasını indirin ve bilgisayarınızda Krom ya da Ec ile açın.",
  sub="Now for the green sweep. Save radar.html from the lesson link and open it on your computer in Chrome or Edge.",
  chapter="Open the radar screen")
s("s25", "real:uno04_port", "Close Serial Monitor and Serial Plotter first. Only one program can use the port "
  "at a time.",
  "Önce Seri Monitör'ü ve Seri Çizici'yi kapatın. Aynı anda yalnızca bir program portu kullanabilir.")
s("s26", "real:uno04_connect", "Click Connect Arduino. Pick the same port you used to upload the sketch and confirm. "
  "The green line follows the angle your Uno sends.",
  "Connect Arduino düğmesine tıklayın. Kodu yüklediğiniz portu seçip onaylayın. Yeşil çizgi Uno'nun gönderdiği açıyı takip ediyor.",
  "Konekt Arduino düğmesine tıklayın. Kodu yüklediğiniz portu seçip onaylayın. Yeşil çizgi Uno'nun gönderdiği açıyı takip ediyor.")
s("s27", "real:uno04_demo", "No board handy? Click Demo to replay the sample readings. Watch the third ring. "
  "At twenty-nine centimeters, the blip appears just inside it.",
  "Kartınız yok mu? Örnek ölçümleri izlemek için Demo'ya tıklayın. Üçüncü halkaya bakın. "
  "Yirmi dokuz santimetrede nokta halkanın hemen içinde beliriyor.")

# Return to the opening blip
s("s28", "real:uno04_echoes", "Look at those marks. Several angles show the same short distance. Can you explain in "
  "your own words how one car can leave so many marks?",
  "Şu izlere bakın. Birkaç açıda aynı kısa mesafeyi görüyoruz. Tek bir arabanın nasıl bu kadar çok iz "
  "bıraktığını kendi cümlelerinizle açıklayabilir misiniz?", chapter="One car, many echoes", pad=3.0)
s("s29", "b3d:cone", "The sensor listens across a cone about fifteen degrees wide. Several neighboring angles "
  "can catch the same car, so the blip spreads into an arc.",
  "Sensör yaklaşık on beş derecelik bir koni içindeki yankıları algılıyor. Birbirine yakın açılarda aynı arabayı "
  "görebildiği için nokta bir yaya dönüşüyor.")
s("s30", "ide:challenge", "Your turn. Click Disconnect, change the step delay to seventy milliseconds, upload again and reconnect. "
  "How does the slower sweep affect your readings? Tell me in the comments.",
  "Sıra sizde. Bağlantıyı kesin, bekleme süresini yetmiş milisaniyeye çıkarın, kodu yeniden yükleyip tekrar bağlanın. Tarama yavaşlayınca "
  "ölçümleriniz nasıl değişti? Yorumlarda yazın.", chapter="Try a slower sweep")
s("s31", "b3d:outro", "Now you can turn an angle and a distance into a blip on your own radar screen. "
  "Next time, we'll use a keypad to unlock a miniature safe.",
  "Artık açı ve mesafe bilgisiyle kendi radar ekranınızda bir nokta çizebilirsiniz. Bir sonraki bölümde tuş "
  "takımıyla küçük bir kasanın kilidini açacağız.", music="results")

script = {"episode": "uno04", "series": "Arduino Made Simple", "mc_prefix": "uno04",
          "title": "Arduino Uno Radar: Find a Toy Car with Two Numbers | Arduino Made Simple #4",
          "version": 2, "draft": True, "lead_in": 0.4, "sting_after": None, "bumpers": False, "scene_gap": 0.6,
          "dub_stretch": False, "think_ticks": True, "segments": S}
here = Path(__file__).parent
(here / "script.json").write_text(json.dumps(script, ensure_ascii=False, indent=1), encoding="utf-8")
(here / "dub").mkdir(exist_ok=True)
(here / "dub" / "tr.json").write_text(json.dumps({"lang": "tr", "segments": {x["id"]: x["dub"] for x in S}},
                                                 ensure_ascii=False, indent=1), encoding="utf-8")
words = sum(len(x["text"].split()) for x in S)
print(f"{len(S)} segments, {words} EN words, ~{words / 145:.1f} min at 145 wpm (+ pauses)")
