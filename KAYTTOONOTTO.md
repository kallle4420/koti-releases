# Kodin käyttöönotto

Tämä ohje vie läpi kaiken: asennuksen, IPTV:n, API-avaimet, kategorioiden karsimisen, saavutettavuuspalvelun, YouTuben mainosten ohituksen, nappien uudelleenmäärityksen ja kaikki ADB-komennot.

> Lyhyesti: asenna `koti.apk` → avaa Koti → skannaa QR-koodi puhelimella → anna IPTV-tunnukset → karsi kielet ja kategoriat niin, että nimikkeitä jää **alle 40 000** → lisää API-avaimet → ota saavutettavuuspalvelu käyttöön.

---

## 1. Asennus

1. Lataa uusin `koti.apk` tämän sivun **Releases**-osiosta.
2. Siirrä tiedosto TV:lle jollakin näistä tavoista:
   - **Downloader** -sovellus (Google Play): kirjoita Releases-sivun osoite ja lataa `koti.apk`.
   - **Send Files to TV** tai muistitikku.
   - ADB tietokoneelta tai puhelimelta: `adb install -r koti.apk` (katso kohta 8).
3. Salli tarvittaessa tuntemattomien sovellusten asennus: *Asetukset → Yksityisyys / Tietoturva → Tuntemattomat sovellukset* → salli sovellukselle, jolla asennat.
4. Avaa Koti. Kun TV kysyy oletuskotinäkymää, valitse **Koti** ja **Aina**. Google TV:llä kotinäkymän korvaa saavutettavuuspalvelu (kohta 5).

Päivitykset: *Asetukset → Tarkista päivitys*. Koti lataa uuden version tältä sivulta itse.

---

## 2. IPTV:n käyttöönotto

### 2.1 Aloitus puhelimella (suositus)

1. Koti näyttää ensimmäisellä käynnistyksellä **QR-koodin**. Skannaa se puhelimella. Puhelimen ja TV:n pitää olla samassa kotiverkossa.
2. Puhelimeen aukeaa Kodin aloitussivu. Valitse palvelun tyyppi:
   - **Xtream Codes**: palvelimen osoite (esim. `http://palvelin.com:8080`), käyttäjätunnus ja salasana.
   - **M3U**: soittolistan osoite. Jos osoite on muotoa `…/get.php?username=…&password=…`, Koti muuntaa sen automaattisesti Xtreamiksi, jolloin elokuvat, sarjat ja TV-opas toimivat paremmin.
3. Paina **Tarkista ja jatka**. Koti testaa yhteyden palveluun.
4. Seuraavilla sivuilla voi liittää API-avaimet (kohta 4). Ne voi lisätä myös myöhemmin.

### 2.2 Lataus ja kielisuodatus

1. TV:lle aukeaa latausnäkymä, joka hakee kanavat, elokuvat ja sarjat. Iso palvelu voi viedä muutaman minuutin.
2. Seuraavaksi Koti kysyy **kielet**: valitse ne kielitunnukset, joiden kategoriat jäävät näkyviin (esim. **FI** ja **EN**). Muut kategoriat piilotetaan.
3. Lopuksi Koti kysyy, otetaanko lisätietojen API:t käyttöön.

### 2.3 TV-opas (EPG)

*Asetukset → IPTV/EPG → EPG*: käytä palvelun omaa opasta tai lisää oma XMLTV-osoite. Kanavien logot voi hakea oppaasta.

---

## 3. Karsi kielet ja kategoriat: alle 40 000 nimikettä

IPTV-palveluissa on usein satoja tuhansia elokuvia ja jaksoja kymmenillä kielillä. Koti hakee jokaiselle näkyvälle elokuvalle ja sarjalle kuvauksen, kuvat, genret ja arvosanat ja tallentaa ne laitteelle. **Pidä näkyvien elokuvien ja sarjojen määrä alle 40 000:n.** Silloin:

- genret, haku, kokoelmat ja rivit valmistuvat kohtuullisessa ajassa
- ilmaisten API-avainten päivärajat (OMDb, MDBList) eivät kulu kieliin, joita et katso
- TV:n muisti ja tallennustila riittävät.

**Näin karsit:**

1. *Asetukset → IPTV/EPG → Kategoriat: näytä ja piilota, kielisuodatus*.
2. Valitse **Kielet…** ja jätä vain ne kielet, joita oikeasti katsot (esim. FI, EN). Muiden kielten kategoriat piiloutuvat kerralla.
3. Käy lista läpi ja piilota OK:lla yksittäiset turhat kategoriat, esimerkiksi:
   - toisen maan ja kielen kokoelmat (TR, AR, IN, PL, DE …)
   - aikuisviihde, 24/7-kanavat, karaoke, "Multi-Sub" ja tuplana olevat 4K- tai 3D-kategoriat
   - vanhat "Arkisto"- tai "Classic"-kategoriat, jos et katso niitä.
4. Tarkista määrä: *Elokuvat* ja *Sarjat* → **Kategoriat** näyttää jokaisen kategorian nimikemäärän. Laske elokuvat ja sarjat yhteen ja karsi, kunnes summa on alle 40 000.
5. Piilotettuja kategorioita voi palauttaa samasta paikasta milloin tahansa.

Vinkki: aloita tiukasti (esim. vain FI + EN) ja lisää myöhemmin, jos jotain puuttuu.

---

## 4. API-avaimet

Kaikki avaimet ovat ilmaisia henkilökohtaiseen käyttöön. Avaimet lisätään joko puhelimella (*Asetukset → Puhelin kaukosäädin → Asetukset → API-avaimet*, tai aloitussivulla) tai TV:llä (*Asetukset → API-avaimet*). Puhelimella liittäminen on helpointa.

| Avain | Mihin | Pakollinen? |
|---|---|---|
| TMDB | kuvaukset, julisteet, trailerit, näyttelijät, genret, kokoelmat, suoratoistopalvelut | **Suositeltu, lähes kaikki tarvitsee tämän** |
| OMDb | IMDb- ja Rotten Tomatoes -arvosanat | suositeltu |
| MDBList | omat listat riveiksi, HERO-lista, näytönsäästäjän lista, lisäarviot | valinnainen |
| SubDL | tekstitysten haku | valinnainen |
| Fanart.tv | näytönsäästäjän taustakuvat ja logot | valinnainen |
| Trakt | katseluhistorian synkronointi | valinnainen |

Intro- ja lopputekstikohdat (TheIntroDB) toimivat ilman avainta.

### 4.1 TMDB
1. Luo tili: **themoviedb.org** → *Join TMDB*. Vahvista sähköposti.
2. Profiilikuvake → *Settings* → **API** → *Create* / *Request an API key* → valitse **Developer**.
3. Täytä lomake: käyttötarkoitukseksi riittää esim. "Personal TV launcher", sivustoksi voi laittaa tämän sivun osoitteen.
4. Kopioi **API Read Access Token** (pitkä) tai **API Key** (lyhyt). Koti hyväksyy kumman tahansa.

### 4.2 OMDb
1. Mene **omdbapi.com** → *API Key*.
2. Valitse **FREE (1 000 daily limit)**, anna sähköposti ja nimi.
3. Avaa sähköpostiin tullut aktivointilinkki. Avain on samassa viestissä.

### 4.3 MDBList
1. Kirjaudu **mdblist.com** (esim. Google-, Trakt- tai Discord-tunnuksilla).
2. Oikean yläkulman valikko → *Preferences* → kohta **API Access** → *Generate* / kopioi **API key**.
3. Listat lisätään Kodissa: *Asetukset → Elokuvat ja sarjat → MDBList-listat* (IMDb Top 250, suosituimmat listat, haku tai oma osoite).

### 4.4 SubDL
1. Rekisteröidy **subdl.com**.
2. Kirjaudu → oma paneeli (*Panel / Account*) → **API Key** → kopioi.
3. Soittimen asetuksissa voi valita automaattisen tekstityskielen (esim. FI) ja haun SubDL:stä.

### 4.5 Fanart.tv
1. Rekisteröidy **fanart.tv**.
2. Kirjaudu → profiili → **API** → *Get an API key* (Personal API key) → kopioi.

### 4.6 Trakt
1. Kirjaudu **trakt.tv** → mene osoitteeseen **trakt.tv/oauth/applications** → *New Application*.
2. Täytä:
   - **Name**: `Koti`
   - **Redirect uri**: `urn:ietf:wg:oauth:2.0:oob`
   - muut kentät voi jättää tyhjiksi.
3. Tallenna ja kopioi **Client ID** ja **Client Secret** Kotiin (*API-avaimet → Trakt*).
4. Valitse TV:llä **Trakt-tili**. Koti näyttää koodin ja QR-koodin: avaa **trakt.tv/activate** puhelimella ja syötä koodi.
5. Halutessasi valitse Trakt-tilin kohdasta **Tuo katsotut elokuvat Traktista**, niin Traktissa katsotut elokuvat saavat Kodissa ✓-merkin.

### 4.7 Suoratoistopalvelut (ei avainta)
*Asetukset → Elokuvat ja sarjat → Suoratoistopalvelut*: ruksi palvelut, jotka sinulla on (Netflix, Disney+, Max, Viaplay …), ja valitse maa. Tämä vaatii TMDB-avaimen.

### 4.8 WireGuard-VPN (valinnainen)
Puhelimella: *Puhelinsivu → VPN (WireGuard)* → valitse VPN-palveluntarjoajasi `.conf`-tiedosto tai liitä sen sisältö → **Tallenna ja ota käyttöön**. Yläpalkkiin tulee VPN-kytkin.

---

## 5. Saavutettavuuspalvelu (kotinäkymä, napit, mainosten ohitus)

Kodin saavutettavuuspalvelu hoitaa kolme asiaa:
- palauttaa Kodin aina, kun painetaan Home-nappia (Google TV:llä tämä korvaa Googlen kotinäkymän)
- nappien uudelleenmäärityksen
- YouTuben mainosten ohituksen.

**Normaali tapa:** *Asetukset → Järjestelmä → Saavutettavuus* (tai Android-asetukset → *Järjestelmä → Esteettömyys*) → **Koti** → päälle.

### 5.1 Jos kytkin on harmaa tai ei käänny päälle

Android 13+ estää saavutettavuuden sovelluksilta, joita ei ole asennettu Google Playstä ("Rajoitettu asetus"). Kokeile järjestyksessä:

1. **Ilman ADB:tä:** *Android-asetukset → Sovellukset → Koti* → oikean yläkulman kolme pistettä tai valikkonappi → **Salli rajoitetut asetukset**. Yritä sitten uudelleen. Kaikissa TV:issä tätä valikkoa ei ole.
2. **ADB:llä**, salli rajoitetut asetukset:
   ```
   adb shell appops set fi.koti.tv ACCESS_RESTRICTED_SETTINGS allow
   ```
   Kytke sen jälkeen palvelu päälle asetuksista tavalliseen tapaan.
3. **ADB:llä**, kytke palvelu suoraan päälle:
   ```
   adb shell settings put secure enabled_accessibility_services fi.koti.tv/fi.koti.tv.HomeGuard
   adb shell settings put secure accessibility_enabled 1
   ```
   ⚠️ Ensimmäinen komento korvaa muut päällä olevat saavutettavuuspalvelut. Jos sinulla on jokin muu palvelu, tarkista ensin `adb shell settings get secure enabled_accessibility_services` ja lisää Koti listaan kaksoispisteellä erotettuna.
4. **Suositus lisäksi:** anna Kodille lupa pitää palvelu itse päällä. Google TV sammuttaa joskus sivusta ladattujen sovellusten palvelut esim. päivityksen jälkeen, ja tällä luvalla Koti kytkee sen takaisin:
   ```
   adb shell pm grant fi.koti.tv android.permission.WRITE_SECURE_SETTINGS
   ```

---

## 6. YouTuben mainosten ohitus

1. Saavutettavuuspalvelun pitää olla päällä (kohta 5).
2. Anna Kodille ilmoitusten käyttöoikeus, jolla se näkee YouTuben toistotiedot. Tämä tehdään kerran ADB:llä:
   ```
   adb shell cmd notification allow_listener fi.koti.tv/fi.koti.tv.remap.MediaListener
   ```
3. *Asetukset → Nappien uudelleenmääritys* → **Mainosten ohitus (YouTube)** → päälle.
4. Rivillä näkyy, montako mainosta on ohitettu. Jos ohitus ei toimi, valitse **Näytä YouTuben toistotiedot** ja katso YouTubessa video, jossa on mainos. Ota kuva tiedoista vianetsintää varten.

Samalla sivulla voi kytkeä myös intron, kertauksen ja lopputekstien ohituksen.

---

## 7. Nappien uudelleenmääritys

1. Saavutettavuuspalvelun pitää olla päällä (kohta 5).
2. *Asetukset → Nappien uudelleenmääritys* → lisää nappi → **paina kaukosäätimen nappia**, jota haluat muuttaa.
3. Valitse, muutetaanko **lyhyt** vai **pitkä painallus**, ja valitse toiminto:
   - Avaa sovellus
   - Avaa Kodin sivu (IPTV, Elokuvat, Sarjat …)
   - Avaa linkki tai syvälinkki
   - Toimi toisena nappina
   - Avaa pikavalikko (mm. uniajastin, TV-tulot)
   - Estä nappi
   - Napin oma toiminto.
4. Esimerkkejä: Netflix-nappi avaa IPTV:n, pitkä Home avaa pikavalikon, YouTube-nappi avaa Elokuvat.
5. Puhelimella voi käyttää kaukosäädintä: *Asetukset → Puhelin kaukosäädin* → skannaa QR-koodi.

Jos käytössä oli aiemmin erillinen Napinvaihtaja-sovellus, poista se, jotta napit eivät toimi kahdesti.

---

## 8. ADB: miten ja kaikki komennot

### 8.1 ADB käyttöön

1. TV:llä: *Asetukset → Järjestelmä → Tietoja* → paina **Android TV OS -koontiversiota** 7 kertaa, jolloin kehittäjäasetukset aukeavat.
2. *Asetukset → Järjestelmä → Kehittäjäasetukset* → **USB-virheenkorjaus** päälle (Google TV:llä myös **Langaton virheenkorjaus**, jos se löytyy).
3. Katso TV:n IP-osoite: *Asetukset → Verkko ja internet → oma Wi-Fi*.
4. Yhdistä:
   - **Puhelimella** (Android): sovellus **Bugjaeger**, **Remote ADB Shell** tai **LADB**. Yhdistä TV:n IP-osoitteeseen (portti 5555) ja hyväksy yhteys TV:llä. Kirjoita komennot ilman alun `adb shell` -osaa, jos sovellus avaa jo valmiin shellin.
   - **Tietokoneella**: asenna Googlen *Platform Tools*, ja aja `adb connect TV:N-IP:5555`. Hyväksy yhteys TV:llä ja aja komennot.

### 8.2 Kaikki komennot

| Tarkoitus | Komento |
|---|---|
| Asenna tai päivitä APK | `adb install -r koti.apk` |
| Salli rajoitetut asetukset (saavutettavuus) | `adb shell appops set fi.koti.tv ACCESS_RESTRICTED_SETTINGS allow` |
| Saavutettavuuspalvelu suoraan päälle | `adb shell settings put secure enabled_accessibility_services fi.koti.tv/fi.koti.tv.HomeGuard` |
| …ja saavutettavuus päälle | `adb shell settings put secure accessibility_enabled 1` |
| Koti pitää palvelun itse päällä | `adb shell pm grant fi.koti.tv android.permission.WRITE_SECURE_SETTINGS` |
| YouTuben toistotiedot (mainosten ohitus) | `adb shell cmd notification allow_listener fi.koti.tv/fi.koti.tv.remap.MediaListener` |
| VPN-lupa, jos lupaikkuna ei aukea | `adb shell appops set fi.koti.tv ACTIVATE_VPN allow` |
| VPN aina päällä | `adb shell settings put secure always_on_vpn_app fi.koti.tv` |
| Estä liikenne ilman VPN:ää (lukitus) | `adb shell settings put secure always_on_vpn_lockdown 1` |
| Poista VPN-lukitus | `adb shell settings put secure always_on_vpn_lockdown 0` |
| Tarkista päällä olevat saavutettavuuspalvelut | `adb shell settings get secure enabled_accessibility_services` |

Kun komennot on ajettu, kehittäjäasetusten virheenkorjauksen voi kytkeä pois.

---

## 9. Ongelmia?

- **Home-nappi avaa Googlen kotinäkymän:** saavutettavuuspalvelu on pois päältä. Katso kohta 5 ja aja `pm grant … WRITE_SECURE_SETTINGS`.
- **Rivit ja genret ovat tyhjiä tai "valmistellaan" kestää kauan:** näkyvissä on liikaa nimikkeitä (kohta 3) tai TMDB-avain puuttuu.
- **Arvosanat puuttuvat:** OMDb:n päiväraja (1 000) on täynnä. Tiedot täydentyvät seuraavana päivänä.
- **Puhelin ei saa yhteyttä TV:hen:** laitteiden pitää olla samassa verkossa. Jos VPN on päällä, kytke *Kotiverkko tunnelin ohi* päälle VPN-asetuksista.
- **Vianraportti:** *Asetukset → Järjestelmä → Vianraportti* näyttää osoitteen ja PIN-koodin, joilla lokin saa puhelimelle.
