"""Certificate data: which scenery suits each Name, and the list of countries with flags.
To add a picture: save it as static/img/cert/<scene>.webp (900 x 1350). Until then the stand-in is used."""
import pathlib, re, unicodedata, json
R = pathlib.Path(__file__).parent
# scene: (stand-in from static/img, Names it suits)
SCENES = {
 "ocean": ("lake", "Al-Wasi'; Al-Basit; Al-Muhit; Al-Halim; Al-Ghani; Al-Karim"),
 "stars": ("clouds", "Al-Basir; Ar-Raqib; Al-Khabir; Al-Alim; Al-Muhsi; Ash-Shahid; Al-Hasib; Al-Hakim"),
 "rain": ("garden", "Al-Muhyi; Al-Hayy; Al-Mu'id; Al-Ba'ith"),
 "spring": ("lake", "At-Tayyib; Al-Quddus; At-Tawwab; Al-Ghafur; Al-Ghaffar; Al-Afuww; As-Subbuh"),
 "light": ("clouds", "An-Nur; Az-Zahir; Al-Mubin; Al-Haqq; Al-Fattah; Ar-Rafi'"),
 "path": ("summit", "Al-Hadi; Ar-Rashid; Al-Muqaddim; Al-Wajid; An-Nasir"),
 "roses": ("garden", "Al-Wadud; Al-Jamil; Al-Hayiyy"),
 "harvest": ("lavender", "Ar-Razzaq; Al-Muqit; Al-Mughni; Al-Jami'; Al-Mu'ti; Al-Wahhab; Al-Mannan"),
 "desert": ("lavender", "As-Sabur; Al-Qabid; Al-Awwal; Al-Mani'"),
 "waterfall": ("summit", "Al-Qadir; Al-Qawiyy; Al-Jabbar; Al-Muqtadir"),
 "moon": ("lake", "Al-Witr; Al-Ahad; Al-Wahid"),
 "storm": ("clouds", "Al-Qahhar; Al-Muntaqim; Ad-Darr; Al-Jalil; Dhul-Jalali wal-Ikram; Al-Mudhill; Al-Khafid"),
 "tree": ("summit", "Al-Qayyum; Al-Baqi; Al-Warith; Al-Hafiz; Ar-Rabb; Al-Waliyy; Al-Wali"),
 "autumn": ("lavender", "Al-Mu'akhkhir; Al-Akhir; Al-Mumit"),
 "mist": ("valley", "Al-Batin; As-Sittir; As-Sami'; Al-Qarib; Al-Mujib; Dhikr"),
 "palace": ("garden", "Al-Malik; Malik al-Mulk; As-Sayyid; Al-Mu'izz; Ash-Shakir"),
 "mirror": ("lake", "Al-'Adl; Al-Muqsit; Al-Hakam"),
 "flowers": ("garden", "Al-Musawwir; Al-Bari'; Al-Khaliq; Al-Badi'; Al-Mubdi'"),
 "blossom": ("lavender", "Al-Latif; Ar-Rafiq; Ar-Ra'uf; Al-Hafiyy; Ash-Shafi"),
 "rainbow": ("valley", "Ar-Rahman; Ar-Rahim; Al-Barr; Al-Muhsin; An-Nafi'"),
 "sunflowers": ("lavender", "Ash-Shakur; Al-Hamid"),
 "bay": ("lake", "As-Salam; Al-Mu'min; Al-Wakil; As-Samad; Al-Muhaymin"),
 "peaks": ("clouds", "Al-'Aliyy; Al-Muta'ali; Al-Kabir; Al-'Azim; Al-Mutakabbir; Al-'Aziz; Al-Matin; Al-Majid"),
}
def key(t): return re.sub("[^a-z]", "", unicodedata.normalize("NFD", t).lower())
BY = {}
for s, (_, names) in SCENES.items():
    for t in names.split("; "): assert key(t) not in BY, t; BY[key(t)] = s
def picture(tr):
    s = BY[key(tr)]
    if (R / f"static/img/cert/{s}.webp").exists(): return f"cert/{s}.webp"
    return {"valley": "valley-tall-900.webp"}.get(SCENES[s][0], SCENES[s][0] + "-tall.webp")
COUNTRIES = json.loads((R / "countries.json").read_text(encoding="utf8"))   # [[flag file, name], ...]; flags from flag-icons (MIT)
