# TripWise – Smart Tourist Guide 🧭
**Explore More. Travel Smarter.**
Hackathon demo · ECE Department · University VOC College of Engineering, Thoothukudi
Team: Ragavi A. M · Thiviya A · Jerolin J · Shameena Fathima N

A working web-app prototype of the six features from our presentation. It uses plain HTML, CSS and JavaScript,
so there is **no build step, no install and no API key**.

### 🌍 Covers all 38 districts of Tamil Nadu — from a JSON database
Every place lives in a **database file, `data/places.json`** (not hardcoded). Use the **District**
dropdown at the top of the Explore tab to pick any of the 38 districts — the places, food guide, map
and emergency list all change to that district, and the map recenters automatically. "All districts"
shows everything together, sorted by distance.

- **95 real tourist attractions** across the state (famous temples, hills, beaches, forts, falls).
- **Restaurants, hotels, hospitals, police stations and ATMs are sample data** generated per district
  so the food guide and SOS tab work everywhere. Replace them with real details when you have them.

---

## 🚀 Deploy in 1 minute (pick one)

### Option A — Netlify Drop (easiest, free, no Git needed)
1. Unzip this folder.
2. Open **https://app.netlify.com/drop** and log in (a free account is enough).
3. **Drag the whole `tripwise` folder** onto the page.
4. You get a live `https://….netlify.app` link. Share it with the judges. ✅

### Option B — Upload just ONE file
The file `single-file/index.html` holds the complete app in one file.
Upload it to any static host, such as Netlify Drop, GitHub Pages, Tiiny.host or your college server, and it works.

### Option C — GitHub Pages (free, permanent link)
1. Create a new public repository on GitHub, for example `tripwise`.
2. Click **Add file → Upload files** and drag in everything *inside* this folder. Then click **Commit**.
3. Go to **Settings → Pages**. Set **Source: Deploy from a branch** and **Branch: `main` / root**, then click **Save**.
4. After about a minute, your site is live at `https://<your-username>.github.io/tripwise/`.

### Option D — Vercel
Go to **https://vercel.com/new**, import the GitHub repo from Option C, and click **Deploy**. You don't need to change any settings.

> 💡 **Use the HTTPS link on your phone for the demo.** Browsers only allow live location and voice commands on
> `https://` sites (or `localhost`). All of the hosts above give you HTTPS automatically.

---

## 💻 Run it on your laptop

- **Quickest:** open **`single-file/index.html`** (double-click). Everything works offline — the database is built in. *(The main `index.html` needs a web server or the start script below, because it loads the database over the network.)*
- **With live location** (needs Python):
  - Windows: double-click **`start-windows.bat`**
  - Mac / Linux: run `sh start-mac-linux.sh`
  - Your browser opens at `http://localhost:8000`.

An internet connection is needed for the map tiles and road routing. The lists, food guide, voice and SOS features work without it.

---

## ✨ Features (matching the slides)

| # | Feature | Where in the app | How it works |
|---|---------|------------------|--------------|
| 1 | 📍 Location-based guide | **Explore** tab | Browser GPS finds your location, and places are sorted by distance (Haversine formula). Use the **District** dropdown to focus on any of Tamil Nadu's 38 districts. If you're far from the state, the app uses a demo location (centre of Tamil Nadu). |
| 2 | 🏛️ Place information | Tap any place | Shows history, importance, timings, entry fee and the best time to visit. |
| 3 | 🗺️ Smart navigation | **Map** tab / 🧭 buttons | OpenStreetMap + Leaflet (free). The road route comes from OSRM, with distance and car/walking time. The **Open in Google Maps** button gives turn-by-turn directions. |
| 4 | 🍴 Smart food guide | **Food** tab | *"What can I eat now?"* Each dish shows its time slots with a live status: AVAILABLE / CLOSING SOON / STARTS IN X MIN / NOT AVAILABLE. Use the **Time** dropdown to demo morning, lunch and night. |
| 5 | 🔊 Voice & language | 🎤 button + language menu | UI in English, தமிழ் and हिन्दी. 🔊 **Listen** reads place details aloud. 🎤 understands commands like *"food"*, *"hospital"*, *"dosa"*, *"உணவு"*, *"अस्पताल"*. |
| 6 | 🚨 Emergency help | **SOS** tab | One-tap calls to 112, 108, 100, 101, 1363 (tourist) and 1091 (women). **Share my location** sends a Google Maps link. The tab also lists the nearest hospitals and police stations. |

### 🎤 Suggested demo script for judges
1. Open the app. It detects the location, and nearby places appear sorted by distance.
2. Open the **District** dropdown and switch between districts — Madurai, Nilgiris (Ooty), Kanyakumari, Thanjavur — and show the list and map changing for each. Mention all 38 districts come from `data/places.json`.
3. Pick **Madurai** and open **Meenakshi Amman Temple** to see its history and timings, then tap 🔊 **Listen**.
4. Tap **Navigate** to see the route, distance and travel time.
5. Go to the **Food** tab and change the time from *8:00 AM* to *1:00 PM* to *8:00 PM*. Watch dishes change between AVAILABLE and NOT AVAILABLE.
6. Switch the language to **தமிழ்**. The whole app changes.
7. Tap 🎤 and say *"hospital"*. The app jumps to the **SOS** tab.

---

## 🗄️ The database (`data/places.json`)
All places live in one JSON database file the app loads at startup:
```json
{
  "districts":  [ { "key": "madurai", "name": {"en":"Madurai","ta":"மதுரை","hi":"मदुरै"}, "lat": 9.93, "lng": 78.12 } ],
  "attractions":[ { "id":"madurai-a1", "district":"madurai", "name":"Meenakshi Amman Temple",
                    "lat":9.9195, "lng":78.1193, "rating":4.8, "timings":"...", "entry":0,
                    "summary":"...", "history":"..." } ],
  "restaurants":[ { "id":"madurai-r1", "district":"madurai", "name":"Madurai Mess",
                    "menu":[ {"dish":"Idli","price":30,"slots":[["07:00","11:00"]]} ] } ],
  "services":   [ { "id":"madurai-hsp", "district":"madurai", "type":"hospital", "name":"...", "phone":"108" } ]
}
```
- `name`, `summary` etc. can be a plain string (shown in every language) or an object `{en, ta, hi}`.
- To **edit data by hand**, open `data/places.json` and change or add entries.
- To **regenerate** it, edit `build/generate_db.py` (the attraction tables are at the top) and run
  `python3 build/generate_db.py`.

## 📁 Project structure
```
tripwise/
├── index.html              ← app layout (4 tabs + detail sheet)
├── css/style.css           ← styles (mobile-first, dark-mode aware)
├── js/i18n.js              ← English / Tamil / Hindi UI text
├── js/app.js               ← all app logic (loads the database)
├── data/places.json        ← THE DATABASE: all 38 districts' places  ← EDIT THIS
├── build/generate_db.py    ← regenerates data/places.json
├── build/bundle.py         ← rebuilds single-file/index.html
├── assets/logo.svg
├── manifest.json           ← lets phones "Add to Home screen"
├── single-file/index.html  ← whole app + database in one file (for offline / easy upload)
├── start-windows.bat / start-mac-linux.sh
└── README.md
```

> ⚠️ **Why two versions?** The normal app **fetches** `data/places.json`, which browsers only allow over
> `http(s)://` — i.e. on a web host or via the start script, **not** by double-clicking `index.html` from disk.
> For offline / double-click use, open **`single-file/index.html`**, which has the database built in.
> After editing the data, run `python3 build/bundle.py` to refresh the single-file copy.

---

## ⚠️ Demo data note
Coordinates are approximate. **Restaurant names, hotels, ATMs, phone numbers and menus are fictional sample data.** Check timings before relying on them.
The national helpline numbers (112, 108, 100, 101, 1363, 1091) are real Indian numbers.

## 🔮 Future scope (from our slides)
AI chatbot · personalised recommendations · AR navigation · offline maps · live crowd information · real-time restaurant availability.
For a real version, move `data.js` into a database (for example Firebase or Supabase) and give restaurant owners a simple page where they can mark dishes as available or sold out.

## 🛠️ Tech & credits
HTML5 · CSS3 · JavaScript (no framework) · [Leaflet](https://leafletjs.com) · map data © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors · routing by [OSRM](https://project-osrm.org) public demo server · Web Speech API.
