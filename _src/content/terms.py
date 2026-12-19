"""The terms page's words, in each language.

A DRAFT UNTIL THE OWNER HAS HAD IT READ (a lawyer or the accountant) AND SAYS
PUBLISH. Its address, /terms/, goes into the Play Console's per-app trader
declaration ("Hizmet Şartları URL'si") once it is live.

EVERY SENTENCE ABOUT WHAT IS SOLD IS A CLAIM ABOUT THE APP, checked against
lib/data/store.dart and lib/data/entitlements.dart on 2026-12-19:

  * a fresh install has everything for 7 days (Entitlements.trialDays)
  * after that the DiRT rally family stays free (GameCatalog.freeFamilyId)
  * a pack opens one family: the games it lists on the day of purchase; a later
    title of that family may be added free or sold as a small add-on (owner's
    call, 2026-12-19, nothing decided), Pro opens every game incl. later ones
  * Pro after packs costs Pro less what the packs cost (the *_after_* products)
  * one-time products only, bought on Google Play's sheet, owned by the Google
    account; no account or server of ours

Change one of those in the app and this page changes with it.

Same shape as content/privacy.py: a part is (id, heading, [(question,
[paragraph, ...]), ...]); a paragraph is HTML of ours (links only); a list is
a paragraph that is a Python list.
"""

UPDATED = {"en": "19 December 2026", "tr": "19 Aralık 2026"}

PLAY_REFUNDS = "https://support.google.com/googleplay/answer/2479637"

TERMS = {
    "en": {
        "lang_name": "English",
        "title": "Terms — ICSZ Studios",
        "description": "The terms for using RaptorDash and RaptorDash Bridge: one payment and no subscription, a 7-day trial of everything, refunds through Google Play.",
        "skip": "Skip to content",
        "nav": {"home": "Studio", "raptordash": "RaptorDash"},
        "h1": "Terms",
        "covers": "RaptorDash and RaptorDash Bridge",
        "updated": "Last updated {date}",
        "lead": "RaptorDash is paid for once, with no subscription and no account of ours. These are the terms for using the app and the PC bridge.",
        "short": "In short",
        "short_items": [
            "Everything is open for the first 7 days, so you can try it with your own game before paying.",
            "A game pack or Pro is one payment. It belongs to your Google account, not to one device.",
            "Refunds go through Google Play.",
            "A game's update can break a feature. We fix what we can, and we cannot promise that every game stays supported for ever.",
        ],
        "on_page": "On this page",
        "parts": [
            ("about", "What these terms cover", [
                (None, [
                    "RaptorDash is an app for Android phones and tablets. RaptorDash Bridge is the free Windows program that reads your simulator and passes its data to the app. Both are made by ICSZ Studios, in Türkiye.",
                    "By installing or using either of them you agree to these terms. If you do not agree, do not use them. If the law of your country says you are too young to agree to this yourself, a parent or guardian has to agree for you.",
                    "What happens to data is on the <a href=\"{privacy}\">privacy page</a>.",
                ]),
            ]),
            ("buying", "What is free and what you can buy", [
                ("The trial", [
                    "A new install has everything open for 7 days, in every supported game. The trial is there so that you can check the app with your own PC, your own network and your own game before you pay anything.",
                ]),
                ("Free", [
                    "After the trial the DiRT rally games (DiRT Rally, DiRT Rally 2.0 and DiRT 4) stay free, with the dashboard, the button box and the phone as a wheel. The bridge is free for every game. The demo inside the app is free as well.",
                ]),
                ("Game packs and Pro", [
                    "A game pack opens the games of one family, with everything the app does in them. The app lists the games of each pack before you buy it.",
                    "A pack is the games it lists on the day you buy it. The fixes we make when one of those games is updated cost nothing extra. A new game that comes out later in the same family, such as next year's title in a series, is not part of a pack you already own by itself: we may add it to the pack at no charge, or offer it as a small add-on of its own.",
                    "Pro opens every game the app supports, and the games we add later are included with nothing more to pay.",
                    "If you own game packs and move to Pro, what those packs cost comes off Pro's price.",
                ]),
                ("How buying works", [
                    "You buy on Google Play, with your Google account. Each purchase is a single payment; nothing renews and there is no subscription.",
                    "What you have bought belongs to the Google account that bought it. It is there on every Android device signed in to that account on Google Play, and Google restores it by itself after a reinstall or on a new phone. It cannot be moved to another account.",
                    "Google Play shows the price in your currency, with the taxes of your country, before you confirm. Prices can differ from country to country and we can change them for later purchases; what you have already bought stays yours at no further cost.",
                ]),
            ]),
            ("refunds", "Refunds", [
                (None, [
                    f"Google Play takes the payment, so refunds go through Google Play and its <a href=\"{PLAY_REFUNDS}\" rel=\"noopener\">refund rules</a>. For the first 48 hours after a purchase you can ask Google for a refund yourself.",
                    "After that, write to us at the address below with the order number from Google's receipt and what is going wrong. We answer every message. We first try to put the problem right; if the app does not do what this site says it does in your game and we cannot put that right, we refund the purchase through Google Play.",
                    "Nothing here takes away a right to withdraw or to a refund that the consumer law of your country gives you.",
                ]),
            ]),
            ("use", "Using it", [
                ("What you may do", [
                    "You may use the app on your own devices and the bridge on your own PCs, for yourself.",
                    "You may not sell, rent or pass on copies of them, get around the checks that open paid parts, or present them as your own work. You may take them apart only as far as the law of your country allows regardless of these terms.",
                ]),
                ("The rules of your games", [
                    "RaptorDash reads what a simulator sends out and presses keys and moves controls for you. Some games, leagues and competitions have their own rules about tools like this. Following them is up to you.",
                ]),
                ("Not in a real vehicle", [
                    "RaptorDash is for simulators. Do not use it while driving a real vehicle or flying a real aircraft, and never as an instrument for either.",
                ]),
            ]),
            ("bridge", "The bridge and your PC", [
                (None, [
                    "To make a game send its data and accept the phone's keys, the bridge changes settings in that game on your PC, and for a few games it adds a small plugin or mod. The <a href=\"{privacy}#bridge\">privacy page</a> lists what it changes, game by game, and what its uninstaller removes. Where it edits a settings file it leaves a backup beside it.",
                    "Two things the bridge can set up for you are other people's software, under their own licences: the ViGEmBus driver, for the virtual game controller, and opentrack, for head tracking. They are installed only when you press the button for them.",
                ]),
            ]),
            ("games", "Games and compatibility", [
                (None, [
                    "RaptorDash is not affiliated with or endorsed by the makers of any game. Game names are trademarks of their owners.",
                    "What the app can show and do in a game depends on what that game sends out and accepts, and that differs from game to game. The site and the app say what works in each one.",
                    "A game's update, or a change in Windows or Android, can stop a feature working. We fix such things where we can. We cannot promise that every game, or every feature in a game, stays supported for ever.",
                ]),
            ]),
            ("liability", "No warranty, and our liability", [
                (None, [
                    "The app and the bridge are provided as they are. We work to keep them correct, but we do not promise that they are free of faults or that they will run without interruption on every device, PC and network.",
                    "As far as the law allows, we are not liable for indirect loss, such as a lost race, lost progress in a game or lost time, and our total liability to you is limited to what you paid us for RaptorDash.",
                    "This does not limit liability that the law does not allow to be limited, and it does not take away the rights you have as a consumer in your country.",
                ]),
            ]),
            ("changes", "Changes and the law that applies", [
                (None, [
                    "If these terms change, the new text is put on this page with its date before it applies. A change does not take away what you have already bought.",
                    "These terms are governed by the law of Türkiye. If you are a consumer, the protections that the law of the country you live in gives you, and its courts, remain open to you.",
                ]),
            ]),
        ],
        "contact": "Contact",
        "contact_say": "Questions about these terms, or about a purchase:",
        "footer": {"privacy": "Privacy", "terms": "Terms", "contact": "Contact", "youtube": "YouTube"},
    },
    "tr": {
        "lang_name": "Türkçe",
        "title": "Kullanım koşulları — ICSZ Studios",
        "description": "RaptorDash ve RaptorDash Köprü'nün kullanım koşulları: tek ödeme, abonelik yok, 7 gün her şeyi deneme, iadeler Google Play üzerinden.",
        "skip": "İçeriğe geç",
        "nav": {"home": "Stüdyo", "raptordash": "RaptorDash"},
        "h1": "Kullanım koşulları",
        "covers": "RaptorDash ve RaptorDash Köprü",
        "updated": "Son güncelleme: {date}",
        "lead": "RaptorDash'in parası bir kez ödenir; abonelik yok, bizde açılan bir hesap yok. Uygulamayı ve bilgisayardaki köprüyü kullanmanın koşulları bunlar.",
        "short": "Kısaca",
        "short_items": [
            "İlk 7 gün her şey açık; ödemeden önce kendi oyununla deneyebilirsin.",
            "Oyun paketi ya da Pro tek ödemedir. Tek bir cihaza değil, Google hesabına aittir.",
            "İadeler Google Play üzerinden yapılır.",
            "Bir oyunun güncellemesi bir özelliği bozabilir. Düzeltebildiğimizi düzeltiriz; her oyunun sonsuza kadar destekleneceğine söz veremeyiz.",
        ],
        "on_page": "Bu sayfada",
        "parts": [
            ("about", "Bu koşullar neyi kapsar", [
                (None, [
                    "RaptorDash, Android telefon ve tabletler için bir uygulamadır. RaptorDash Köprü, simülasyonunu okuyup verisini uygulamaya ileten ücretsiz Windows programıdır. İkisini de Türkiye'deki ICSZ Studios yapar.",
                    "Bunlardan birini kurarak ya da kullanarak bu koşulları kabul etmiş olursun. Kabul etmiyorsan kullanma. Ülkenin hukukuna göre bunu kendi başına kabul edemeyecek yaştaysan, senin yerine velin ya da vasin kabul etmelidir.",
                    "Verilere ne olduğu <a href=\"{privacy}\">gizlilik sayfasında</a> yazar.",
                ]),
            ]),
            ("buying", "Ne ücretsiz, ne satın alınır", [
                ("Deneme", [
                    "Yeni kurulumda, desteklenen bütün oyunlarda her şey 7 gün açıktır. Deneme, para ödemeden önce uygulamayı kendi bilgisayarın, kendi ağın ve kendi oyununla sınayabilmen içindir.",
                ]),
                ("Ücretsiz", [
                    "Denemeden sonra DiRT ralli oyunları (DiRT Rally, DiRT Rally 2.0 ve DiRT 4) gösterge, buton kutusu ve telefondan direksiyonla ücretsiz kalır. Köprü bütün oyunlar için ücretsizdir. Uygulamanın içindeki demo da ücretsizdir.",
                ]),
                ("Oyun paketleri ve Pro", [
                    "Bir oyun paketi tek bir oyun ailesinin oyunlarını, uygulamanın o oyunlarda yaptığı her şeyle açar. Uygulama her paketin oyunlarını satın almadan önce listeler.",
                    "Paket, satın aldığın gün listelediği oyunlardır. Bu oyunlardan biri güncellendiğinde yaptığımız düzeltmeler için ayrıca ücret alınmaz. Aynı aileye sonradan çıkan yeni bir oyun (örneğin bir serinin ertesi yılki oyunu), sahip olduğun pakete kendiliğinden dahil değildir: onu pakete ücretsiz ekleyebilir ya da küçük, ayrı bir ek paket olarak sunabiliriz.",
                    "Pro, uygulamanın desteklediği bütün oyunları açar; sonradan eklediğimiz oyunlar da ek ücret olmadan buna dahildir.",
                    "Oyun paketin varken Pro'ya geçersen, o paketlere ödediğin tutar Pro'nun fiyatından düşülür.",
                ]),
                ("Satın alma nasıl işler", [
                    "Satın alma Google Play'de, Google hesabınla yapılır. Her satın alma tek bir ödemedir; hiçbir şey yenilenmez, abonelik yoktur.",
                    "Satın aldığın şey, satın alan Google hesabına aittir. Google Play'de o hesapla açık olan her Android cihazda geçerlidir; yeniden kurulumda ya da yeni telefonda Google onu kendiliğinden geri yükler. Başka bir hesaba aktarılamaz.",
                    "Google Play, onaylamandan önce fiyatı kendi para biriminle ve ülkenin vergileriyle gösterir. Fiyatlar ülkeden ülkeye değişebilir ve sonraki satın almalar için fiyatı değiştirebiliriz; satın almış olduğun şey ek bir ücret olmadan senin kalır.",
                ]),
            ]),
            ("refunds", "İade", [
                (None, [
                    f"Ödemeyi Google Play aldığı için iadeler de Google Play üzerinden, onun <a href=\"{PLAY_REFUNDS}\" rel=\"noopener\">iade kurallarına</a> göre yapılır. Satın almadan sonraki ilk 48 saatte iadeyi Google'dan kendin isteyebilirsin.",
                    "Sonrasında, Google'ın makbuzundaki sipariş numarasıyla ve neyin ters gittiğini anlatarak aşağıdaki adrese yaz. Her mesaja yanıt veririz. Önce sorunu çözmeye çalışırız; uygulama bu sitede yazanı senin oyununda yapmıyorsa ve bunu düzeltemiyorsak, satın almanı Google Play üzerinden iade ederiz.",
                    "Buradaki hiçbir şey, ülkenin tüketici hukukunun sana tanıdığı cayma ya da iade hakkını ortadan kaldırmaz.",
                ]),
            ]),
            ("use", "Kullanım", [
                ("Neler yapabilirsin", [
                    "Uygulamayı kendi cihazlarında, köprüyü kendi bilgisayarlarında, kendin için kullanabilirsin.",
                    "Kopyalarını satamaz, kiralayamaz ya da başkasına dağıtamazsın; ücretli bölümleri açan denetimleri aşamazsın; onları kendi işin gibi sunamazsın. İç yapılarını, ancak ülkenin hukukunun bu koşullardan bağımsız olarak izin verdiği ölçüde inceleyebilirsin.",
                ]),
                ("Oyunlarının kuralları", [
                    "RaptorDash bir simülasyonun dışarı verdiğini okur, senin yerine tuşlara basar ve kumandaları oynatır. Bazı oyunların, liglerin ve yarışmaların bu tür araçlar için kendi kuralları vardır. Onlara uymak senin sorumluluğundadır.",
                ]),
                ("Gerçek araçta değil", [
                    "RaptorDash simülasyonlar içindir. Gerçek bir araç sürerken ya da gerçek bir hava aracı uçururken kullanma; ikisi için de asla gösterge olarak kullanma.",
                ]),
            ]),
            ("bridge", "Köprü ve bilgisayarın", [
                (None, [
                    "Bir oyunun verisini göndermesi ve telefonun tuşlarını kabul etmesi için köprü, bilgisayarındaki o oyunun ayarlarını değiştirir; birkaç oyunda küçük bir eklenti ya da mod ekler. Neyi değiştirdiği ve kaldırıcısının neyi sildiği <a href=\"{privacy}#bridge\">gizlilik sayfasında</a> oyun oyun yazar. Bir ayar dosyasını düzenlediğinde yanına yedeğini bırakır.",
                    "Köprünün senin için kurabildiği iki şey başkalarının yazılımıdır ve kendi lisanslarına tabidir: sanal oyun kumandası için ViGEmBus sürücüsü ve kafa takibi için opentrack. Bunlar yalnızca sen düğmesine bastığında kurulur.",
                ]),
            ]),
            ("games", "Oyunlar ve uyumluluk", [
                (None, [
                    "RaptorDash hiçbir oyunun yapımcısıyla bağlantılı değildir ve onlar tarafından desteklenmez. Oyun adları sahiplerinin ticari markalarıdır.",
                    "Uygulamanın bir oyunda neyi gösterip neyi yapabildiği, o oyunun dışarı ne verdiğine ve neyi kabul ettiğine bağlıdır; bu da oyundan oyuna değişir. Her oyunda neyin çalıştığı sitede ve uygulamada yazar.",
                    "Bir oyunun güncellemesi ya da Windows'taki, Android'deki bir değişiklik bir özelliğin çalışmasını durdurabilir. Bunları elimizden geldiğince düzeltiriz. Her oyunun ya da bir oyundaki her özelliğin sonsuza kadar destekleneceğine söz veremeyiz.",
                ]),
            ]),
            ("liability", "Garanti verilmez; sorumluluğumuz", [
                (None, [
                    "Uygulama ve köprü oldukları gibi sunulur. Doğru çalışmaları için emek veririz; ancak hatasız olduklarına ya da her cihazda, her bilgisayarda ve her ağda kesintisiz çalışacaklarına söz vermeyiz.",
                    "Hukukun izin verdiği ölçüde, kaybedilen bir yarış, oyunda kaybedilen ilerleme ya da kaybedilen zaman gibi dolaylı zararlardan sorumlu değiliz; sana karşı toplam sorumluluğumuz RaptorDash için bize ödediğin tutarla sınırlıdır.",
                    "Bu, hukukun sınırlanmasına izin vermediği sorumluluğu sınırlamaz ve ülkende tüketici olarak sahip olduğun hakları ortadan kaldırmaz.",
                ]),
            ]),
            ("changes", "Değişiklikler ve uygulanacak hukuk", [
                (None, [
                    "Bu koşullar değişirse yeni metin, geçerli olmadan önce tarihiyle birlikte bu sayfaya konur. Bir değişiklik, satın almış olduğun şeyi elinden almaz.",
                    "Bu koşullar Türkiye hukukuna tabidir. Tüketiciysen, yaşadığın ülkenin hukukunun sana tanıdığı korumalar ve o ülkenin mahkemeleri senin için açık kalır.",
                ]),
            ]),
        ],
        "contact": "İletişim",
        "contact_say": "Bu koşullarla ya da bir satın almayla ilgili soruların için:",
        "footer": {"privacy": "Gizlilik", "terms": "Koşullar", "contact": "İletişim", "youtube": "YouTube"},
    },
}
