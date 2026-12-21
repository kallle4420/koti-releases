# Kodin käyttöönotto

Tämä ohje vie läpi kaiken: asennuksen, IPTV:n, API-avaimet, kategorioiden karsimisen, saavutettavuuspalvelun, YouTuben mainosten ohituksen, nappien uudelleenmäärityksen ja kaikki ADB-komennot.

> Lyhyesti: asenna Koti Downloaderilla (koodi **6098254**) → avaa Koti → käy ohjattu käyttöönotto läpi (puhelimella tai kaukosäätimellä) → karsi kielet ja kategoriat niin, että nimikkeitä jää **alle 40 000** → ota saavutettavuuspalvelu käyttöön.

---

## 1. Asennus

### 1.1 Downloaderilla (suositus)

1. Asenna TV:lle **Downloader** (AFTVnews) Google Playsta.
2. Salli Downloaderille tuntemattomien sovellusten asennus: *TV:n asetukset → Yksityisyys / Tietoturva → Tuntemattomat sovellukset → Downloader*.
3. Avaa Downloader ja kirjoita osoitekenttään koodi **`6098254`** (tai osoite **http://aftv.news/6098254**) ja paina **Go**.
4. Uusin `koti.apk` latautuu. Valitse **Asenna** ja sitten **Avaa**. Downloaderin voi tämän jälkeen poistaa APK-tiedoston kysyessä (**Delete**), sillä päivitykset tulevat Kodin kautta.

### 1.2 Muut tavat

- Lataa `koti.apk` tämän sivun **Releases**-osiosta ja siirrä se TV:lle muistitikulla tai **Send Files to TV** -sovelluksella.
- ADB tietokoneelta tai puhelimelta: `adb install -r koti.apk` (katso kohta 8).

Android TV:llä valitse ensimmäisellä Home-painalluksella oletuskotinäkymäksi **Koti** ja **Aina**. Google TV:llä kotinäkymän korvaa saavutettavuuspalvelu (kohta 5).

**Päivitykset:** *Asetukset → Järjestelmä → Päivitykset → Tarkista päivitykset nyt*. Samasta kohdasta voi kytkeä automaattisen tarkistuksen ja tarkistuksen aina Kotia avattaessa. Päivitys asentuu vanhan päälle, ja asetukset säilyvät.

---

## 2. Ohjattu käyttöönotto

Koti näyttää ohjatun käyttöönoton **ensimmäisellä avauksella**, ennen etusivua. Se on pakollinen kerran, ja sen jälkeen sitä ei näytetä uudelleen. Jokaisella sivulla on yksi asia:

1. **Kieli** (toistaiseksi suomi).
2. **Täytetäänkö puhelimella vai kaukosäätimellä.** Puhelimella on helpointa: lue QR-koodi puhelimella (laitteiden pitää olla samassa kotiverkossa), niin tunnukset ja avaimet kirjoitetaan puhelimen sivulla. Tällä sivulla voi myös **palauttaa varmuuskopion** puhelimelta.
3. **IPTV-tunnukset:**
   - **Xtream Codes**: palvelimen osoite (esim. `http://palvelin.com:8080`), käyttäjätunnus ja salasana.
   - **M3U**: soittolistan osoite. Jos osoite on muotoa `…/get.php?username=…&password=…`, Koti muuntaa sen automaattisesti Xtreamiksi, jolloin elokuvat, sarjat ja TV-opas toimivat paremmin.
   - Jos et käytä IPTV:tä, valitse **En käytä IPTV:tä**.
4. **Lataus:** kanavat, elokuvat ja sarjat haetaan. Iso palvelu voi viedä muutaman minuutin.
5. **TMDB-avain** (kuvaukset, julisteet, trailerit). Elokuvien ja sarjojen läpikäynti alkaa heti, ja sen edistyminen näkyy oikeassa yläkulmassa ("TMDB n %") ensimmäisen kerran ajan.
6. **OMDb-avain** (IMDb- ja Rotten Tomatoes -arvosanat, palkinnot).
7. **MDBList-avain** (listat). Jokaisen avaimen kohdalla on QR-koodi sivulle, josta saat ilmaisen avaimen. Avaimet voi ohittaa ja lisätä myöhemmin.
8. **Maat ja kielet:** valitse kielitunnukset, joiden kategoriat jäävät näkyviin (esim. **FI** ja **EN**). Pidä nimikkeitä alle 40 000 (kohta 3).
9. **Ulkoasu:** etusivun tyyli ja värit. Lopussa näkyy arvio, milloin elokuvat ja sarjat ovat valmiina.

Jos vaihdat myöhemmin IPTV-tunnukset, Koti tekee vain latauksen ja kielivalinnan uudelleen.

### 2.1 TV-opas (EPG)

*Asetukset → IPTV ja TV-opas*: käytä palvelun omaa opasta tai lisää oma XMLTV-osoite. Kanavien logot voi hakea oppaasta. Samalla sivulla voi lisätä **varapalvelimet**, joita käytetään, jos pääpalvelin ei vastaa.

TV-näkymässä:
- **Oikea/vasen** liikkuu oppaassa ohjelma kerrallaan, **ylös/alas** vaihtaa kanavaa samaan kellonaikaan.
- Soittimessa **oikea nuoli** avaa opastilan: kuva pysyy koko ruudulla ja alhaalla näkyy neljän kanavan opas. **Back** sulkee sen.

---

## 3. Karsi kielet ja kategoriat: alle 40 000 nimikettä

IPTV-palveluissa on usein satoja tuhansia elokuvia ja jaksoja kymmenillä kielillä. Koti hakee jokaiselle näkyvälle elokuvalle ja sarjalle kuvauksen, kuvat, genret ja arvosanat ja tallentaa ne laitteelle. **Pidä näkyvien elokuvien ja sarjojen määrä alle 40 000:n.** Silloin:

- genret, haku, kokoelmat ja rivit valmistuvat kohtuullisessa ajassa
- ilmaisten API-avainten päivärajat (OMDb, MDBList) eivät kulu kieliin, joita et katso
- TV:n muisti ja tallennustila riittävät.

**Näin karsit:**

1. *Asetukset → IPTV ja TV-opas → Kategoriat: näytä ja piilota, kielisuodatus*.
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

Kaikki avaimet ovat ilmaisia henkilökohtaiseen käyttöön. Avaimet lisätään joko puhelimella (*Asetukset → Puhelin* → lue QR-koodi → *API-avaimet*, tai käyttöönotossa) tai TV:llä (*Asetukset → API-avaimet*). Puhelimella liittäminen on helpointa.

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
3. *Asetukset → Kaukosäädin* → **Mainosten ohitus (YouTube)** → päälle.
4. Rivillä näkyy, montako mainosta on ohitettu. Jos ohitus ei toimi, valitse **Näytä YouTuben toistotiedot** ja katso YouTubessa video, jossa on mainos. Ota kuva tiedoista vianetsintää varten.

Samalla sivulla voi kytkeä myös intron, kertauksen ja lopputekstien ohituksen.

---

## 7. Nappien uudelleenmääritys

1. Saavutettavuuspalvelun pitää olla päällä (kohta 5).
2. *Asetukset → Kaukosäädin* → lisää nappi → **paina kaukosäätimen nappia**, jota haluat muuttaa.
3. Valitse, muutetaanko **lyhyt** vai **pitkä painallus**, ja valitse toiminto:
   - Avaa sovellus
   - Avaa Kodin sivu (IPTV, Elokuvat, Sarjat …)
   - Avaa linkki tai syvälinkki
   - Toimi toisena nappina
   - Avaa pikavalikko (mm. uniajastin, TV-tulot)
   - Estä nappi
   - Napin oma toiminto.
4. Esimerkkejä: Netflix-nappi avaa IPTV:n, pitkä Home avaa pikavalikon, YouTube-nappi avaa Elokuvat.
5. Puhelimella voi käyttää kaukosäädintä: *Asetukset → Puhelin* → skannaa QR-koodi.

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
- **Koti tuntuu hitaalta heikommalla laitteella:** kytke *Asetukset → Ulkoasu → Suorituskyky → Kevyt tila* päälle. Se kevennää etusivua ja animaatioita.

---

## 10. Asetukset lyhyesti

Asetusten vasen valikko (1.3.8):

| Kohta | Mitä siellä on |
|---|---|
| Android | TV:n omat asetukset |
| Puhelin | QR-koodi puhelinsivulle: kaukosäädin, API-avaimet, kanavat, logot, taustakuva, varmuuskopio |
| Ulkoasu | Etusivun tyyli, tausta, kello, yläpalkki, korttikoko, kohdistus, fontti, värit, heron tummennus, kevyt tila |
| IPTV ja TV-opas | Tunnukset, varapalvelimet, opas, kategoriat ja kielisuodatus |
| Elokuvat ja sarjat | Rivit, teemarivit, MDBList-listat, suoratoistopalvelut, Fanart-logot ja -taustat |
| Trailerit | Trailerit heroissa, kesto ja koko |
| Soitin | Tekstitykset, viiveet, yötila, intron ohitus, esikatselukuvat |
| Urheilu | Sarjat, suosikkikanavat, muistutukset, lajien piilotus |
| Näytönsäästäjä | Viive, tyyli, lista ja TV:n sammutus |
| Katsotut | Katsottujen lista ja merkinnät |
| API-avaimet | TMDB, OMDb, MDBList, SubDL, Fanart, Trakt |
| VPN | WireGuard |
| Kaukosäädin | Nappien uudelleenmääritys, mainosten ohitus, pikavalikko |
| Järjestelmä | Saavutettavuus, päivitykset, vianraportti, tietolähteet |
