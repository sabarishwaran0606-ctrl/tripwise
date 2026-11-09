#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TripWise database generator.
Builds data/places.json for all 38 Tamil Nadu districts.

- Tourist attractions are REAL places (coordinates approximate), authored below.
- Restaurants and services (hotels, hospitals, police, ATMs) are FICTIONAL sample
  data, generated per district so the food guide and SOS tab work everywhere.

Edit the DISTRICTS / ATTRACTIONS tables below, then run:  python3 build/generate_db.py
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "data", "places.json")

# ---------------------------------------------------------------------------
# Districts:  key : (English, Tamil, Hindi, lat, lng)
# ---------------------------------------------------------------------------
DISTRICTS = {
    "ariyalur":        ("Ariyalur",        "அரியலூர்",        "अरियलूर",       11.14, 79.08),
    "chengalpattu":    ("Chengalpattu",    "செங்கல்பட்டு",     "चेंगलपट्टू",     12.69, 79.98),
    "chennai":         ("Chennai",         "சென்னை",          "चेन्नई",        13.08, 80.27),
    "coimbatore":      ("Coimbatore",      "கோயம்புத்தூர்",   "कोयंबटूर",      11.02, 76.96),
    "cuddalore":       ("Cuddalore",       "கடலூர்",          "कडलूर",         11.75, 79.75),
    "dharmapuri":      ("Dharmapuri",      "தர்மபுரி",        "धर्मपुरी",       12.13, 78.16),
    "dindigul":        ("Dindigul",        "திண்டுக்கல்",     "डिंडीगुल",      10.36, 77.98),
    "erode":           ("Erode",           "ஈரோடு",           "इरोड",          11.34, 77.72),
    "kallakurichi":    ("Kallakurichi",    "கள்ளக்குறிச்சி",  "कल्लाकुरिचि",   11.74, 78.96),
    "kancheepuram":    ("Kancheepuram",    "காஞ்சிபுரம்",     "कांचीपुरम",     12.84, 79.70),
    "kanyakumari":     ("Kanyakumari",     "கன்னியாகுமரி",    "कन्याकुमारी",   8.09,  77.54),
    "karur":           ("Karur",           "கரூர்",           "करूर",          10.96, 78.08),
    "krishnagiri":     ("Krishnagiri",     "கிருஷ்ணகிரி",     "कृष्णगिरि",      12.52, 78.21),
    "madurai":         ("Madurai",         "மதுரை",           "मदुरै",         9.93,  78.12),
    "mayiladuthurai":  ("Mayiladuthurai",  "மயிலாடுதுறை",     "मयिलादुतुरै",   11.10, 79.65),
    "nagapattinam":    ("Nagapattinam",    "நாகப்பட்டினம்",   "नागपट्टिनम",    10.77, 79.84),
    "namakkal":        ("Namakkal",        "நாமக்கல்",        "नामक्कल",       11.22, 78.17),
    "nilgiris":        ("Nilgiris (Ooty)", "நீலகிரி",         "नीलगिरि",       11.41, 76.70),
    "perambalur":      ("Perambalur",      "பெரம்பலூர்",      "पेरम्बलूर",     11.23, 78.88),
    "pudukkottai":     ("Pudukkottai",     "புதுக்கோட்டை",    "पुदुक्कोट्टै",   10.38, 78.82),
    "ramanathapuram":  ("Ramanathapuram",  "இராமநாதபுரம்",    "रामनाथपुरम",    9.37,  78.83),
    "ranipet":         ("Ranipet",         "இராணிப்பேட்டை",   "रानीपेट",       12.93, 79.33),
    "salem":           ("Salem",           "சேலம்",           "सेलम",          11.66, 78.15),
    "sivaganga":       ("Sivaganga",       "சிவகங்கை",        "शिवगंगा",       9.85,  78.48),
    "tenkasi":         ("Tenkasi",         "தென்காசி",        "तेनकासी",       8.96,  77.31),
    "thanjavur":       ("Thanjavur",       "தஞ்சாவூர்",       "तंजावुर",       10.79, 79.14),
    "theni":           ("Theni",           "தேனி",            "थेनी",          10.01, 77.48),
    "thoothukudi":     ("Thoothukudi",     "தூத்துக்குடி",    "थूथुकुडी",      8.76,  78.13),
    "tiruchirappalli": ("Tiruchirappalli", "திருச்சிராப்பள்ளி","तिरुचिरापल्ली", 10.79, 78.70),
    "tirunelveli":     ("Tirunelveli",     "திருநெல்வேலி",    "तिरुनेलवेली",   8.71,  77.76),
    "tirupathur":      ("Tirupathur",      "திருப்பத்தூர்",   "तिरुपत्तूर",    12.50, 78.57),
    "tiruppur":        ("Tiruppur",        "திருப்பூர்",      "तिरुप्पूर",     11.11, 77.34),
    "tiruvallur":      ("Tiruvallur",      "திருவள்ளூர்",     "तिरुवल्लूर",    13.14, 79.91),
    "tiruvannamalai":  ("Tiruvannamalai",  "திருவண்ணாமலை",    "तिरुवन्नामलै",  12.23, 79.07),
    "tiruvarur":       ("Tiruvarur",       "திருவாரூர்",      "तिरुवारूर",     10.77, 79.64),
    "vellore":         ("Vellore",         "வேலூர்",          "वेल्लोर",       12.92, 79.13),
    "viluppuram":      ("Viluppuram",      "விழுப்புரம்",     "विलुप्पुरम",    11.94, 79.49),
    "virudhunagar":    ("Virudhunagar (Rajapalayam)", "விருதுநகர்", "विरुधुनगर", 9.58, 77.96),
}

# ---------------------------------------------------------------------------
# Attractions (REAL places).  Per district: list of dicts.
#   name, lat, lng, icon, rating, timings, entry, best (bestTime), summary, history
# ---------------------------------------------------------------------------
A = {
"ariyalur": [
  ("Gangaikonda Cholapuram Temple", 11.2059, 79.4470, "🛕", 4.7, "6:00 AM – 12:00 PM, 4:00 – 8:00 PM", 0,
   "Mornings; great during the annual festival",
   "A UNESCO World Heritage Chola temple built by Rajendra Chola I.",
   "Built around 1035 CE by Rajendra Chola I to mark his victorious campaign to the Ganges, this Brihadisvara temple is part of the UNESCO 'Great Living Chola Temples'. Its huge Shiva lingam and bronze sculptures are masterpieces of Chola art."),
  ("Karaivetti Bird Sanctuary", 11.0540, 79.2840, "🦆", 4.2, "6:00 AM – 6:00 PM", 25,
   "November to February for migratory birds",
   "A wetland that hosts thousands of migratory birds in winter.",
   "One of Tamil Nadu's largest inland tanks, Karaivetti attracts painted storks, pelicans and flamingos during the migratory season, making it a favourite of birdwatchers."),
],
"chengalpattu": [
  ("Mahabalipuram Shore Temple", 12.6167, 80.1994, "🏛️", 4.7, "6:00 AM – 6:00 PM", 40,
   "Early morning or evening by the sea",
   "A UNESCO group of 7th–8th century Pallava rock-cut monuments by the sea.",
   "Built by the Pallava kings, the Shore Temple, Pancha Rathas and the giant 'Descent of the Ganges' relief make Mamallapuram a UNESCO World Heritage Site and a landmark of South Indian rock architecture."),
  ("Crocodile Bank", 12.6120, 80.2510, "🐊", 4.4, "8:30 AM – 5:30 PM", 60,
   "Any time; feeding shows in the afternoon",
   "A reptile park with thousands of crocodiles, snakes and turtles.",
   "The Madras Crocodile Bank, founded by Romulus Whitaker in 1976, breeds and conserves crocodilians and other reptiles, and is a major centre for snake-venom research and education."),
  ("Vedanthangal Bird Sanctuary", 12.5450, 79.8580, "🦩", 4.3, "6:00 AM – 6:00 PM", 25,
   "November to March",
   "One of India's oldest bird sanctuaries, busy with nesting waterbirds.",
   "Protected since colonial times, Vedanthangal's shallow lake draws tens of thousands of cormorants, storks, egrets and pelicans that nest here each winter."),
],
"chennai": [
  ("Marina Beach", 13.0500, 80.2824, "🏖️", 4.4, "Open all day", 0,
   "Early morning or evening",
   "One of the longest urban beaches in the world.",
   "Stretching about 6 km along the Bay of Bengal, Marina Beach is Chennai's best-loved promenade, lined with statues, the lighthouse and memorials of Tamil leaders."),
  ("Kapaleeshwarar Temple", 13.0337, 80.2699, "🛕", 4.7, "5:00 AM – 12:00 PM, 4:00 – 9:00 PM", 0,
   "Mornings; grand during Panguni festival",
   "A colourful Dravidian Shiva temple in Mylapore with a towering gopuram.",
   "Dedicated to Shiva as Kapaleeshwarar, this Mylapore temple is famous for its tall painted gopuram and the Arupathimoovar festival, when the 63 Nayanar saints are taken in procession."),
  ("Fort St. George", 13.0797, 80.2870, "🏰", 4.3, "9:00 AM – 5:00 PM (museum)", 15,
   "Morning; closed some public holidays",
   "The first English fortress in India, now housing a museum and the state assembly.",
   "Completed in 1644, Fort St. George was the East India Company's first stronghold and the seed of modern Chennai. Its museum holds colonial-era arms, coins and paintings."),
],
"coimbatore": [
  ("Adiyogi Shiva Statue (Isha Yoga)", 10.9750, 76.7380, "🧘", 4.7, "6:00 AM – 8:00 PM", 0,
   "Evening for the light show; MahaShivratri",
   "A 112-foot bust of Shiva at the Isha Yoga Center, a Guinness record holder.",
   "Unveiled in 2017, the 112-foot Adiyogi statue represents Shiva as the 'first yogi'. The Isha Yoga Center at the foot of the Velliangiri hills draws visitors for meditation and the Dhyanalinga temple."),
  ("Marudhamalai Temple", 11.0540, 76.8770, "🛕", 4.6, "5:30 AM – 8:30 PM", 0,
   "Early morning; Thai Poosam",
   "A hilltop Murugan temple on the western edge of Coimbatore.",
   "Perched on a hill about 15 km from the city, this 12th-century Murugan temple is reached by steps or road and offers sweeping views along with its herbal-spring 'Pambatti Siddhar' cave."),
  ("VOC Park & Zoo", 11.0020, 76.9720, "🎡", 4.1, "9:00 AM – 8:00 PM", 20,
   "Evenings, good for families",
   "A city park with a small zoo, aquarium and toy train.",
   "Named after freedom fighter V.O. Chidambaram Pillai, this central park is a popular family spot with its mini-zoo, aquarium and a much-loved toy train."),
],
"cuddalore": [
  ("Pichavaram Mangrove Forest", 11.4270, 79.7900, "🛶", 4.5, "8:00 AM – 5:00 PM", 0,
   "Cooler months; go for a boat ride",
   "One of the world's largest mangrove forests, explored by boat.",
   "The Pichavaram mangroves cover backwaters threaded with hundreds of channels. Rowing boats take visitors through green tunnels of mangrove, a haven for birds and a natural coastal barrier."),
  ("Silver Beach", 11.7200, 79.7770, "🏖️", 4.2, "Open all day", 0,
   "Sunrise and evening",
   "A long, quiet beach on the Bay of Bengal near Cuddalore.",
   "One of the longest beaches along the Coromandel Coast, Silver Beach is a calm local spot for sunrise walks and fishing-boat views."),
],
"dharmapuri": [
  ("Hogenakkal Falls", 12.1130, 77.7730, "💦", 4.4, "8:00 AM – 5:00 PM", 0,
   "After the monsoon (Jul–Oct), strong flow",
   "The 'Niagara of India' on the Kaveri, famous for coracle rides.",
   "Where the Kaveri river drops through carbonatite rocks, Hogenakkal creates a spray of waterfalls. Visitors take round coracle boats and enjoy oil-massage baths, and the site is known for its fresh river fish."),
  ("Theerthamalai Temple", 12.0230, 78.3050, "🛕", 4.3, "6:00 AM – 8:00 PM", 0,
   "Mahashivratri; morning climb",
   "A hill Shiva temple linked to the Ramayana.",
   "Legend says Rama worshipped here and drew a spring ('theertham') from the hill with his arrow, giving the temple its name. Pilgrims climb the steps for the shrine and the view."),
],
"dindigul": [
  ("Kodaikanal Hill Station", 10.2381, 77.4892, "⛰️", 4.7, "Open all day", 0,
   "April–June and September–October",
   "The 'Princess of Hill Stations', with a star-shaped lake and misty views.",
   "At about 2,100 m in the Palani Hills, Kodaikanal is famous for its man-made lake, Coaker's Walk, Bryant Park and pillar rocks. Its cool climate and pine forests make it a favourite retreat."),
  ("Dindigul Rock Fort", 10.3600, 77.9700, "🏰", 4.3, "9:00 AM – 5:30 PM", 15,
   "Morning, before the heat",
   "A hill fort with commanding views over Dindigul town.",
   "Built by the Madurai Nayaks in the 17th century and later held by Tipu Sultan, the Dindigul (Abirami) rock fort rewards a short climb with wide views of the plains famous for their locks and biryani."),
],
"erode": [
  ("Bhavani Sangameshwarar Temple", 11.4450, 77.6830, "🛕", 4.5, "6:00 AM – 8:00 PM", 0,
   "Aadi Perukku; river festivals",
   "A temple at the meeting point of the Kaveri and Bhavani rivers.",
   "Known as 'Thriveni Sangamam of the South', the temple sits where the Kaveri, Bhavani and the mythical Amudha rivers meet — a sacred bathing spot, especially during Aadi Perukku."),
  ("Bannari Amman Temple", 11.5540, 77.6720, "🛕", 4.6, "6:00 AM – 8:30 PM", 0,
   "Navratri; Aadi festival",
   "A famous Amman temple at the foot of the Sathyamangalam hills.",
   "The Bannari Mariamman temple draws large crowds during its fire-walking festival and Navratri, set against the forested Sathyamangalam tiger-reserve hills."),
],
"kallakurichi": [
  ("Megam Falls", 11.9820, 78.7250, "💧", 4.1, "8:00 AM – 5:00 PM", 0,
   "After the monsoon",
   "A seasonal waterfall in the Kalvarayan Hills.",
   "Tucked in the Kalvarayan Hills, Megam Falls is a scenic monsoon-fed cascade popular with local trekkers and picnic groups."),
  ("Gomukhi Dam", 11.8720, 78.9100, "🌊", 4.0, "9:00 AM – 6:00 PM", 0,
   "Post-monsoon when full",
   "A dam and garden at the edge of the Kalvarayan Hills.",
   "The Gomukhi Nadhi dam irrigates the surrounding farmland and, with its park and hill backdrop, is a quiet weekend spot."),
],
"kancheepuram": [
  ("Kailasanathar Temple", 12.8437, 79.6789, "🛕", 4.7, "6:00 AM – 12:00 PM, 4:00 – 8:00 PM", 0,
   "Mornings; cooler light for the carvings",
   "The oldest temple in Kanchipuram, a Pallava sandstone masterpiece.",
   "Built around 700 CE by the Pallava king Rajasimha, Kailasanathar is Kanchipuram's oldest structure, famous for its 58 small shrines and delicate sandstone carvings of Shiva."),
  ("Ekambareswarar Temple", 12.8470, 79.7000, "🛕", 4.6, "6:00 AM – 12:30 PM, 4:00 – 8:30 PM", 0,
   "Panguni Uthiram festival",
   "One of the five 'element' temples of Shiva, representing earth.",
   "Among the largest temples in Tamil Nadu, Ekambareswarar represents the element earth (Prithvi) among the Pancha Bhoota Sthalams and is known for its 3,500-year-old mango tree and towering gopuram."),
  ("Kamakshi Amman Temple", 12.8410, 79.7010, "🛕", 4.7, "5:30 AM – 12:00 PM, 4:00 – 9:00 PM", 0,
   "Fridays and Navratri",
   "A major Shakti temple dedicated to the goddess Kamakshi.",
   "One of the most important goddess temples in India, associated with Adi Shankara, Kamakshi Amman is the spiritual heart of the temple-city of Kanchipuram, also famed for its silk sarees."),
],
"kanyakumari": [
  ("Vivekananda Rock Memorial", 8.0783, 77.5533, "🪨", 4.7, "8:00 AM – 4:00 PM (ferry)", 50,
   "Sunrise/sunset; go by ferry",
   "A memorial on a rock islet where Swami Vivekananda meditated.",
   "Built in 1970 on the rock where Vivekananda meditated in 1892, the memorial sits offshore at the meeting of three seas. A ferry carries visitors across to it and the nearby 133-foot Thiruvalluvar statue."),
  ("Thiruvalluvar Statue", 8.0785, 77.5560, "🗿", 4.6, "8:00 AM – 4:00 PM (ferry)", 50,
   "With the Rock Memorial",
   "A 133-foot stone statue of the Tamil poet-saint Thiruvalluvar.",
   "Completed in 2000, this 133-foot statue honours Thiruvalluvar, author of the Thirukkural; its height marks the 133 chapters of the classic. It stands on an islet beside the Vivekananda Rock."),
  ("Kanyakumari Sunset Point & Temple", 8.0780, 77.5410, "🌅", 4.5, "Beach open all day", 0,
   "Sunrise and sunset over the seas",
   "The southern tip of India, where three seas meet.",
   "At the land's end of India, the Bay of Bengal, Arabian Sea and Indian Ocean meet. The Kumari Amman temple and the famous sunrise and sunset over the water draw visitors year-round."),
],
"karur": [
  ("Amaravathi Dam", 10.4200, 77.5800, "🌊", 4.2, "9:00 AM – 6:00 PM", 0,
   "Post-monsoon; crocodile farm nearby",
   "A dam and reservoir with a crocodile farm at the Ghats' edge.",
   "Built across the Amaravathi river near Udumalpet, the dam supplies water to Karur and Tiruppur and is home to a crocodile breeding farm for the endangered mugger crocodile."),
  ("Kalyana Pasupatheeswarar Temple", 10.9040, 78.0900, "🛕", 4.4, "6:00 AM – 8:00 PM", 0,
   "Mornings",
   "An ancient Shiva temple on the banks of the Kaveri at Karur.",
   "One of the oldest temples in the region, Pasupatheeswarar at Karur is mentioned in Tamil hymns and is known for its fine sculpture and Kaveri-side setting."),
],
"krishnagiri": [
  ("Krishnagiri Dam (KRP)", 12.5500, 78.1900, "🌊", 4.2, "9:00 AM – 6:00 PM", 0,
   "Post-monsoon; evenings",
   "A reservoir and park on the Thenpennai river.",
   "The Krishnagiri Reservoir Project dam, built in the 1950s, irrigates the district's famous mango orchards and offers a garden and boating for visitors."),
  ("Rajaji Memorial (Thottakkarai)", 12.4700, 78.1200, "🏛️", 4.1, "9:00 AM – 5:00 PM", 0,
   "Any time",
   "A memorial to C. Rajagopalachari, India's last Governor-General.",
   "Krishnagiri district is the birthplace region of C. Rajagopalachari ('Rajaji'), independent India's last Governor-General; memorials in the area honour the statesman and writer."),
],
"madurai": [
  ("Meenakshi Amman Temple", 9.9195, 78.1193, "🛕", 4.8, "5:00 AM – 12:30 PM, 4:00 – 9:30 PM", 0,
   "Evening aarti; Chithirai festival",
   "A vast twin temple with towering, sculpture-covered gopurams.",
   "The heart of Madurai for over two millennia, the Meenakshi–Sundareswarar temple has 14 gopurams covered in thousands of colourful figures, a Hall of a Thousand Pillars, and the grand Chithirai festival."),
  ("Thirumalai Nayakkar Mahal", 9.9186, 78.1211, "🏛️", 4.4, "9:00 AM – 5:00 PM", 50,
   "Morning; evening light-and-sound show",
   "A grand 17th-century palace of the Madurai Nayak kings.",
   "Built in 1636 by King Thirumalai Nayak, this Indo-Saracenic palace is famous for its massive pillars and domed hall, and hosts a nightly sound-and-light show on Tamil history."),
  ("Gandhi Memorial Museum", 9.9330, 78.1420, "🏛️", 4.5, "10:00 AM – 1:00 PM, 2:00 – 5:45 PM", 0,
   "Closed some Fridays",
   "A museum in a Nayak palace holding a relic of Mahatma Gandhi.",
   "Housed in the historic Tamukkam palace, the museum tells the story of India's freedom struggle and displays the blood-stained cloth Gandhi wore when assassinated."),
],
"mayiladuthurai": [
  ("Poompuhar (Ancient Port)", 11.1430, 79.8560, "🏛️", 4.1, "9:00 AM – 6:00 PM", 20,
   "Cooler months; by the sea",
   "The site of the ancient Chola port city of Kaveripoompattinam.",
   "Celebrated in the Tamil epic Silappadikaram, Poompuhar was a great Chola-era seaport. A modern art gallery and monuments recall the sunken city where the Kaveri meets the sea."),
  ("Vaitheeswaran Koil", 11.1200, 79.6560, "🛕", 4.6, "6:00 AM – 12:00 PM, 4:00 – 8:30 PM", 0,
   "Mornings; famous for Naadi astrology",
   "A temple to Shiva as the 'divine healer', linked to the planet Mars.",
   "Devotees pray here to Vaitheeswaran, the healer of diseases, and the temple is one of the Navagraha shrines (for Mars/Angaraka). The town is also a centre of Naadi palm-leaf astrology."),
],
"nagapattinam": [
  ("Velankanni Basilica", 10.6830, 79.8510, "⛪", 4.7, "5:00 AM – 9:00 PM", 0,
   "Sept feast; any time",
   "The 'Lourdes of the East', a major Marian pilgrimage church.",
   "The Basilica of Our Lady of Good Health at Velankanni draws millions of pilgrims of all faiths, especially during its September festival, and is one of the most visited Christian shrines in India."),
  ("Nagore Dargah", 10.8230, 79.8420, "🕌", 4.5, "5:00 AM – 9:00 PM", 0,
   "Kanduri festival",
   "A 16th-century Sufi shrine famous for its harmony of faiths.",
   "The dargah of the Sufi saint Hazrat Syed Shahul Hameed, with its five minarets, is revered by Muslims and Hindus alike and known for the Kanduri festival."),
  ("Point Calimere (Kodikkarai)", 10.3000, 79.8500, "🦩", 4.3, "6:00 AM – 5:00 PM", 25,
   "November to February for flamingos",
   "A wildlife sanctuary of tidal flats, famous for flamingos.",
   "At the tip of a cape into the Palk Strait, Point Calimere's mudflats and forests host huge flocks of flamingos and migratory birds, plus blackbuck and sea turtles."),
],
"namakkal": [
  ("Namakkal Fort & Anjaneyar Temple", 11.2200, 78.1670, "🏰", 4.4, "6:00 AM – 8:00 PM", 0,
   "Morning; Hanuman Jayanti",
   "A rock fort beside an 18-foot open-air Hanuman statue.",
   "The Namakkal rock rises over the town, topped by an ancient fort. At its base stands a striking 18-foot Anjaneyar (Hanuman) idol in the open air, facing the Narasimha rock-cut temple."),
  ("Kolli Hills", 11.2500, 78.3330, "⛰️", 4.5, "Open all day", 0,
   "Post-monsoon; the '70 hairpin bends'",
   "A cool hill range of forests, farms and the Agaya Gangai falls.",
   "Reached by a famous road of 70 hairpin bends, the Kolli Hills are known for the Agaya Gangai waterfall, herbal farms, the Arappaleeswarar temple and their unspoilt, cool green slopes."),
],
"nilgiris": [
  ("Ooty Botanical Gardens & Lake", 11.4100, 76.7050, "🌳", 4.6, "8:00 AM – 6:30 PM", 30,
   "April–June; flower show in May",
   "The colonial hill station of Ooty, with gardens, a lake and toy train.",
   "Udhagamandalam (Ooty), the 'Queen of Hill Stations', is famous for its 55-acre Botanical Gardens, boating lake, and the UNESCO Nilgiri Mountain Railway that climbs through tea country."),
  ("Doddabetta Peak", 11.4000, 76.7350, "🏔️", 4.5, "9:00 AM – 5:00 PM", 15,
   "Clear mornings for the view",
   "The highest peak in the Nilgiris, with a telescope viewpoint.",
   "At 2,637 m, Doddabetta is the highest point in the Nilgiris. On a clear day its viewpoint and telescope house reveal a vast panorama of the surrounding blue hills."),
  ("Coonoor & Sim's Park", 11.3540, 76.7960, "🍃", 4.4, "8:30 AM – 6:00 PM", 30,
   "Any season; tea estates around",
   "A quieter hill town amid tea gardens, with a botanical park.",
   "Coonoor, on the Nilgiri railway line, is surrounded by tea estates and known for Sim's Park, Dolphin's Nose viewpoint and Lamb's Rock."),
],
"perambalur": [
  ("Ranjankudi Fort", 11.2600, 78.9200, "🏰", 4.0, "9:00 AM – 5:00 PM", 0,
   "Morning, before the heat",
   "A ruined 17th–18th century fort on the Trichy–Chennai road.",
   "Built by the Nawabs of Arcot, Ranjankudi Fort saw fighting in the Carnatic Wars. Its rock-topped ramparts and old mosque are a quiet stop for history lovers."),
  ("Siddhar Koil (Govindaputhur)", 11.2340, 78.8700, "🛕", 4.1, "6:00 AM – 7:00 PM", 0,
   "Mornings",
   "A local hill shrine associated with Siddhar traditions.",
   "A modest but revered temple in the Perambalur area, linked to the Tamil Siddhar saints and popular with local pilgrims."),
],
"pudukkottai": [
  ("Sittanavasal Cave", 10.4530, 78.7280, "🖼️", 4.4, "9:00 AM – 5:00 PM", 25,
   "Morning; go for the frescoes",
   "A Jain cave temple with 7th-century Pandya frescoes.",
   "The Arivar Koil at Sittanavasal is a rock-cut Jain temple famous for its faded but exquisite fresco paintings of lotus ponds and dancers, among the finest surviving early Indian murals."),
  ("Thirumayam Fort", 10.2470, 78.7550, "🏰", 4.3, "9:00 AM – 5:00 PM", 25,
   "Morning climb",
   "A large 17th-century fort built by the Sethupathi kings.",
   "Constructed in 1687 and later held by the Marudhu brothers, Thirumayam Fort spreads over a rocky hill with rock-cut temples and cannon points, now restored by the ASI."),
],
"ramanathapuram": [
  ("Rameswaram Ramanathaswamy Temple", 9.2881, 79.3174, "🛕", 4.8, "5:00 AM – 1:00 PM, 3:00 – 9:00 PM", 0,
   "Early morning; sacred baths",
   "A Char Dham temple with the longest temple corridor in India.",
   "One of the twelve Jyotirlingas and a Char Dham pilgrimage site, Ramanathaswamy is famed for its 22 holy wells and the longest ornate pillared corridor of any temple in India."),
  ("Pamban Bridge", 9.2830, 79.2020, "🌉", 4.6, "Open all day", 0,
   "Watch a train cross the sea",
   "India's iconic sea bridge linking Rameswaram island to the mainland.",
   "Opened in 1914, the Pamban railway bridge was India's first sea bridge; its cantilever section once lifted for ships. The new parallel rail and road bridges make the crossing a spectacular sight."),
  ("Dhanushkodi", 9.1770, 79.4190, "🏝️", 4.5, "Daylight hours only", 0,
   "Daytime; the road ends at the sea",
   "A hauntingly beautiful ghost town at the tip of Rameswaram.",
   "Destroyed by a cyclone in 1964, Dhanushkodi is a sandbar town where the Bay of Bengal and Indian Ocean meet, its ruins and blue waters reaching almost to Sri Lanka."),
],
"ranipet": [
  ("Ratnagiri Murugan Temple", 12.8600, 79.1500, "🛕", 4.4, "6:00 AM – 8:00 PM", 0,
   "Thai Poosam; mornings",
   "A popular hill Murugan temple near Vellore.",
   "The Ratnagiri hill temple to Lord Murugan is a well-known local pilgrimage site, reached by steps and busy during Murugan festivals."),
  ("Sholinghur Narasimha Temple", 13.1170, 79.4200, "🛕", 4.5, "6:00 AM – 8:00 PM", 0,
   "Mornings; hill climb",
   "A twin-hill temple to Narasimha and Hanuman.",
   "Sholinghur's two hills carry temples to Yoga Narasimha and Yoga Anjaneya; devotees climb over a thousand steps, believing prayers here cure ailments of the mind."),
],
"salem": [
  ("Yercaud Hill Station", 11.7750, 78.2090, "⛰️", 4.5, "Open all day", 0,
   "March–June; lake and viewpoints",
   "A quiet hill station in the Shevaroy Hills with a lake and coffee estates.",
   "Yercaud, the 'Jewel of the South', sits in the Shevaroy Hills amid coffee and orange plantations, known for its Emerald Lake, Pagoda Point and cool climate."),
  ("Mettur Dam", 11.7900, 77.8000, "🌊", 4.3, "8:00 AM – 6:00 PM", 0,
   "Post-monsoon when full; park nearby",
   "One of India's largest dams, across the Kaveri river.",
   "Completed in 1934, the Stanley Reservoir at Mettur is among the oldest and largest dams in India, with a park, garden and hydro-power station beside the Kaveri."),
  ("1008 Lingam Temple (Sarva Devalaya)", 11.6600, 78.1400, "🛕", 4.4, "6:00 AM – 8:00 PM", 0,
   "Mahashivratri; mornings",
   "A temple complex housing 1008 Shiva lingams.",
   "A modern temple near Salem, remarkable for enshrining 1008 lingams, drawing devotees especially on Shivratri."),
],
"sivaganga": [
  ("Chettinad Mansions (Kanadukathan)", 10.1800, 78.7770, "🏛️", 4.6, "9:00 AM – 6:00 PM", 30,
   "Cooler months; heritage walk",
   "Grand merchant mansions of the Chettiar community, and their famous cuisine.",
   "The Chettinad region around Karaikudi and Kanadukathan is famous for palatial mansions built with Burma teak, Italian marble and Athangudi tiles, and for its bold, spicy Chettinad food."),
  ("Pillaiyarpatti Karpaga Vinayagar Temple", 10.1830, 78.7230, "🛕", 4.6, "6:00 AM – 8:30 PM", 0,
   "Vinayagar Chaturthi",
   "An ancient rock-cut Ganesha temple with a huge carved idol.",
   "The Karpaga Vinayagar of Pillaiyarpatti is a rock-cut Ganesha carved over a thousand years ago, one of the oldest and most revered Ganesha shrines in Tamil Nadu."),
],
"tenkasi": [
  ("Courtallam (Kutralam) Main Falls", 8.9333, 77.2667, "🏞️", 4.6, "5:30 AM – 6:00 PM", 0,
   "Monsoon season, June–September",
   "The 'Spa of South India' — waterfalls said to carry healing herbs.",
   "Courtallam is famous for a cluster of waterfalls where streams flow over medicinal herbs of the Western Ghats. Lakhs bathe in the Main Falls, Five Falls and Old Falls during the season."),
  ("Tenkasi Kasi Viswanathar Temple", 8.9591, 77.3152, "🛕", 4.7, "6:00 AM – 12:30 PM, 4:00 – 8:30 PM", 0,
   "Aani Thirukalyanam festival",
   "The 15th-century temple that gives Tenkasi ('Kasi of the South') its name.",
   "Built by the Pandya king Parakrama Pandyan, the temple gives Tenkasi its name — 'Then Kasi', the Kasi of the South. Its tall carved gopuram was restored after a lightning fire."),
  ("Sankarankovil Temple", 9.1710, 77.5460, "🛕", 4.6, "6:00 AM – 12:00 PM, 4:00 – 8:30 PM", 0,
   "Aadi Thapasu festival (Jul–Aug)",
   "A temple where Shiva and Vishnu are worshipped in one form.",
   "Sankarankovil is known for Sankara Narayanar, a combined form of Shiva and Vishnu, and for the sacred anthill mud ('Nagampu') taken during the Aadi Thapasu festival."),
],
"thanjavur": [
  ("Brihadeeswarar Temple (Big Temple)", 10.7825, 79.1319, "🛕", 4.8, "6:00 AM – 12:30 PM, 4:00 – 8:30 PM", 0,
   "Mornings; UNESCO site",
   "The great Chola temple with a 216-foot tower, a UNESCO site.",
   "Built by Rajaraja Chola I in 1010 CE, the Brihadeeswarar 'Big Temple' is a UNESCO World Heritage masterpiece — its 216-foot vimana, giant Nandi and granite construction are engineering marvels."),
  ("Thanjavur Maratha Palace", 10.7870, 79.1380, "🏛️", 4.3, "9:00 AM – 6:00 PM", 30,
   "Morning; art gallery and library",
   "A palace complex with a bronze gallery and the Saraswathi Mahal Library.",
   "The Nayak-and-Maratha palace houses the Thanjavur Art Gallery of Chola bronzes and the Saraswathi Mahal, one of the oldest libraries in Asia with rare palm-leaf manuscripts."),
],
"theni": [
  ("Kolukkumalai Tea Estate", 9.6600, 77.2300, "🍃", 4.6, "6:00 AM – 4:00 PM", 0,
   "Sunrise; jeep ride up",
   "The world's highest organic tea estate, famed for its sunrise.",
   "Reached by a rugged jeep track, Kolukkumalai is said to be the highest tea estate in the world, prized for its dawn views over a sea of clouds and its old-style tea factory."),
  ("Suruli Falls", 9.7200, 77.4200, "💧", 4.3, "8:00 AM – 5:00 PM", 0,
   "After the monsoon",
   "A two-tier waterfall near Meghamalai, mentioned in old Tamil poetry.",
   "Suruli Falls drops in two stages amid the hills near Meghamalai, a popular bathing and picnic spot celebrated in classical Tamil literature."),
  ("Vaigai Dam", 10.0500, 77.5700, "🌊", 4.2, "8:00 AM – 6:00 PM", 0,
   "Evenings; garden and light show",
   "A dam and garden across the Vaigai river.",
   "Built in the 1950s, the Vaigai Dam irrigates Madurai and Theni districts and offers a landscaped garden and, on some evenings, a musical fountain."),
],
"thoothukudi": [
  ("Tiruchendur Murugan Temple", 8.4959, 78.1253, "🛕", 4.8, "5:00 AM – 9:00 PM", 0,
   "Early morning; Skanda Sashti",
   "One of the six abodes of Murugan, the only one on the seashore.",
   "Tiruchendur is the second of the Arupadai Veedu of Lord Murugan. Legend says Murugan defeated the demon Surapadman here, re-enacted each year at Soorasamharam during Skanda Sashti."),
  ("Our Lady of Snows Basilica", 8.8003, 78.1581, "⛪", 4.7, "6:00 AM – 8:00 PM", 0,
   "Early morning; feast on 5 August",
   "A famous church first built by the Portuguese in 1582.",
   "The shrine of Our Lady of Snows dates to 1582, built for the pearl-fishing Paravar community. Raised to a Minor Basilica in 1982, it is famous for its Golden Car procession."),
  ("Manapad Beach & Holy Cross Church", 8.3765, 78.0625, "🌊", 4.5, "Open all day (church 6 AM–7 PM)", 0,
   "Evening; surfing May–September",
   "A coastal village with a 16th-century church and a surfing scene.",
   "The Holy Cross Church at Manapad (1581) is linked to St. Francis Xavier, and the village's headland makes some of the best surfing waves on India's east coast."),
  ("Kattabomman Memorial Fort", 8.8765, 78.0050, "🏰", 4.4, "9:00 AM – 5:00 PM", 10,
   "Morning, before the heat",
   "A memorial to Veerapandiya Kattabomman, who fought the British.",
   "Veerapandiya Kattabomman, the Palayakarar of Panchalankurichi, refused British taxes and was hanged in 1799. Tamil Nadu rebuilt the fort as a memorial in 1974, with murals of his story."),
],
"tiruchirappalli": [
  ("Rockfort Ucchi Pillayar Temple", 10.8280, 78.6960, "🛕", 4.6, "6:00 AM – 8:00 PM", 5,
   "Sunset from the top",
   "A hilltop Ganesha temple reached by rock-cut steps above Trichy.",
   "The Rockfort rises abruptly above Trichy; a climb of 400-odd steps past Pallava rock-cut caves leads to the Ucchi Pillayar (Ganesha) temple and a sweeping view of the city and the Kaveri."),
  ("Srirangam Ranganathaswamy Temple", 10.8624, 78.6890, "🛕", 4.8, "6:00 AM – 1:00 PM, 3:00 – 9:00 PM", 0,
   "Vaikunta Ekadasi; mornings",
   "The largest functioning Hindu temple complex in the world.",
   "Sri Ranganathaswamy at Srirangam, dedicated to Vishnu, spreads over 156 acres within seven concentric walls and 21 gopurams — the foremost of the 108 Divya Desams and the world's largest working temple."),
  ("Kallanai (Grand Anicut)", 10.8300, 78.8170, "🌊", 4.3, "Open all day", 0,
   "Post-monsoon flow",
   "A 2nd-century Chola dam, one of the oldest still in use.",
   "Built by Karikala Chola around the 2nd century CE across the Kaveri, the Grand Anicut is one of the oldest water-diversion structures in the world still in use, irrigating the delta."),
],
"tirunelveli": [
  ("Nellaiappar Temple", 8.7286, 77.6835, "🛕", 4.7, "6:00 AM – 12:30 PM, 4:00 – 8:30 PM", 0,
   "Aani Thai Utsavam; evenings",
   "A vast twin temple famous for its musical stone pillars.",
   "The Nellaiappar–Kanthimathi temple is one of the largest in Tamil Nadu, renowned for its musical pillars carved from single stones and its ornate mandapams and temple tank."),
  ("Manimuthar Falls & Dam", 8.6660, 77.3620, "💧", 4.4, "8:00 AM – 5:00 PM", 0,
   "After the monsoon; Oct–Jan",
   "A waterfall and reservoir at the edge of the Western Ghats.",
   "Manimuthar Falls flows down the Ghats near the Manimuthar dam, with gardens and hill views, a popular base close to the Kalakkad–Mundanthurai Tiger Reserve."),
  ("Papanasam & Agasthiyar Falls", 8.7010, 77.3600, "🌊", 4.5, "6:00 AM – 5:00 PM", 0,
   "October–February",
   "A holy waterfall and Shiva temple on the Thamirabarani river.",
   "Papanasam ('destruction of sins') sits where the Thamirabarani enters the plains; pilgrims bathe at Agasthiyar Falls and worship at the Papanasanathar temple, gateway to KMTR."),
],
"tirupathur": [
  ("Yelagiri Hills", 12.5800, 78.6400, "⛰️", 4.4, "Open all day", 0,
   "March–June; boating and trekking",
   "A small, peaceful hill station with a lake and orchards.",
   "Yelagiri, a cluster of villages atop the hills, is known for its Punganur lake, Swamimalai trek, orchards and a laid-back climate that draws weekenders from the plains."),
  ("Vainu Bappu Observatory (Kavalur)", 12.5760, 78.8250, "🔭", 4.3, "By prior permission", 0,
   "Evenings; booking required",
   "One of India's major optical observatories, in the forested hills.",
   "Run by the Indian Institute of Astrophysics, the Kavalur observatory houses some of Asia's largest telescopes and has discovered rings around Uranus and several minor planets."),
],
"tiruppur": [
  ("Thirumoorthy Hills & Dam", 10.5500, 77.3000, "⛰️", 4.3, "8:00 AM – 5:00 PM", 0,
   "Post-monsoon; small waterfall",
   "A hill dam with a temple, waterfall and wildlife-rich forest.",
   "At the foot of the Thirumoorthy Hills, the dam and its reservoir sit beside a temple and a seasonal waterfall, backed by forest that is part of the Anamalai landscape."),
  ("Avinashi Lingeswarar Temple", 11.1930, 77.2680, "🛕", 4.5, "6:00 AM – 8:00 PM", 0,
   "Mornings; car festival",
   "An ancient Shiva temple, the 'Kashi of the South-west'.",
   "The Avinashiappar temple is celebrated in Tamil hymns for the legend of a child saved from a crocodile, and is known for its large temple car and fine gopuram."),
],
"tiruvallur": [
  ("Pulicat Lake & Bird Sanctuary", 13.4200, 80.3200, "🦩", 4.3, "6:00 AM – 6:00 PM", 25,
   "November to February for flamingos",
   "India's second-largest lagoon, famous for flamingos.",
   "Straddling the Tamil Nadu–Andhra border, the shallow, brackish Pulicat lagoon hosts thousands of greater flamingos and migratory waterbirds each winter, and shelters the historic Dutch settlement of Pulicat."),
  ("Veeraraghava Swamy Temple", 13.1440, 79.9080, "🛕", 4.5, "6:00 AM – 8:00 PM", 0,
   "Mornings; Divya Desam",
   "A revered Vishnu temple at Thiruvallur, one of the 108 Divya Desams.",
   "The Veeraraghava Perumal temple at Thiruvallur is one of the 108 Divya Desams, known for its healing tradition and the reclining form of Vishnu."),
],
"tiruvannamalai": [
  ("Annamalaiyar Temple", 12.2317, 79.0672, "🛕", 4.8, "5:30 AM – 12:30 PM, 3:30 – 9:00 PM", 0,
   "Karthigai Deepam; full-moon Girivalam",
   "One of the five 'element' temples of Shiva, representing fire.",
   "At the foot of the sacred Annamalai hill, this vast temple represents the element fire (Agni) among the Pancha Bhoota Sthalams. The Karthigai Deepam beacon on the hilltop and the full-moon Girivalam walk draw huge crowds."),
  ("Sri Ramana Ashram", 12.2320, 79.0710, "🧘", 4.7, "5:00 AM – 9:00 PM", 0,
   "Mornings; quiet meditation",
   "The ashram of the sage Ramana Maharshi at the foot of Arunachala.",
   "Founded around the sage Ramana Maharshi, the ashram is a place of silent meditation at the base of Arunachala hill, drawing seekers from around the world."),
  ("Sathanur Dam", 12.1700, 78.8700, "🌊", 4.2, "9:00 AM – 6:00 PM", 20,
   "Post-monsoon; garden and crocodile park",
   "A dam across the Thenpennai with a park and crocodile farm.",
   "The Sathanur dam and its rose garden, aquarium and crocodile farm make a popular family outing amid the Chennakesava hills."),
],
"tiruvarur": [
  ("Thyagaraja Temple", 10.7730, 79.6360, "🛕", 4.6, "6:00 AM – 12:00 PM, 4:00 – 8:30 PM", 0,
   "Chariot festival (Aazhi Ther)",
   "A large Shiva temple with the biggest temple chariot in Tamil Nadu.",
   "The Thyagaraja temple at Tiruvarur is famed for its huge 'Aazhi Ther', the largest temple car in Tamil Nadu, and as the birthplace of the great Carnatic composer Thyagaraja."),
  ("Muthupet Lagoon", 10.4000, 79.5000, "🛶", 4.2, "8:00 AM – 5:00 PM", 0,
   "Cooler months; boat safari",
   "A mangrove lagoon at the Kaveri delta's mouth, rich in birdlife.",
   "The Muthupet mangroves, where the Kaveri distributaries meet the sea, form a green lagoon explored by boat, home to migratory birds, otters and the occasional dolphin."),
],
"vellore": [
  ("Vellore Fort & Jalakandeswarar Temple", 12.9200, 79.1300, "🏰", 4.5, "9:00 AM – 5:00 PM", 0,
   "Morning; temple and museum inside",
   "A moated 16th-century fort enclosing a fine Vijayanagara temple.",
   "Vellore Fort, built by the Vijayanagara kings and later held by the Marathas and British, encloses the sculpture-rich Jalakandeswarar temple, a church, a mosque and a museum, and saw the 1806 sepoy mutiny."),
  ("Sripuram Golden Temple", 12.8650, 79.1520, "🛕", 4.6, "8:00 AM – 8:00 PM", 0,
   "Evenings, when it is lit",
   "A temple covered in gold, set in a star-shaped path.",
   "At Thirumalaikodi near Vellore, the Sripuram Lakshmi Narayani temple is clad in real gold and set within a star-shaped meditation path, glowing at night."),
],
"viluppuram": [
  ("Gingee Fort (Senji)", 12.2530, 79.4070, "🏰", 4.5, "9:00 AM – 5:00 PM", 25,
   "Morning; wear good shoes",
   "The 'Troy of the East', a vast hill fort across three hills.",
   "Gingee Fort, spread over three hills linked by ramparts, was called the most impregnable fortress in India. Held by the Nayaks, Marathas, Mughals, French and British, its granaries, temples and Kalyana Mahal survive."),
  ("Melmalayanur Angala Parameswari Temple", 12.1600, 79.2300, "🛕", 4.4, "6:00 AM – 8:00 PM", 0,
   "Maasi Magam festival",
   "A powerful Amman temple famous for its night festival.",
   "The Angala Parameswari temple at Melmalayanur draws huge crowds for its Maasi Magam 'Mayana Kollai' festival, a dramatic overnight ritual."),
],
"virudhunagar": [
  ("Srivilliputhur Andal Temple", 9.5127, 77.6323, "🛕", 4.8, "6:00 AM – 12:30 PM, 4:00 – 9:00 PM", 0,
   "Aadi Pooram; Margazhi",
   "The temple whose 11-tier tower is on the Tamil Nadu state emblem.",
   "Srivilliputhur is the birthplace of the saint-poet Andal. Its 11-tier rajagopuram, about 59 m tall, is the model for the Tamil Nadu government's official emblem."),
  ("Grizzled Giant Squirrel Sanctuary", 9.4720, 77.6280, "🐿️", 4.4, "8:00 AM – 5:00 PM", 30,
   "November to February",
   "A hill forest protecting the rare grizzled giant squirrel.",
   "At the Western Ghats' foothills, this sanctuary protects the rare grizzled giant squirrel; in 2021 it merged with Megamalai to form Tamil Nadu's fifth tiger reserve."),
  ("Sivakasi (Fireworks town)", 9.4499, 77.7956, "🎆", 4.0, "Factory visits by permission only", 0,
   "Weekdays; busy before Deepavali",
   "The town that makes most of India's firecrackers and matches.",
   "Called 'Kutti Japan' by Gandhi for its industrious spirit, Sivakasi is the heart of India's fireworks, safety-match and printing industries. Factory visits need prior permission."),
  ("Ayyanar Falls, Rajapalayam", 9.4360, 77.4930, "💧", 4.2, "7:00 AM – 5:00 PM", 0,
   "After the monsoon (Oct–Jan)",
   "A Western Ghats waterfall west of Rajapalayam.",
   "Ayyanar Falls lies in the Western Ghats west of Rajapalayam, with a small Ayyanar shrine by the stream — a popular local weekend trek, best after the north-east monsoon."),
],
}

# ---------------------------------------------------------------------------
# Sample restaurant templates (FICTIONAL). {suffix, icon, veg, menu[(dish,price,slots)]}
# ---------------------------------------------------------------------------
BREAKFAST = [["07:00","11:00"]]
LUNCH = [["12:00","15:30"]]
DINNER = [["19:00","22:30"]]
ALLDAY = [["06:00","22:00"]]

REST_TEMPLATES = [
  {"suffix": "Veg Tiffin Centre", "icon": "🥞", "veg": True, "menu": [
    ("Idli", 30, BREAKFAST), ("Dosa", 55, [["07:00","11:00"],["17:00","21:00"]]),
    ("Veg Meals", 100, LUNCH), ("Filter Coffee", 20, ALLDAY)]},
  {"suffix": "Biryani House", "icon": "🍗", "veg": False, "menu": [
    ("Chicken Biryani", 150, [["12:00","16:00"],["19:00","23:00"]]),
    ("Mutton Biryani", 230, [["12:00","16:00"],["19:00","23:00"]]),
    ("Chicken 65", 130, [["12:00","23:00"]]), ("Parotta", 20, DINNER)]},
  {"suffix": "Mess", "icon": "🍛", "veg": False, "menu": [
    ("Idli", 30, BREAKFAST), ("Non-veg Meals", 130, LUNCH),
    ("Fish Fry", 150, [["12:00","22:00"]]), ("Dosa", 50, [["17:00","22:00"]])]},
  {"suffix": "Cafe & Bakery", "icon": "🧁", "veg": True, "menu": [
    ("Tea", 15, ALLDAY), ("Veg Puff", 25, [["10:00","20:00"]]),
    ("Sandwich", 60, [["10:00","21:00"]]), ("Cake Slice", 70, [["10:00","21:00"]])]},
]

def offset(lat, lng, i):
    """Small deterministic offset so demo pins don't overlap."""
    return round(lat + ((i % 5) - 2) * 0.006, 6), round(lng + ((i // 5 % 5) - 2) * 0.006, 6)

def build():
    districts = [{"key": k, "name": {"en": v[0], "ta": v[1], "hi": v[2]}, "lat": v[3], "lng": v[4]}
                 for k, v in DISTRICTS.items()]

    attractions, restaurants, services = [], [], []
    for k, (en, ta, hi, clat, clng) in DISTRICTS.items():
        # ---- attractions (real) ----
        for i, a in enumerate(A.get(k, [])):
            name, lat, lng, icon, rating, timings, entry, best, summary, history = a
            attractions.append({
                "id": f"{k}-a{i+1}", "district": k, "type": "attraction", "icon": icon,
                "name": name, "lat": lat, "lng": lng, "rating": rating,
                "timings": timings, "entry": entry,
                "bestTime": best, "summary": summary, "history": history})

        # ---- restaurants (sample) : 2 per district ----
        for i, tpl in enumerate(REST_TEMPLATES[:2] if k not in ("chennai","madurai","coimbatore")
                                else REST_TEMPLATES[:3]):
            lat, lng = offset(clat, clng, i + 1)
            restaurants.append({
                "id": f"{k}-r{i+1}", "district": k, "type": "restaurant", "icon": tpl["icon"],
                "name": f"{en} {tpl['suffix']}", "lat": lat, "lng": lng,
                "rating": round(4.0 + (i * 0.2), 1), "phone": f"+91 90000 {abs(hash(k))%9000+1000:04d}",
                "veg": tpl["veg"],
                "menu": [{"dish": d, "price": p, "slots": s} for (d, p, s) in tpl["menu"]]})

        # ---- services (sample) ----
        h_lat, h_lng = offset(clat, clng, 6)
        services.append({"id": f"{k}-htl", "district": k, "type": "hotel", "icon": "🏨",
                         "name": f"{en} Comfort Inn", "lat": h_lat, "lng": h_lng, "rating": 4.0,
                         "phone": f"+91 90000 {abs(hash(k+'h'))%9000+1000:04d}",
                         "note": "Rooms from ₹1,200 / night (sample)"})
        hs_lat, hs_lng = offset(clat, clng, 7)
        services.append({"id": f"{k}-hsp", "district": k, "type": "hospital", "icon": "🏥",
                         "name": f"Government Hospital, {en}", "lat": hs_lat, "lng": hs_lng,
                         "phone": "108", "open24": True})
        p_lat, p_lng = offset(clat, clng, 8)
        services.append({"id": f"{k}-pol", "district": k, "type": "police", "icon": "👮",
                         "name": f"{en} Police Station", "lat": p_lat, "lng": p_lng,
                         "phone": "100", "open24": True})
        a_lat, a_lng = offset(clat, clng, 9)
        services.append({"id": f"{k}-atm", "district": k, "type": "atm", "icon": "🏧",
                         "name": f"ATM – {en}", "lat": a_lat, "lng": a_lng, "open24": True})

    helplines = [
        {"key": "allInOne", "number": "112", "icon": "🆘", "big": True},
        {"key": "ambulance", "number": "108", "icon": "🚑"},
        {"key": "police", "number": "100", "icon": "🚓"},
        {"key": "fire", "number": "101", "icon": "🚒"},
        {"key": "tourist", "number": "1363", "icon": "🧳"},
        {"key": "women", "number": "1091", "icon": "👩"},
    ]

    db = {
        "meta": {
            "app": "TripWise – Smart Tourist Guide",
            "region": "Tamil Nadu (all 38 districts)",
            "demoLocation": {"lat": 10.79, "lng": 78.70, "label": "Tiruchirappalli (centre of TN)"},
            "note": "Attractions are real (coordinates approximate). Restaurants, hotels, ATMs and phone numbers are fictional sample data.",
            "counts": {}
        },
        "districts": districts,
        "attractions": attractions,
        "restaurants": restaurants,
        "services": services,
        "helplines": helplines,
    }
    db["meta"]["counts"] = {"districts": len(districts), "attractions": len(attractions),
                            "restaurants": len(restaurants), "services": len(services)}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False, indent=1)
    print("Wrote", OUT)
    print("Counts:", db["meta"]["counts"])

if __name__ == "__main__":
    build()
