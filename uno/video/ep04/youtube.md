# Episode 4 — Arduino Uno Radar: Find a Toy Car with Two Numbers | Arduino Made Simple #4

> Draft for review · English original · Education · Chapter times are placeholders from the script estimate. Replace bracketed links before publication.

## English

Arduino Uno Radar: Find a Toy Car with Two Numbers | Arduino Made Simple #4

Can you find a toy car from just an angle and a distance? Build a scanning sensor with an Arduino Uno, an SG90 micro servo and an HC-SR04 ultrasonic distance sensor. Open the included radar screen in your browser and watch each reading land on the green sweep.

**Try it without a board.** Save `pc/radar.html` from the lesson and open the file. Click **Demo (no board)** to replay the sample readings shown in the opening. Look just inside the third ring for the 29 centimeter return. Set **Max range** to 150 centimeters to reveal more distant echoes.

**Connect your Uno.** Upload `Radar.ino`, then close Serial Monitor and Serial Plotter. Open the saved file in desktop Chrome or Edge. Click **Connect Arduino** and choose the same port you used for uploading. The page reads at 9600 baud. Click **Disconnect** before uploading again.

The servo signal goes to pin 6. Connect trigger to pin 9 and echo to pin 10. Use a separate five volt servo supply with a shared ground. Set the serial speed to 9600 baud. In `angle:90,distance:29`, the target angle is 90 degrees and the distance is 29 centimeters. A timeout gives a distance of zero.

Download the radar page and sketch [Episode 4 lesson link]  
Arduino Uno setup [Episode 1 link]  
Arduino Made Simple [playlist link]

### Chapters

0:00 The result  
0:14 Mount the sensor  
0:33 Wiring  
1:06 Step 1: Sweep and measure  
1:56 Step 2: Send one line per reading  
3:11 Step 3: Read the scan on your computer  
3:38 Open the radar screen  
4:17 One car, many echoes  
4:42 Try a slower sweep

#Arduino #ArduinoUno #Radar #UltrasonicSensor #WebSerial

## Turkish

Arduino Uno Radarı: İki Sayıyla Oyuncak Arabanın Yerini Bulun | Arduino Made Simple #4

Bir açı ve bir mesafe, oyuncak arabanın yerini bulmaya yeter mi? Arduino Uno, SG90 mikro servo ve HC-SR04 ultrasonik mesafe sensörüyle çevremizi tarıyoruz. Tarayıcıda radar ekranını açıp her ölçümün yeşil tarama çizgisi üzerinde nereye düştüğünü görelim.

**Kartınız olmadan da deneyin.** Ders dosyalarından `pc/radar.html` dosyasını indirip açın. Açılıştaki örnek ölçümleri izlemek için **Demo (no board)** düğmesine tıklayın. 29 santimetredeki iz üçüncü halkanın hemen içinde. Daha uzaktaki yankıları görmek için **Max range** ayarını 150 santimetreye çıkarın.

**Uno'yu bağlayın.** `Radar.ino` kodunu yükleyip Seri Monitör ve Seri Çizici'yi kapatın. İndirdiğiniz radar dosyasını bilgisayarınızda Chrome veya Edge ile açın. **Connect Arduino** düğmesine tıklayıp kodu yüklediğiniz portu seçin. Sayfa 9600 baud hızında okuyor. Tekrar kod yüklemeden önce **Disconnect** düğmesiyle bağlantıyı kesin.

Servonun sinyal kablosunu 6 numaralı pine bağlayın. Sensörün tetikleme pini 9'a, yankı pini 10'a bağlanıyor. Servo için ayrı bir beş voltluk güç kaynağı kullanın ve toprak uçlarını birleştirin. İletişim hızını 9600 baud olarak ayarlayın. `angle:90,distance:29` satırında hedef açı 90 derece, mesafe 29 santimetre. Yankı ölçümünde süre dolarsa mesafe sıfır olarak gönderiliyor.

Radar ekranı ve Arduino kodu [4. bölümün ders bağlantısı]  
Arduino Uno kurulumu [1. bölüm bağlantısı]  
Arduino Made Simple [oynatma listesi bağlantısı]

### Bölümler

0:00 Sonuç  
0:14 Sensörün montajı  
0:33 Bağlantılar  
1:06 Adım 1: Tarama ve ölçüm  
1:56 Adım 2: Her ölçümü bir satırda gönderin  
3:11 Adım 3: Taramayı bilgisayarda izleyin  
3:38 Radar ekranını açın  
4:17 Tek araba, birden çok yankı  
4:42 Daha yavaş taramayı deneyin

#Arduino #ArduinoUno #Radar #MesafeSensörü #WebSerial

## Tags

Arduino Uno radar, Arduino serial communication, SG90 servo, HC-SR04, Arduino Serial Plotter, Arduino Web Serial radar, Arduino Made Simple, Arduino radar yapımı, Arduino seri haberleşme

## Three Shorts

Make separate English and Turkish versions. Keep the Demo badge visible on screen captures, label modeled hardware, localize diagrams and keep captions above the lower interface. Use Episode 4 as the related video for each.

### 1. Can You Place the Blip Before the Sweep? / Tarama Çizgisinden Önce Noktayı Bulabilir misiniz?

| Time | English | Türkçe |
|---|---|---|
| 0–3 s · Result | A green blip appears above the center. “Two numbers found that car.” | Merkezin üstünde yeşil nokta belirir. “İki sayıyla arabayı bulduk.” |
| 3–15 s · Question | Hide the mark. Show 90 degrees and 29 centimeters. “Which ring would you choose?” | Noktayı gizleyin. “Açı 90 derece, mesafe 29 santimetre. Hangi halkayı seçersiniz?” |
| 15–45 s · Explanation | Freeze Demo at 90 degrees. Highlight the 10, 20 and 30 centimeter rings. Count outward from the center and stop just inside the third ring. | Demo görüntüsünü 90 derecede durdurun. 10, 20 ve 30 santimetre halkalarını vurgulayın. Merkezden dışarı ilerleyip üçüncü halkanın hemen içinde durun. |
| 45–60 s · Proof and invitation | Reveal the car over the mark. “See how the Uno sends both numbers in the linked lesson.” | Arabayı noktanın üzerinde gösterin. “Uno'nun iki sayıyı nasıl gönderdiğini bağlantıdaki derste görelim.” |

### 2. Can You Spot the False Hit? / Sahte Hedefi Bulabilir misiniz?

| Time | English | Türkçe |
|---|---|---|
| 0–3 s · Result | Cross out a dot at the center. “This hit disappears.” | Merkezdeki noktanın üstünü çizin. “Bu hedef kayboluyor.” |
| 3–15 s · Question | Freeze on `angle:15,distance:0`. “Is something touching the sensor?” | Aynı satırı gösterin. “Sensöre bir şey mi değiyor?” |
| 15–45 s · Explanation | Show a simulated missing echo. The measurement times out after 30 milliseconds. This sketch sends zero and the radar shows “No echo”. | Simülasyonda yankı gelmiyor. 30 milisaniyelik ölçüm süresi doluyor. Kod sıfır gönderiyor. Radar ekranında “No echo”, yani “yankı yok” yazıyor. |
| 45–60 s · Proof and invitation | Leave that sector blank, then plot the 29 centimeter sample. “Try the radar demo in the linked lesson.” | O açıyı boş bırakıp 29 santimetrelik ölçümü gösterin. “Bağlantıdaki dersin radar ekranında Demo düğmesini deneyin.” |

### 3. Can You Count the Cars From These Echoes? / Yankılardan Araba Sayısını Bulabilir misiniz?

| Time | English | Türkçe |
|---|---|---|
| 0–3 s · Result | Three nearby marks form a green arc. “How many cars?” | Üç yakın nokta yeşil bir yay oluşturur. “Kaç araba var?” |
| 3–15 s · Question | Reveal 80, 90 and 100 degrees, all at 29 centimeters. “Do three echoes mean three cars?” | 80, 90 ve 100 derecede mesafe 29 santimetre. “Üç yankı, üç araba mı demek?” |
| 15–45 s · Explanation | Overlap three views of a roughly 15 degree sound cone. Show how each can reach the same object. Echo count alone cannot tell us how many cars there are. | Yaklaşık 15 derecelik ses konisini üç yönde gösterin. Üçü de aynı cisme denk gelebilir. Yalnızca yankıları sayarak araba sayısını bulamayız. |
| 45–60 s · Proof and invitation | Reveal the single car in this simulation. “Build the scanning head with me in the linked lesson.” | Simülasyondaki tek arabayı gösterin. “Bağlantıdaki derste sensörü servoya birlikte takalım.” |

## Upload checklist

- Verify lesson, setup and playlist links. Replace chapter times from the final edit in both languages.
- Check the opening blip and Demo badge at phone size. Thumbnail idea — one bright arc with “ONE CAR?” / “TEK ARABA MI?”
- Confirm narration and music credits from the finished cut. Check the planned four additional voice tracks and twelve subtitle languages before listing any as available.
- After publication, verify the related video on each Short and the end screen on the full lesson.
