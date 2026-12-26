# The RaptorDash page's own words, in both languages. Game names, box keys and
# capabilities are NOT written here: they come from data/raptordash.json, which
# the app exports (tool/site_export_test.dart in the app repo).

PAGE = {
    "en": {
        "lang_name": "English",
        "title": "RaptorDash — your phone as a sim dashboard, button box and wheel",
        "description": "RaptorDash shows live telemetry from {n_games} PC racing, truck, farming and flight sims on your phone or tablet. It is also a button box, a wheel with pedals and a head tracker.",
        "nav": {"games": "Games", "roles": "What it does", "start": "Get started", "guide": "Guide", "price": "Pricing", "faq": "Questions", "download": "Download"},
        "hero": {
            "h1": "Put your phone beside the wheel. It becomes the dashboard.",
            "lede": "RaptorDash reads live telemetry from the sim on your PC and shows it on the phone or tablet you already own. The same screen is a button box, a wheel with pedals and, in the truck sims, a head tracker.",
            # with a flight sim picked: no wheel there, and the page says so
            "h1_flight": "Put your phone beside the yoke. It becomes the flight deck.",
            "lede_flight": "RaptorDash reads the live flight data from the sim on your PC and shows it on the phone or tablet you already own. The same screen is the cockpit's switches and knobs and, in your hands, the yoke and the throttle.",
            "cta_bridge": "Download the PC bridge",
            "cta_play": "Get it on Google Play",
            "cta_play_note": "Two parts: the app on your phone or tablet, the bridge on your PC.",
            "pic": "Euro Truck Simulator 2: the tablet is the dashboard, the phone is the wheel and the cab's keys.",
            "fine": "The bridge is free. Windows 10 or later, installs without admin rights.",
            "reel_caption": "Recorded from the app during a real session. Pick a game: the dashboard takes that game's shape and colours, and so does this page.",
            "reel_pick": "Game",
            "reel_more": "More games are being recorded.",
            "rig_note": "Two devices at once: the tablet is the dashboard, the phone is the wheel and pedals.",
            "video_alt": "Screen recording of the RaptorDash app",
        },
        "facts": {
            "h2": "The short answer",
            "rows": [
                ("Works with", "{n_games} games on PC: circuit racing, rally, trucks, karts, farming and flight. F1, Forza Horizon 5, Assetto Corsa and Project CARS 2 on PlayStation and Xbox too."),
                ("Runs on", "Android phones and tablets, several at once: one as the dashboard, another as the button box."),
                ("Connection", "Wi-Fi on your own network. Nothing leaves it, and there is no account."),
                ("On the PC", "A small free program, the RaptorDash Bridge. It finds your games and switches their telemetry on for you."),
                ("Price", "Free for the DiRT rally games. One game from {small}, or every game for {pro}: paid once, never a subscription, with 7 days of full access first."),
                ("Setup", "About two minutes: install the bridge, open the app, start the game."),
            ],
        },
        "roles": {
            "h2": "One screen, four jobs",
            "intro": "One tap takes you from one to the next while you drive. Each one knows which game is running.",
            "items": [
                {
                    "id": "dash", "name": "Dashboard",
                    "body": "Speed, revs, gear, lap and stage times, tyre and brake temperatures, pressures, fuel, damage and g-force. Five layouts, and one you arrange yourself. A rally shows its stage, a circuit its lap, a truck its job, an aircraft its flight deck.",
                    "chips": [("dash", "Everything"), ("timing", "Timing"), ("condition", "Car condition"), ("layout", "Custom")],
                },
                {
                    "id": "box", "name": "Button box",
                    "body": "Lights, wipers, pit limiter, traction control, brake bias, engine map: the keys of the game you are in, laid out in tabs. Keys light up from the car's real state, and rotary knobs show the step they are on. Any of them can go on a page you build yourself.",
                    "chips": [("knobs", "Rotary knobs"), ("tabs", "Tabs"), ("hgate", "H-shifter"), ("mine", "Your own page")],
                },
                {
                    "id": "pad", "name": "Wheel and pedals",
                    "body": "Tilt the phone to steer and use two thumb pedals, or switch to a touch wheel or a gamepad layout. In an aircraft it is a yoke. If you have a wheel of your own, say so once and the app keeps out of its way.",
                    "chips": [("pad", "Wheel and pedals"), ("gamepad", "Gamepad"), ("padedit", "Set it up")],
                },
                {
                    "id": "head", "name": "Head tracking",
                    "body": "In Euro Truck Simulator 2 and American Truck Simulator the front camera follows your head and the cab view follows it. The picture never leaves the device. On the PC it needs opentrack, a free program the bridge downloads and sets up when you press Install. Tried on a Huawei MatePad 11.5 (Android 12) and a Xiaomi Redmi Note 10 Pro (Android 13).",
                    # filmed in the truck sim whatever game is picked above
                    "game": "ets2", "chips": [("head", "In use"), ("headon", "Turn it on")],
                },
            ],
            "box_demo_hint": "Tap a key.",
            "shot_note": "Recording to come",
        },
        "games": {
            "h2": "{n_games} games, and what you get in each",
            "intro": "This table is made from the app itself, so it shows what the app does today.",
            "filters": {"all": "All games", "free": "Free", "box": "Button box", "hgate": "H-shifter", "knobs": "Rotary knobs", "head": "Head tracking", "console": "PlayStation and Xbox"},
            "cols": {"game": "Game", "dash": "Dashboard", "pad": "Phone drives", "box": "Button box", "more": "Also"},
            "yes": "Yes", "no": "No",
            "yoke": "Yoke",
            "more": {"hgate": "H-shifter", "knobs": "Rotary knobs", "head": "Head tracking", "console": "PlayStation / Xbox", "map": "Live track map", "wizard": "Bound once in the game"},
            "free": "Free",
            "console_note": "On a console the phone reads the game's telemetry itself, with no PC: dashboard only. Project CARS 2 works this way too.",
            "count": "{shown} of {total} games",
        },
        "start": {
            "h2": "Three steps, about two minutes",
            "steps": [
                ("Install the bridge on the PC you play on", "A small free program. It finds the games you have and switches their telemetry on, so there are no config files to edit."),
                ("Open RaptorDash on the same Wi-Fi", "The phone finds the PC by itself. If it cannot, type the address the bridge shows."),
                ("Start your game", "The dashboard fills in and takes the shape of that game. Tap Controls for the button box and the wheel."),
            ],
            "guide": "The full guide, step by step with pictures",
            "video": "or watch it as a 7-minute video",
        },
        "price": {
            "h2": "Pricing",
            "intro": "Everything is open for the first 7 days. After that the DiRT games stay free, and you buy either the game you play or all of them.",
            "offers": [
                {"id": "free", "name": "Free", "price": "{free}", "say": "The DiRT rally games, for good.", "items": [
                    "DiRT Rally, DiRT Rally 2.0 and DiRT 4",
                    "Dashboard, button box and the phone as wheel and pedals",
                    "The PC bridge, for every game",
                ]},
                {"id": "pack", "name": "Game pack", "price": "{small} / {big}", "say": "The game you play, completely.", "items": [
                    "The games of one family: F1 2019 to 25 are one pack",
                    "Everything the app does in those games: detailed panels, every layout and your own, button box, the phone as wheel or yoke",
                    "Move to Pro later and what you paid comes off its price",
                ]},
                {"id": "pro", "name": "Pro", "price": "{pro}", "say": "Every game, now and later.", "items": [
                    "All {n_games} games",
                    "Games added later are included",
                    "Everything the app does, in every game",
                ]},
            ],
            "packs_h": "The game packs",
            "packs_say": "Bought one by one the packs come to {packs_sum}. Pro is {pro}.",
            "each": "{price} each",
            "notes": [
                "One payment through Google Play, never a subscription.",
                "Own a pack and want Pro? You pay Pro's price less what your packs cost.",
                "Prices are in US dollars. Google Play shows the price in your own currency, and it can differ by country.",
                "You buy inside the app, on its Pro page.",
            ],
        },
        "faq": {
            "h2": "Questions people ask",
            "items": [
                ("Do I need a wheel?", "No. The phone can be the wheel and pedals. Outside the truck games and the flight sims this needs a small free driver on the PC (ViGEmBus); the bridge carries its installer and starts it when you press Install. If you do have a wheel, pedals or a HOTAS, tell the app once and it leaves driving to them: you keep the dashboard and the button box."),
                ("Does it work on PlayStation or Xbox?", "For F1 2019 to 25, Forza Horizon 5, Assetto Corsa and Project CARS 2 the phone reads the console's telemetry directly, with no PC. On a console you get the dashboard; nothing can press a key there."),
                ("Can I connect without Wi-Fi?", "Yes, by cable. Plug the phone into the PC and switch on USB tethering in the phone's settings: the app finds the PC over the cable and marks it USB. Not every tablet offers USB tethering."),
                ("Is there an iPhone version?", "Not yet. RaptorDash runs on Android phones and tablets."),
                ("Windows warned me about the bridge. Is it safe?", "The installer is not code-signed yet, so Windows SmartScreen shows a warning the first time. Choose More info, then Run anyway. Each release lists its SHA-256 so you can check the file."),
                ("Does the bridge change my game's settings?", "Only what is needed: it switches a game's telemetry output on, and for a few games adds its own plugin or the keys the button box needs, with a backup beside any file it touches. Its Games window lists every game; where the bridge added keys to a game's own key file, an Undo button there takes them out again."),
                ("Can I check that the button box keys really work?", "Yes. In the bridge, each game has Check the keys: every key of the box beside what the game's own file binds it to, and why one is left out."),
                ("I bought a game pack. What if I want Pro later?", "You pay only the difference: Pro's price less what your packs cost. Nothing you bought is lost."),
                ("How fast is it?", "Telemetry arrives 30 times a second over your own Wi-Fi. There is no cloud in between."),
                ("Which languages?", "English and Turkish, in the app, the bridge and this site."),
            ],
        },
        "download": {
            "h2": "Get RaptorDash",
            "bridge_h": "PC bridge for Windows",
            "bridge_p": "Free. Windows 10 or later.",
            "bridge_btn": "Download the bridge",
            "releases": "All releases and checksums",
            "guide": "Step-by-step guide: setting up and using it",
            "app_h": "The app for Android",
            "app_p": "On Google Play. Every game is open for the first 7 days.",
        },
        "footer": {"studio": "A project of ICSZ Studios", "privacy": "Privacy", "terms": "Terms", "contact": "Contact", "source": "Bridge on GitHub",
                   "trademarks": "Game names are trademarks of their owners. RaptorDash is not affiliated with or endorsed by any of them."},
        "skip": "Skip to content",
    },
    "tr": {
        "lang_name": "Türkçe",
        "title": "RaptorDash — telefonun gösterge paneli, buton kutusu ve direksiyon olsun",
        "description": "RaptorDash; bilgisayardaki {n_games} yarış, tır, çiftlik ve uçuş simülasyonunun canlı verisini telefonunda ya da tabletinde gösterir. Aynı zamanda buton kutusu, pedallı direksiyon ve kafa takipçisidir.",
        "nav": {"games": "Oyunlar", "roles": "Ne yapar", "start": "Başlarken", "guide": "Kılavuz", "price": "Fiyat", "faq": "Sorular", "download": "İndir"},
        "hero": {
            "h1": "Telefonunu direksiyonun yanına koy. Gösterge paneline dönüşsün.",
            "lede": "RaptorDash, bilgisayarındaki simülasyonun canlı verisini okur ve zaten elinde olan telefonda ya da tablette gösterir. Aynı ekran buton kutusu, pedallı direksiyon ve tır simülasyonlarında kafa takipçisi olur.",
            "h1_flight": "Telefonunu lövyenin yanına koy. Uçuş göstergesine dönüşsün.",
            "lede_flight": "RaptorDash, bilgisayarındaki simülasyonun canlı uçuş verisini okur ve zaten elinde olan telefonda ya da tablette gösterir. Aynı ekran kokpitin düğmeleri ve anahtarları, elinde tuttuğunda da lövye ve gaz kolu olur.",
            "cta_bridge": "PC köprüsünü indir",
            "cta_play": "Google Play'den indir",
            "cta_play_note": "İki parça: uygulama telefonuna ya da tabletine, köprü bilgisayarına.",
            "pic": "Euro Truck Simulator 2: tablet gösterge paneli, telefon direksiyon ve kabin tuşları.",
            "fine": "Köprü ücretsizdir. Windows 10 ve üzeri, yönetici izni gerektirmeden kurulur.",
            "reel_caption": "Gerçek bir sürüş sırasında uygulamadan kaydedildi. Bir oyun seç: gösterge o oyunun şeklini ve renklerini alır, bu sayfa da.",
            "reel_pick": "Oyun",
            "reel_more": "Diğer oyunların kaydı sürüyor.",
            "rig_note": "Aynı anda iki cihaz: tablet gösterge paneli, telefon direksiyon ve pedallar.",
            "video_alt": "RaptorDash uygulamasının ekran kaydı",
        },
        "facts": {
            "h2": "Kısa cevap",
            "rows": [
                ("Neyle çalışır", "Bilgisayarda {n_games} oyun: pist yarışı, ralli, tır, karting, çiftlik ve uçuş. F1, Forza Horizon 5, Assetto Corsa ve Project CARS 2, PlayStation ve Xbox'ta da."),
                ("Hangi cihazda", "Android telefon ve tabletlerde. Aynı anda birkaç cihaz: biri gösterge, diğeri buton kutusu."),
                ("Bağlantı", "Kendi ağındaki Wi-Fi. Veri ağından çıkmaz, hesap açmak gerekmez."),
                ("Bilgisayarda", "Küçük ve ücretsiz bir program: RaptorDash Köprüsü. Oyunlarını bulur, telemetrilerini senin yerine açar."),
                ("Fiyat", "DiRT ralli oyunlarında ücretsiz. Tek oyun {small}'dan başlar, bütün oyunlar {pro}: tek seferlik ödeme, abonelik yok; önce 7 gün tam erişim."),
                ("Kurulum", "Yaklaşık iki dakika: köprüyü kur, uygulamayı aç, oyunu başlat."),
            ],
        },
        "roles": {
            "h2": "Tek ekran, dört iş",
            "intro": "Sürerken birinden diğerine tek dokunuşla geçersin. Her biri hangi oyunun açık olduğunu bilir.",
            "items": [
                {
                    "id": "dash", "name": "Gösterge paneli",
                    "body": "Hız, devir, vites, tur ve etap süreleri, lastik ve fren sıcaklıkları, basınçlar, yakıt, hasar ve G kuvveti. Beş hazır düzen, bir de kendi dizdiğin düzen. Rallide etabı, pistte turu, tırda işi, uçakta uçuş güvertesini gösterir.",
                    "chips": [("dash", "Tümü"), ("timing", "Zamanlar"), ("condition", "Araç durumu"), ("layout", "Özel")],
                },
                {
                    "id": "box", "name": "Buton kutusu",
                    "body": "Farlar, silecekler, pit limiti, çekiş kontrolü, fren dengesi, motor haritası: içinde olduğun oyunun tuşları, sekmeler hâlinde. Tuşlar aracın gerçek durumuna göre yanar, döner düğmeler hangi kademede olduğunu gösterir. İstediklerini kendi kurduğun bir sayfaya da dizebilirsin.",
                    "chips": [("knobs", "Döner düğmeler"), ("tabs", "Sekmeler"), ("hgate", "H vites"), ("mine", "Kendi sayfan")],
                },
                {
                    "id": "pad", "name": "Direksiyon ve pedallar",
                    "body": "Telefonu eğerek sür, iki başparmak pedalını kullan; istersen dokunmatik direksiyona ya da oyun kolu düzenine geç. Uçakta kumanda koluna dönüşür. Kendi direksiyonun varsa bir kez söylemen yeter, uygulama ona karışmaz.",
                    "chips": [("pad", "Direksiyon ve pedallar"), ("gamepad", "Oyun kolu"), ("padedit", "Kendine göre ayarla")],
                },
                {
                    "id": "head", "name": "Kafa takibi",
                    "body": "Euro Truck Simulator 2 ve American Truck Simulator'da ön kamera başını izler, kabin görüşü de onu. Görüntü cihazdan hiç çıkmaz. Bilgisayarda opentrack gerekir: ücretsiz bir program, Kur'a basınca köprü indirip ayarlar. Huawei MatePad 11.5'te (Android 12) ve Xiaomi Redmi Note 10 Pro'da (Android 13) denendi.",
                    "game": "ets2", "chips": [("head", "Kullanırken"), ("headon", "Nasıl açılır")],
                },
            ],
            "box_demo_hint": "Bir tuşa dokun.",
            "shot_note": "Kayıt gelecek",
        },
        "games": {
            "h2": "{n_games} oyun ve her birinde ne var",
            "intro": "Bu tablo uygulamanın kendisinden üretilir; yani uygulamanın bugün yaptığını gösterir.",
            "filters": {"all": "Bütün oyunlar", "free": "Ücretsiz", "box": "Buton kutusu", "hgate": "H vites", "knobs": "Döner düğme", "head": "Kafa takibi", "console": "PlayStation ve Xbox"},
            "cols": {"game": "Oyun", "dash": "Gösterge", "pad": "Telefonla sürüş", "box": "Buton kutusu", "more": "Ayrıca"},
            "yes": "Var", "no": "Yok",
            "yoke": "Kumanda kolu",
            "more": {"hgate": "H vites", "knobs": "Döner düğme", "head": "Kafa takibi", "console": "PlayStation / Xbox", "map": "Canlı pist haritası", "wizard": "Oyunda bir kez atanır"},
            "free": "Ücretsiz",
            "console_note": "Konsolda telefon oyunun telemetrisini bilgisayar olmadan kendisi okur: yalnızca gösterge. Project CARS 2 de böyle çalışır.",
            "count": "{total} oyundan {shown}",
        },
        "start": {
            "h2": "Üç adım, yaklaşık iki dakika",
            "steps": [
                ("Köprüyü oyun oynadığın bilgisayara kur", "Küçük ve ücretsiz bir program. Yüklü oyunlarını bulur ve telemetrilerini açar; ayar dosyası düzenlemen gerekmez."),
                ("RaptorDash'i aynı Wi-Fi'da aç", "Telefon bilgisayarı kendisi bulur. Bulamazsa köprünün gösterdiği adresi yazarsın."),
                ("Oyununu başlat", "Gösterge dolar ve o oyunun şeklini alır. Buton kutusu ve direksiyon için Tuşlar'a dokun."),
            ],
            "guide": "Kılavuzun tamamı: adım adım, ekran görüntüleriyle",
            "video": "ya da 7 dakikalık videosunu izle",
        },
        "price": {
            "h2": "Fiyat",
            "intro": "İlk 7 gün her şey açık. Sonrasında DiRT oyunları ücretsiz kalır; istersen yalnızca oynadığın oyunu, istersen hepsini alırsın.",
            "offers": [
                {"id": "free", "name": "Ücretsiz", "price": "{free}", "say": "DiRT ralli oyunları, süresiz.", "items": [
                    "DiRT Rally, DiRT Rally 2.0 ve DiRT 4",
                    "Gösterge, buton kutusu, direksiyon ve pedal olarak telefon",
                    "PC köprüsü, bütün oyunlar için",
                ]},
                {"id": "pack", "name": "Oyun paketi", "price": "{small} / {big}", "say": "Oynadığın oyun, eksiksiz.", "items": [
                    "Bir ailenin oyunları: F1 2019–25 tek pakettir",
                    "O oyunlarda uygulamanın yaptığı her şey: ayrıntılı paneller, bütün düzenler ve kendi düzenin, buton kutusu, direksiyon ya da uçuş kolu olarak telefon",
                    "Sonradan Pro'ya geçersen ödediğin tutar Pro'nun fiyatından düşülür",
                ]},
                {"id": "pro", "name": "Pro", "price": "{pro}", "say": "Bütün oyunlar, bugün ve sonrası.", "items": [
                    "{n_games} oyunun hepsi",
                    "Sonradan eklenen oyunlar dahil",
                    "Uygulamanın yaptığı her şey, her oyunda",
                ]},
            ],
            "packs_h": "Oyun paketleri",
            "packs_say": "Paketler tek tek alındığında {packs_sum} eder. Pro {pro}.",
            "each": "Tanesi {price}",
            "notes": [
                "Google Play üzerinden tek seferlik ödeme; abonelik yok.",
                "Paketin var, Pro mu istiyorsun? Pro'nun fiyatından paketlerine ödediğin düşülür.",
                "Fiyatlar ABD doları cinsindendir. Google Play fiyatı kendi para biriminde gösterir; ülkeye göre değişebilir.",
                "Satın alma uygulamanın içinde, Pro sayfasından yapılır.",
            ],
        },
        "faq": {
            "h2": "Sık sorulanlar",
            "items": [
                ("Direksiyon setim olması gerekiyor mu?", "Hayır. Telefon direksiyon ve pedal olabilir. Tır oyunları ve uçuş simülasyonları dışında bunun için bilgisayara küçük, ücretsiz bir sürücü (ViGEmBus) gerekir; kurulumu köprünün içindedir, Kur'a basınca başlar. Direksiyonun, pedalların ya da HOTAS'ın varsa uygulamaya bir kez söylersin; sürüşü onlara bırakır, gösterge ve buton kutusu sende kalır."),
                ("PlayStation ya da Xbox'ta çalışır mı?", "F1 2019–25, Forza Horizon 5, Assetto Corsa ve Project CARS 2'de telefon konsolun telemetrisini bilgisayar olmadan doğrudan okur. Konsolda yalnızca gösterge vardır; orada hiçbir şey tuşa basamaz."),
                ("Wi-Fi olmadan bağlanabilir miyim?", "Evet, kabloyla. Telefonu bilgisayara tak ve telefonun ayarlarından USB internet paylaşımını aç: uygulama bilgisayarı kablo üzerinden bulur ve yanına USB yazar. Her tablette USB internet paylaşımı bulunmaz."),
                ("iPhone sürümü var mı?", "Henüz yok. RaptorDash, Android telefon ve tabletlerde çalışır."),
                ("Windows köprü için uyarı verdi. Güvenli mi?", "Kurulum dosyası henüz kod imzalı değil; bu yüzden Windows SmartScreen ilk seferde uyarı gösterir. Ek bilgi'ye, sonra Yine de çalıştır'a bas. Her sürümün SHA-256 değeri yayınlanır; dosyayı onunla doğrulayabilirsin."),
                ("Köprü oyunumun ayarlarını değiştirir mi?", "Yalnızca gerekeni: oyunun telemetri çıkışını açar; birkaç oyunda kendi eklentisini ya da buton kutusunun ihtiyaç duyduğu tuşları ekler ve dokunduğu her dosyanın yanına yedek bırakır. Oyunlar penceresi bütün oyunları listeler; köprünün bir oyunun kendi tuş dosyasına eklediği tuşları oradaki Geri al düğmesiyle çıkarabilirsin."),
                ("Buton kutusunun tuşlarının gerçekten çalıştığını kontrol edebilir miyim?", "Evet. Köprüde her oyunun Tuşları denetle düğmesi vardır: kutunun her tuşu, oyunun kendi dosyasındaki karşılığıyla birlikte ve bir tuş neden devre dışıysa sebebiyle gösterilir."),
                ("Oyun paketi aldım. Sonradan Pro istersem?", "Yalnızca farkı ödersin: Pro'nun fiyatından paketlerine ödediğin düşülür. Aldığın hiçbir şey boşa gitmez."),
                ("Ne kadar hızlı?", "Telemetri kendi Wi-Fi ağın üzerinden saniyede 30 kez gelir. Arada bulut yoktur."),
                ("Hangi diller?", "Uygulamada, köprüde ve bu sitede Türkçe ve İngilizce."),
            ],
        },
        "download": {
            "h2": "RaptorDash'i edin",
            "bridge_h": "Windows için PC köprüsü",
            "bridge_p": "Ücretsiz. Windows 10 ve üzeri.",
            "bridge_btn": "Köprüyü indir",
            "releases": "Bütün sürümler ve doğrulama değerleri",
            "guide": "Adım adım kılavuz: kurulum ve kullanım",
            "app_h": "Android uygulaması",
            "app_p": "Google Play'de. İlk 7 gün bütün oyunlar açık.",
        },
        "footer": {"studio": "Bir ICSZ Studios projesi", "privacy": "Gizlilik", "terms": "Koşullar", "contact": "İletişim", "source": "Köprü GitHub'da",
                   "trademarks": "Oyun adları sahiplerinin ticari markalarıdır. RaptorDash bunların hiçbiriyle bağlantılı değildir ve onlar tarafından desteklenmemektedir."},
        "skip": "İçeriğe geç",
    },
}

# The games with recordings on the page (assets/clips/<id>-<clip>.mp4, cut by
# C:/dev/site-captures/cut.py). "accent" is that game's colour in the app's
# Cockpit 3D look; "cockpit" is the app's own name for its dashboard style.
# WHAT THINGS COST (decided 2026-12-10), in US dollars; a country's own price is
# set in the Play Console. Pro is every game. A pack is one FAMILY of games, as the app's
# catalogue groups them, at one of two prices; the free family (DiRT) has none. Moving from
# packs to Pro costs Pro's price less what the packs cost. The build stops if a family of the
# app's has no price here, so a game added to the app cannot reach the page without one.
PRO_PRICE = 9.99
PACK_BIG, PACK_SMALL = 4.99, 2.99
# family: (price, what the pack is called when it holds more than one game)
PACKS = {
    "f1": (PACK_BIG, {"en": "F1 2019 to 25", "tr": "F1 2019–25"}),
    "kunos": (PACK_BIG, {"en": "Assetto Corsa family", "tr": "Assetto Corsa ailesi"}),
    "scs": (PACK_BIG, {"en": "Euro Truck Simulator 2 + American Truck Simulator", "tr": "Euro Truck Simulator 2 + American Truck Simulator"}),
    "iracing": (PACK_BIG, None),
    "msfs": (PACK_BIG, None),
    "dcs": (PACK_BIG, None),
    "eawrc": (PACK_SMALL, None),
    "wrcpatch": (PACK_SMALL, {"en": "WRC 10 + WRC Generations", "tr": "WRC 10 + WRC Generations"}),
    "raceroom": (PACK_SMALL, None),
    "ams2": (PACK_SMALL, None),
    "forza": (PACK_SMALL, None),
    "beamng": (PACK_SMALL, None),
    "giants": (PACK_SMALL, None),
    "kartkraft": (PACK_SMALL, None),
}

REEL_GAMES = [
    {"id": "f1", "name": "F1 25", "cockpit": {"en": "Formula cockpit", "tr": "Formula kokpiti"}, "accent": "#D946EF"},
    {"id": "r3e", "name": "RaceRoom", "cockpit": {"en": "GT cockpit", "tr": "GT kokpiti"}, "accent": "#38BDF8"},
    {"id": "dr2", "name": "DiRT Rally 2.0", "cockpit": {"en": "Rally cockpit", "tr": "Ralli kokpiti"}, "accent": "#1FE08A"},
    {"id": "ets2", "name": "Euro Truck Simulator 2", "cockpit": {"en": "Truck cockpit", "tr": "Tır kokpiti"}, "accent": "#FFB224"},
    {"id": "bng", "name": "BeamNG.drive", "cockpit": {"en": "Road car cockpit", "tr": "Yol arabası kokpiti"}, "accent": "#FF6B2C"},
    # "rig": what the two devices are in this game, where the page's own line (wheel and pedals) does not fit
    # "kind": "flight" turns the headline and the drawing behind it to an aircraft's
    {"id": "msfs", "name": "Flight Simulator 2024", "cockpit": {"en": "Flight deck", "tr": "Uçuş güvertesi"}, "accent": "#818CF8", "kind": "flight",
     "rig": {"en": "Two devices at once: the tablet is the flight deck, the phone is the yoke and throttle.",
             "tr": "Aynı anda iki cihaz: tablet uçuş göstergesi, telefon lövye ve gaz kolu."}},
    {"id": "dcs", "name": "DCS World", "cockpit": {"en": "Flight deck", "tr": "Uçuş güvertesi"}, "accent": "#A3E635", "kind": "flight",
     "rig": {"en": "Two devices at once: the tablet is the flight deck and the cockpit's keys, the phone is the stick and throttle.",
             "tr": "Aynı anda iki cihaz: tablet uçuş göstergesi ve kokpit tuşları, telefon lövye ve gaz kolu."}},
]
