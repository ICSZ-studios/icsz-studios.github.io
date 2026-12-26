"""The privacy page's words, in each language.

EVERY SENTENCE HERE IS A CLAIM ABOUT WHAT THE CODE DOES, checked against the
app and the bridge on 2026-12-10, the app's manifest again on 2026-12-12
(VIBRATE added for the on-screen pedals) (the app's manifest and pubspec, the bridge's
Setup/, ButtonBox/, Net/ and its installer script). Change the code in one of
these ways and this page changes with it, BEFORE that build goes out:

  * the app gets a new permission or a package that talks to the internet
  * buying changes: today it is Google Play's sheet and nothing else, what is
    owned is asked of Play on the device and kept there, and no receipt goes to
    a server (there is none). The interest form the "Get Pro" button once
    opened left the app with Play Billing (2026-12-10).
  * the bridge makes any connection the user did not press a button for (today
    there are two buttons: the opentrack download and its own update)
  * the bridge writes into a game it did not write into before, or its
    uninstaller takes away more or less than "uninstall" says
  * the bridge changes a Windows setting it did not change before (2026-12-11:
    the "Fix" button puts a USB-tethered phone's network adapter last)
  * the site loads anything from another host, or sets a cookie

A part is (id, heading, [(question, [paragraph, ...]), ...]). A paragraph is
HTML of ours (links only); a list is a paragraph that is a Python list.
The page's address stays /privacy/: the Play listing points at it.
"""

UPDATED = {"en": "26 December 2026", "tr": "26 Aralık 2026"}

MLKIT = "https://developers.google.com/ml-kit/android-data-disclosure"
GOOGLE = "https://policies.google.com/privacy"
GITHUB = "https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement"

PRIVACY = {
    "en": {
        "lang_name": "English",
        "title": "Privacy — ICSZ Studios",
        "description": "RaptorDash collects no personal data. Game data travels between your own PC and your own phone, the camera picture used for head tracking never leaves the device, and this site sets no cookies.",
        "skip": "Skip to content",
        "nav": {"home": "Studio", "raptordash": "RaptorDash"},
        "h1": "Privacy",
        "covers": "RaptorDash, RaptorDash Bridge and this website",
        "updated": "Last updated {date}",
        "lead": "RaptorDash collects no personal data. There is no account, no sign-in, no advertising and no analytics of ours, and we run no server that the app or the bridge talks to.",
        "short": "In short",
        "short_items": [
            "Game data travels only between your own PC and your own phone, over your own network.",
            "The camera picture used for head tracking never leaves the phone.",
            "The bridge changes settings only in the simulators on your PC, and this page lists what it changes.",
            "This website sets no cookies and counts no visits.",
        ],
        "on_page": "On this page",
        "parts": [
            ("app", "The app on your phone or tablet", [
                ("Where the game's data goes", [
                    "The app shows what RaptorDash Bridge reads from the simulator running on your own PC. That data goes straight from the PC to the phone over your local network. It never reaches us, and nothing stores it anywhere else.",
                    "With a console there is no bridge: the game on the console sends its data to the phone itself, again over your local network.",
                ]),
                ("Keys, wheel, pedals and yoke", [
                    "The keys you touch on the button box, and the phone's steering, pedals and flight yoke, are sent to the bridge over the same network, and the bridge passes them to the game. They go nowhere else. The bridge keeps a short log of key presses on your PC for finding faults; it is described further down.",
                    "So that a stranger on your network cannot press keys, the bridge asks you before it takes them from a new device. For that the app tells the bridge a random identifier it made for itself and the device's model name. The bridge keeps both on your PC for the devices you allow; they never reach us, and <b>Forget devices</b> in the bridge removes them.",
                ]),
                ("Head tracking and the camera", [
                    "Head tracking works in Euro Truck Simulator 2 and American Truck Simulator, and it is off until you switch it on. While it is on and the dashboard is open, the app uses the front camera to find your face. The picture is processed on the device and is never stored or sent anywhere. Only the angles of your head (left and right, up and down, tilt) go to the bridge on your PC.",
                    f"The face detection is Google's ML Kit, running on the device. Like other apps that use it, ML Kit sends Google diagnostic information about how the library performs: the device model and Android version, the app's name and version, an identifier for the installation that is not meant to identify you or your device, and performance figures such as processing time and error codes. It does not send the camera picture. Google describes this in its <a href=\"{MLKIT}\" rel=\"noopener\">ML Kit data disclosure</a>.",
                ]),
                ("What the app keeps on the device", [
                    "Your settings: language, units, the layouts and key pages you made, how the wheel and yoke feel. The address of the PC you last connected to, so it can reconnect. The day the app was first opened, which is how the trial is counted, and what Google Play last said you have bought.",
                    "All of it stays in the app's own storage and goes when you remove the app. If Android's backup is switched on for your device, Android may include these settings in the backup it keeps in your Google account; we have no access to that.",
                ]),
                ("Buying a game pack or Pro", [
                    "Buying is done on Google Play's own sheet, with your Google account. We never see your name, your card or any other payment detail; Google is the seller's counter here and its own privacy policy covers it.",
                    "Each time it starts, the app asks Google Play on the device what your account has bought from it, so that a purchase made on your tablet is there on your phone, and keeps the answer on the device. It sends that to nobody: there is no server of ours to send it to.",
                ]),
                ("Permissions", [
                    "The app uses the network to find and reach the bridge, and keeps the screen and the Wi-Fi awake while a dashboard is open. It asks for the camera only for head tracking, and only when you switch head tracking on. It reads the motion sensor when you steer or fly by tilting the phone, and it may vibrate the phone as you press the pedals on the screen.",
                    "It asks for nothing else: no location, no contacts, no microphone, no files.",
                ]),
            ]),
            ("bridge", "The bridge on your PC", [
                ("What it reads", [
                    "The telemetry of the simulators it supports, while they run. Most games publish it themselves; for a few the bridge reads it through a small plugin or mod inside the game.",
                    "To know which game is open and where it is installed, it looks at the list of running programs and at the games' entries in Steam, Epic and the Windows registry. To lay out the button box it reads the game's own key-binding files. It reads nothing else on your computer.",
                ]),
                ("What it changes in your games", [
                    [
                        "It switches on a game's telemetry in that game's own settings file, so the game starts sending data. It does this by itself for each supported game it finds on your PC, shortly after it starts, and names the games in its window.",
                        "For the button box it may add keys to a game's own controls where an action has none.",
                        "In Euro Truck Simulator 2 and American Truck Simulator it puts two plugins in the game's plugins folder: the open-source telemetry plugin by RenCloud and our own input plugin.",
                        "In BeamNG.drive and Farming Simulator 25 it adds a mod of ours to the game's mods folder.",
                        "In DCS World it adds a script of ours to your Saved Games folder and one line to Export.lua.",
                        "For the older WRC games (WRC 7 to 10) it can install the community telemetry patch, if you downloaded that patch yourself and gave it to the bridge. The patch replaces one of the game's files; the original is kept beside it.",
                    ],
                    "Before it changes a settings or key file the game already had, it keeps a backup copy beside it, with a name ending in .bak. Microsoft Flight Simulator is reached through the simulator's own SimConnect interface and gets no files.",
                    "While you play, the bridge presses keyboard keys for the button box, and only while the game is the window in front.",
                ]),
                ("What it may add to Windows", [
                    [
                        "A virtual game controller, for games that take the phone's wheel that way. It needs the open-source ViGEmBus driver. The bridge carries that driver's installer and runs it only when you ask; Windows asks for your consent first.",
                        "For head tracking it writes a profile for opentrack, and if you ask it to, downloads opentrack's installer from opentrack's official GitHub release.",
                        "A Windows Firewall rule for itself, when you press the button for it; Windows asks for your consent first.",
                        "A lower priority for the network adapter of a phone connected with USB tethering, when you press the button for it, so that your PC's internet does not go through the phone; Windows asks for your consent first.",
                        "An entry that starts it with Windows, only if you switch that on.",
                    ],
                ]),
                ("What it keeps", [
                    "Its settings, and a short log of the button-box keys it pressed: the time, the key, whether it worked and the name of the program that was in front. Both are in a RaptorDash folder in your own Windows profile. The log starts over when it reaches half a megabyte, and it is never sent anywhere.",
                ]),
                ("The network", [
                    "The bridge serves your phone on your local network, listens there for the packets games send, and announces itself with the PC's name and local address so the app can find it.",
                    "By itself the bridge never connects to the internet: no update check in the background, no statistics, no crash reports. It goes online in two cases, each only when you press the button for it: the opentrack download above, and \"Is there a new one?\" in its window, which asks GitHub whether a newer bridge is out and, if you say so, downloads its installer from there.",
                ]),
                ("Uninstalling", [
                    "Uninstalling removes the bridge, its settings and log, its start-with-Windows entry, its input plugin in the truck games, its opentrack profile, and its script and line in DCS World.",
                    "It leaves the rest in place: the telemetry settings and keys it added in your games (the .bak copies are beside them), the telemetry plugin in the truck games, which other tools use too, the mods in BeamNG.drive and Farming Simulator 25, the WRC patch, the firewall rule, the lowered priority of a tethered phone's adapter, and the ViGEmBus driver and opentrack, which have their own entries in Windows' list of installed apps.",
                ]),
            ]),
            ("site", "This website", [
                ("Visiting", [
                    "The site sets no cookies, counts no visits and shows no advertising. Its fonts, scripts and videos come from the site itself; nothing is loaded from another company's servers. The RaptorDash page remembers the game you picked until you close the tab, in your browser only.",
                    f"The site is hosted on GitHub Pages, and the bridge's installer is downloaded from GitHub. Like any host, GitHub receives the IP address of each request; its <a href=\"{GITHUB}\" rel=\"noopener\">privacy statement</a> says what it does with it. Links to YouTube open YouTube; nothing of YouTube's loads before you follow one.",
                ]),
                ("Writing to us", [
                    "If you write to us we receive your email address and whatever you tell us, and we use them only to answer you. Mail to our address is forwarded by Cloudflare to a Gmail inbox.",
                ]),
            ]),
            ("children", "Children", [
                (None, ["RaptorDash is not directed at children and collects no data from anyone, including children."]),
            ]),
            ("changes", "Changes", [
                (None, [
                    "If any of this changes, for instance if an analytics tool were ever added, this page is updated before that version is released.",
                    [
                        "10 December 2026: rewritten for the button box, the wheel and the flight yoke in every supported game and for consoles; lists what the bridge does in each game and what stays after uninstalling; adds buying through Google Play and this website.",
                        "28 October 2026: added the button box, driving with the phone and head tracking.",
                    ],
                ]),
            ]),
        ],
        "contact": "Contact",
        "contact_say": "Questions about any of this:",
        "footer": {"privacy": "Privacy", "terms": "Terms", "contact": "Contact", "youtube": "YouTube"},
    },
    "tr": {
        "lang_name": "Türkçe",
        "title": "Gizlilik — ICSZ Studios",
        "description": "RaptorDash kişisel veri toplamaz. Oyun verisi kendi bilgisayarınla kendi telefonun arasında gider, kafa takibinde kullanılan kamera görüntüsü cihazdan çıkmaz ve bu site çerez kullanmaz.",
        "skip": "İçeriğe geç",
        "nav": {"home": "Stüdyo", "raptordash": "RaptorDash"},
        "h1": "Gizlilik",
        "covers": "RaptorDash, RaptorDash Bridge ve bu site",
        "updated": "Son güncelleme: {date}",
        "lead": "RaptorDash kişisel veri toplamaz. Hesap yok, giriş yok, reklam yok, bize ait bir analiz aracı yok; uygulamanın ya da köprünün bağlandığı bir sunucumuz da yok.",
        "short": "Kısaca",
        "short_items": [
            "Oyun verisi yalnızca kendi bilgisayarınla kendi telefonun arasında, kendi ağın üzerinden gider.",
            "Kafa takibinde kullanılan kamera görüntüsü telefondan çıkmaz.",
            "Köprü yalnızca bilgisayarındaki simülasyonların ayarlarını değiştirir; neyi değiştirdiği bu sayfada yazıyor.",
            "Bu site çerez kullanmaz, ziyaret saymaz.",
        ],
        "on_page": "Bu sayfada",
        "parts": [
            ("app", "Telefonundaki ya da tabletindeki uygulama", [
                ("Oyun verisi nereye gider", [
                    "Uygulama, RaptorDash Bridge'in kendi bilgisayarında çalışan simülasyondan okuduğu veriyi gösterir. Bu veri yerel ağın üzerinden bilgisayardan doğrudan telefona gider. Bize ulaşmaz, başka hiçbir yerde de saklanmaz.",
                    "Konsolda köprü yoktur: konsoldaki oyun verisini yine yerel ağın üzerinden doğrudan telefona gönderir.",
                ]),
                ("Tuşlar, direksiyon, pedallar ve uçuş kolu", [
                    "Buton kutusunda dokunduğun tuşlar ile telefonun direksiyonu, pedalları ve uçuş kolu aynı ağ üzerinden köprüye gönderilir, köprü de bunları oyuna iletir. Başka hiçbir yere gitmezler. Köprü, arıza bulmak için tuş basışlarının kısa bir kaydını bilgisayarında tutar; aşağıda anlatılıyor.",
                    "Ağındaki bir yabancı tuşlara basamasın diye köprü yeni bir cihazdan tuş almadan önce sana sorar. Bunun için uygulama köprüye kendisi için ürettiği rastgele bir kimlik ile cihazın model adını söyler. Köprü izin verdiğin cihazlar için ikisini bilgisayarında tutar; bize ulaşmazlar, köprüdeki <b>Cihazları unut</b> düğmesi onları siler.",
                ]),
                ("Kafa takibi ve kamera", [
                    "Kafa takibi Euro Truck Simulator 2 ve American Truck Simulator'da çalışır ve sen açana kadar kapalıdır. Açıkken ve gösterge ekranı açıkken uygulama yüzünü bulmak için ön kamerayı kullanır. Görüntü cihazın içinde işlenir; saklanmaz, hiçbir yere gönderilmez. Bilgisayarındaki köprüye yalnızca başının açıları (sağ-sol, yukarı-aşağı, yana eğim) gider.",
                    f"Yüz algılama, cihazın içinde çalışan Google ML Kit'tir. Onu kullanan diğer uygulamalarda olduğu gibi ML Kit, kütüphanenin nasıl çalıştığına dair tanılama bilgisini Google'a gönderir: cihaz modeli ve Android sürümü, uygulamanın adı ve sürümü, seni ya da cihazını tanımlamak için tasarlanmamış bir kurulum kimliği ve işlem süresi, hata kodu gibi performans değerleri. Kamera görüntüsünü göndermez. Google bunu <a href=\"{MLKIT}\" rel=\"noopener\">ML Kit veri açıklamasında</a> anlatır.",
                ]),
                ("Uygulama cihazda ne saklar", [
                    "Ayarların: dil, birimler, yaptığın düzenler ve tuş sayfaları, direksiyonun ve uçuş kolunun hissi. Yeniden bağlanabilmek için en son bağlandığın bilgisayarın adresi. Deneme süresinin sayıldığı, uygulamanın ilk açıldığı gün ve Google Play'in en son bildirdiği satın alımların.",
                    "Hepsi uygulamanın kendi deposunda durur ve uygulamayı kaldırınca silinir. Cihazında Android yedeklemesi açıksa Android bu ayarları Google hesabındaki yedeğe ekleyebilir; bizim o yedeğe erişimimiz yoktur.",
                ]),
                ("Oyun paketi ya da Pro satın alma", [
                    "Satın alma, Google hesabınla Google Play'in kendi ekranında yapılır. Adını, kartını ya da başka bir ödeme bilgini hiçbir zaman görmeyiz; kasada duran Google'dır ve bu işlem için onun gizlilik politikası geçerlidir.",
                    "Uygulama her açılışta, cihazdaki Google Play'e hesabının ondan ne satın aldığını sorar; böylece tablette yaptığın satın alma telefonunda da görünür. Cevabı cihazda saklar. Bunu kimseye göndermez: göndereceği bir sunucumuz yok.",
                ]),
                ("İzinler", [
                    "Uygulama köprüyü bulmak ve ona ulaşmak için ağı kullanır; gösterge ekranı açıkken ekranı ve Wi-Fi'yi uyanık tutar. Kamerayı yalnızca kafa takibi için, yalnızca sen kafa takibini açtığında ister. Telefonu eğerek sürdüğünde ya da uçtuğunda hareket sensörünü okur; ekrandaki pedallara bastığında telefonu titretebilir.",
                    "Başka hiçbir şey istemez: konum yok, kişiler yok, mikrofon yok, dosyalar yok.",
                ]),
            ]),
            ("bridge", "Bilgisayarındaki köprü", [
                ("Ne okur", [
                    "Desteklediği simülasyonların telemetrisini, onlar çalışırken. Oyunların çoğu bunu kendisi yayınlar; birkaçında köprü, oyunun içindeki küçük bir eklenti ya da mod üzerinden okur.",
                    "Hangi oyunun açık olduğunu ve nereye kurulduğunu bilmek için çalışan programların listesine ve oyunların Steam, Epic ve Windows kayıt defterindeki kayıtlarına bakar. Buton kutusunu dizmek için oyunun kendi tuş atama dosyalarını okur. Bilgisayarında başka hiçbir şeyi okumaz.",
                ]),
                ("Oyunlarında ne değiştirir", [
                    [
                        "Oyunun veri göndermeye başlaması için, o oyunun kendi ayar dosyasında telemetriyi açar. Bunu bilgisayarında bulduğu, desteklenen her oyun için açıldıktan kısa süre sonra kendiliğinden yapar ve ayarladığı oyunları penceresinde adlarıyla yazar.",
                        "Buton kutusu için, tuşu olmayan bir işleve oyunun kendi kontrollerinde tuş ekleyebilir.",
                        "Euro Truck Simulator 2 ve American Truck Simulator'da oyunun eklenti klasörüne iki eklenti koyar: RenCloud'un açık kaynaklı telemetri eklentisi ve bizim giriş eklentimiz.",
                        "BeamNG.drive ve Farming Simulator 25'te oyunun mod klasörüne bizim bir modumuzu ekler.",
                        "DCS World'de Saved Games klasörüne bizim bir betiğimizi, Export.lua dosyasına da tek bir satır ekler.",
                        "Eski WRC oyunlarında (WRC 7'den 10'a) topluluğun telemetri yamasını kurabilir; bunun için yamayı senin indirip köprüye vermiş olman gerekir. Yama oyunun bir dosyasının yerine geçer; asıl dosya yanında saklanır.",
                    ],
                    "Oyunda zaten bulunan bir ayar ya da tuş dosyasını değiştirmeden önce, yanına adı .bak ile biten bir yedeğini bırakır. Microsoft Flight Simulator'a simülasyonun kendi SimConnect arayüzünden ulaşılır; oraya dosya konmaz.",
                    "Sen oynarken köprü buton kutusu için klavye tuşlarına basar; bunu yalnızca oyun öndeki pencereyken yapar.",
                ]),
                ("Windows'a ne ekleyebilir", [
                    [
                        "Telefonun direksiyonunu bu yolla alan oyunlar için sanal bir oyun kumandası. Bunun için açık kaynaklı ViGEmBus sürücüsü gerekir. Köprü bu sürücünün kurucusunu yanında taşır ve yalnızca sen isteyince çalıştırır; Windows önce onayını ister.",
                        "Kafa takibi için opentrack'e bir profil yazar; istersen opentrack'in kurucusunu opentrack'in resmi GitHub sürümünden indirir.",
                        "Düğmesine bastığında kendisi için bir Windows Güvenlik Duvarı kuralı; Windows önce onayını ister.",
                        "Düğmesine bastığında, USB internet paylaşımıyla bağlı telefonun ağ kartına daha düşük bir öncelik; böylece bilgisayarının interneti telefonun üzerinden gitmez. Windows önce onayını ister.",
                        "Windows ile birlikte başlamasını sağlayan bir kayıt, yalnızca sen bunu açarsan.",
                    ],
                ]),
                ("Ne saklar", [
                    "Ayarlarını ve bastığı buton kutusu tuşlarının kısa bir kaydını: saat, tuş, işe yarayıp yaramadığı ve o anda önde olan programın adı. İkisi de kendi Windows profilindeki bir RaptorDash klasöründedir. Kayıt yarım megabayta ulaşınca baştan başlar ve hiçbir yere gönderilmez.",
                ]),
                ("Ağ", [
                    "Köprü telefonuna yerel ağın üzerinden hizmet verir, oyunların gönderdiği paketleri orada dinler ve uygulama onu bulabilsin diye kendini bilgisayarın adı ve yerel adresiyle duyurur.",
                    "Köprü kendiliğinden internete hiç bağlanmaz: arka planda güncelleme denetimi yok, istatistik yok, çökme raporu yok. İnternete iki durumda çıkar, ikisinde de yalnızca sen düğmesine bastığında: yukarıdaki opentrack indirmesi ve penceresindeki \"Yeni sürüm var mı?\" düğmesi. O düğme GitHub'a daha yeni bir köprü çıkıp çıkmadığını sorar, sen istersen kurucusunu oradan indirir.",
                ]),
                ("Kaldırma", [
                    "Kaldırdığında köprünün kendisi, ayarları ve kaydı, Windows ile başlama kaydı, tır oyunlarındaki giriş eklentisi, opentrack profili ve DCS World'deki betiği ile satırı silinir.",
                    "Gerisi yerinde kalır: oyunlarına eklediği telemetri ayarları ve tuşlar (.bak yedekleri yanlarındadır), tır oyunlarındaki telemetri eklentisi (başka araçlar da onu kullanır), BeamNG.drive ve Farming Simulator 25'teki modlar, WRC yaması, güvenlik duvarı kuralı, kabloyla bağlı telefonun ağ kartına verilen düşük öncelik, ve Windows'un yüklü uygulamalar listesinde kendi kayıtları olan ViGEmBus sürücüsü ile opentrack.",
                ]),
            ]),
            ("site", "Bu site", [
                ("Ziyaret", [
                    "Site çerez kullanmaz, ziyaret saymaz, reklam göstermez. Yazı tipleri, betikleri ve videoları sitenin kendisinden gelir; başka bir şirketin sunucusundan hiçbir şey yüklenmez. RaptorDash sayfası seçtiğin oyunu, sekmeyi kapatana kadar yalnızca kendi tarayıcında hatırlar.",
                    f"Site GitHub Pages'te barınır, köprünün kurucusu da GitHub'dan iner. Her barındırıcı gibi GitHub da her isteğin IP adresini alır; onunla ne yaptığını <a href=\"{GITHUB}\" rel=\"noopener\">gizlilik bildiriminde</a> anlatır. YouTube bağlantıları YouTube'u açar; sen birine tıklamadan YouTube'dan hiçbir şey yüklenmez.",
                ]),
                ("Bize yazarsan", [
                    "Bize yazarsan e-posta adresin ve anlattıkların bize ulaşır; bunları yalnızca sana cevap vermek için kullanırız. Adresimize gelen postayı Cloudflare bir Gmail kutusuna iletir.",
                ]),
            ]),
            ("children", "Çocuklar", [
                (None, ["RaptorDash çocuklara yönelik değildir ve çocuklar dahil hiç kimseden veri toplamaz."]),
            ]),
            ("changes", "Değişiklikler", [
                (None, [
                    "Bunlardan biri değişirse, örneğin bir gün bir analiz aracı eklenirse, bu sayfa o sürüm yayınlanmadan önce güncellenir.",
                    [
                        "10 Aralık 2026: buton kutusu, direksiyon ve uçuş kolu desteklenen bütün oyunlar ve konsollar için yeniden yazıldı; köprünün her oyunda ne yaptığı ve kaldırınca neyin kaldığı eklendi; Google Play üzerinden satın alma ve bu site eklendi.",
                        "28 Ekim 2026: buton kutusu, telefonla sürüş ve kafa takibi eklendi.",
                    ],
                ]),
            ]),
        ],
        "contact": "İletişim",
        "contact_say": "Bunlarla ilgili soruların için:",
        "footer": {"privacy": "Gizlilik", "terms": "Koşullar", "contact": "İletişim", "youtube": "YouTube"},
    },
}
