"""The studio's home page: who ICSZ Studios is and what it makes.

ONE ENTRY IN `WORKS` IS ONE PROJECT ON THE PAGE, in the order given. To add a
project, add an entry; nothing else needs touching.

    id       its anchor on the page
    name     as it is written; a working title is fine (say so in "facts")
    accent   the colour its part of the page wears
    status   "soon" (coming out), "out" (released) or "dev" (being made)
    show     how it is shown, by what there is to show:
               "product"  an app: its screens in a tablet and a phone
               "game"     footage: three stills across the page
               "plain"    nothing to show yet: words alone
    say      one or two plain sentences; only what is true today
    facts    short pairs under the words (kind, platform, state...)
    href     its own page, or None while it has none
    clips    for "product": the tablet's film and the phone's, in assets/clips
    stills   for "game": three pictures in assets/img

The film behind the page's opening is REEL: the most cinematic footage the
studio has, named in the corner so nobody takes it for something else.
"""

YOUTUBE = "https://www.youtube.com/@ICSZStudios"
MAIL = "support@icszstudios.com"

# the opening film, wide and for a phone, and whose it is
REEL = {"wide": "coldshift-reel", "small": "coldshift-reel-720", "of": "Cold Shift"}

STUDIO = {
    "en": {
        "lang_name": "English",
        "title": "ICSZ Studios — simulation tools, training simulations and VR games",
        "description": "ICSZ Studios makes RaptorDash, the phone dashboard and button box for PC sims, and is building the VR game Cold Shift and a traffic training simulation.",
        "skip": "Skip to content",
        "nav": {"projects": "Projects", "studio": "Studio", "contact": "Contact"},
        "h1": "Simulation tools, training simulations and VR games.",
        "lede": "ICSZ Studios builds software for people who would rather do the thing than watch it: a dashboard beside the wheel, a lesson in traffic, a fight inside a headset.",
        "see": "See the projects",
        "reel_note": "Footage: {name}, in development",
        "projects": "Projects",
        "projects_say": "One is on its way out, two are being made.",
        "status": {"out": "Available", "soon": "Coming this December", "dev": "In development"},
        "open": "Open {name}",
        "video_alt": "A recording of {name}",
        "still_alt": "A picture from {name}",
        "about": "What the studio does",
        "about_items": [
            ("Simulation tools", "Software that sits beside a simulator: gauges, a button box and controls on the devices people already own. RaptorDash is the first."),
            ("Training simulations", "Simulations built to teach. The first is for traffic."),
            ("VR games", "Games made for the headset from the first line. The first is Cold Shift."),
        ],
        "contact": "Contact",
        "contact_say": "For work together, press and support, write to the studio. Videos of the work are on its YouTube channel.",
        "youtube": "ICSZ Studios on YouTube",
        "footer": {"privacy": "Privacy", "terms": "Terms", "contact": "Contact", "youtube": "YouTube"},
    },
    "tr": {
        "lang_name": "Türkçe",
        "title": "ICSZ Studios — simülasyon araçları, eğitim simülasyonları ve VR oyunları",
        "description": "ICSZ Studios; PC simülasyonları için telefon göstergesi ve buton kutusu RaptorDash'i yapıyor, VR oyunu Cold Shift'i ve bir trafik eğitim simülasyonunu geliştiriyor.",
        "skip": "İçeriğe geç",
        "nav": {"projects": "Projeler", "studio": "Stüdyo", "contact": "İletişim"},
        "h1": "Simülasyon araçları, eğitim simülasyonları ve VR oyunları.",
        "lede": "ICSZ Studios, izlemek yerine yapmak isteyenler için yazılım geliştirir: direksiyonun yanında bir gösterge, trafikte bir ders, başlığın içinde bir çatışma.",
        "see": "Projeleri gör",
        "reel_note": "Görüntü: {name}, geliştiriliyor",
        "projects": "Projeler",
        "projects_say": "Biri çıkmak üzere, ikisi yapım aşamasında.",
        "status": {"out": "Yayında", "soon": "Aralıkta çıkıyor", "dev": "Geliştiriliyor"},
        "open": "{name} sayfasını aç",
        "video_alt": "{name} kaydı",
        "still_alt": "{name} oyunundan bir görüntü",
        "about": "Stüdyo ne yapar",
        "about_items": [
            ("Simülasyon araçları", "Simülatörün yanında duran yazılımlar: zaten elinde olan cihazlarda gösterge, buton kutusu ve kumanda. İlki RaptorDash."),
            ("Eğitim simülasyonları", "Öğretmek için kurulan simülasyonlar. İlki trafik eğitimi için."),
            ("VR oyunları", "İlk satırından itibaren başlık için yapılan oyunlar. İlki Cold Shift."),
        ],
        "contact": "İletişim",
        "contact_say": "İş birliği, basın ve destek için stüdyoya yaz. Çalışmalardan videolar YouTube kanalında.",
        "youtube": "YouTube'da ICSZ Studios",
        "footer": {"privacy": "Gizlilik", "terms": "Koşullar", "contact": "İletişim", "youtube": "YouTube"},
    },
}

WORKS = [
    {
        "id": "raptordash", "name": "RaptorDash", "accent": "#FF9A1F", "status": "soon", "show": "product",
        "say": {"en": "Reads live telemetry from racing, truck, farming and flight sims on your PC and shows it on the phone or tablet you already own. The same screen is a button box and a wheel with pedals.",
                "tr": "Bilgisayarındaki yarış, tır, çiftlik ve uçuş simülasyonlarının canlı verisini okur, zaten elinde olan telefonda ya da tablette gösterir. Aynı ekran buton kutusu ve pedallı direksiyon olur."},
        "facts": {"en": [("Kind", "Companion app for PC sims"), ("Runs on", "Android, with a free bridge for Windows"), ("Works with", "{n_games} simulators")],
                  "tr": [("Tür", "PC simülasyonları için yardımcı uygulama"), ("Çalıştığı yer", "Android; Windows için ücretsiz köprüyle"), ("Desteklediği", "{n_games} simülasyon")]},
        "href": "/raptordash/", "clips": ("f1-dash", "f1-pad"),
    },
    {
        "id": "cold-shift", "name": "Cold Shift", "accent": "#6FD6FF", "status": "dev", "show": "game",
        "say": {"en": "A wave shooter for virtual reality: round after round of hostiles in the tunnels of a dark industrial complex.",
                "tr": "Sanal gerçeklik için bir dalga nişancısı: karanlık bir sanayi tesisinin tünellerinde, tur tur gelen düşmanlara karşı."},
        "facts": {"en": [("Kind", "Wave shooter"), ("Played in", "Virtual reality")],
                  "tr": [("Tür", "Dalga nişancısı"), ("Oynandığı yer", "Sanal gerçeklik")]},
        "href": None, "stills": ("coldshift-1", "coldshift-2", "coldshift-3"),
    },
    {
        "id": "traffic", "name": {"en": "Traffic training simulation", "tr": "Trafik eğitim simülasyonu"}, "accent": "#34D399", "status": "dev", "show": "plain",
        "say": {"en": "A simulation for teaching traffic. It has no name yet; pictures will follow once there is something to show.",
                "tr": "Trafik eğitimi için bir simülasyon. Adı henüz konmadı; gösterecek bir şey olduğunda görüntüleri de burada olacak."},
        "facts": {"en": [("Kind", "Training simulation"), ("Name", "Working title")],
                  "tr": [("Tür", "Eğitim simülasyonu"), ("Ad", "Çalışma adı")]},
        "href": None,
    },
]
