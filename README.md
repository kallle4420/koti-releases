# Koti – kotinäkymä Android TV:lle ja Google TV:lle

Koti korvaa TV:n oman aloitusnäkymän. Sen tilalle tulee selkeä, nopea ja mainokseton koti, joka kokoaa yhteen paikkaan sovellukset, IPTV-kanavat, elokuvat, sarjat ja urheilun.

Tämä repo sisältää vain **valmiit asennuspaketit** (`koti.apk`). Lähdekoodi on erillisessä yksityisessä repossa.

📘 **[Täydellinen käyttöönotto-ohje](KAYTTOONOTTO.md)**: IPTV, API-avaimet, kategorioiden karsiminen, saavutettavuus, YouTuben mainosten ohitus, nappien uudelleenmääritys ja kaikki ADB-komennot.

---

## Mitä hyötyä Kodista on

- **Ei mainoksia eikä suosituksia, joita et pyytänyt.** Google TV:n aloitusnäkymä täyttyy mainoksista ja palveluiden nostoista. Kodissa näkyy vain se, mitä itse käytät.
- **Kaikki yhdessä paikassa.** Sovellukset, suorat kanavat, TV-opas, elokuvat, sarjat ja urheilu löytyvät samasta yläpalkista. Erillistä IPTV-sovellusta ei tarvita.
- **Elokuvat ja sarjat näyttävät suoratoistopalvelulta.** IPTV-palvelun kirjastoon haetaan kuvaukset, julisteet, trailerit, näyttelijät ja arvosanat (IMDb, Rotten Tomatoes).
- **Nopea.** Tiedot tallennetaan laitteelle, joten haku, kategoriat ja genret toimivat heti eivätkä odota verkkoa.
- **Kaukosäädin omaan käyttöön.** Napit voi määrittää uudelleen, ja puhelinta voi käyttää kaukosäätimenä.
- **Asetukset puhelimella.** Pitkät osoitteet, tunnukset ja API-avaimet kirjoitetaan puhelimella, ei TV:n näppäimistöllä.

---

## Ominaisuudet

### Etusivu
- Iso HERO-näkymä: valitun kohteen kuva tai traileri, kuvaus ja painikkeet.
- Rivit: Jatka katsomista, sovellukset, suosikkikanavat sekä elokuva- ja sarjarivit.
- Yläpalkki: Haku, Etusivu, Sovellukset, IPTV, Elokuvat, Sarjat, Urheilu ja Asetukset.
- Väriteema on vaihdettavissa. Näytönsäästäjä näyttää elokuvien julisteita valitusta MDBList-listasta, ja TV voi sammua sen jälkeen itsestään.

### IPTV ja TV-opas
- Tuki Xtream Codes -palveluille ja M3U-soittolistoille.
- TV-näkymässä kategoriat ovat vasemmalla ja kanavat ohjelmatietoineen oikealla. Mukana on esikatselu.
- TV-opas (EPG) on palvelulta tai omasta XMLTV-osoitteesta.
- Suosikit ja omat kanavaryhmät. Kanavia voi järjestää, piilottaa ja nimetä uudelleen.
- Kielitunnukset tunnistetaan automaattisesti (FI, UK, SE, NL, TR …), ja vieraskieliset kategoriat voi suodattaa pois.
- Saman kanavan eri laadut (4K, FHD, HD, SD) voi yhdistää yhdeksi kanavaksi. Laatu valitaan soittimesta.

### Elokuvat ja sarjat
- Kategoriat ja automaattiset genret.
- Suodattimet: vuosi, maa ja järjestys (IMDb, Rotten Tomatoes, uusimmat, nimi).
- Tietosivulla on kuvaus, arvosanat, traileri, näyttelijät, kokoelma ja suositukset.
- Elokuvan eri versiot (laatu ja ääni) näkyvät yhtenä korttina.
- Kokoelmat (esim. elokuvasarjat) näyttävät, montako osaa kokoelmasta löytyy ja montako niitä on yhteensä.
- Oma lista, katsotut-merkinnät, Uudet jaksot -rivi ja "Arvo katsottavaa".
- MDBList-listat omina riveinään (esim. IMDb Top 250).

### Urheilu
- Tämän päivän urheilu poimitaan TV-oppaasta: Nyt käynnissä, Tänään myöhemmin ja lajeittain.

### Soitin
- Ääniraidat, tekstitykset ja automaattinen tekstityskieli. Puuttuvia tekstityksiä voi hakea SubDL:stä.
- Ääni- ja tekstitysviive, yötila ja kuvasuhteet.
- Kelaus suorassa lähetyksessä, edellinen kanava ja kanavalista soittimessa.
- Intron ohitus ja lopputeksteissä "Katso seuraava".

### Kaukosäädin ja puhelin
- Kaukosäätimen napit voi määrittää uudelleen. Mukana on pikavalikko, uniajastin, mainosten ja introjen ohitus sekä tulojen vaihto.
- Puhelin kaukosäätimenä QR-koodilla.
- Puhelimella voi muokata kategorioita, kanavia ja TV-opasta, yhdistää kanavia, syöttää API-avaimet ja tehdä varmuuskopion.

---

## Käyttöönotto

Tarkat ohjeet vaihe vaiheelta: **[KAYTTOONOTTO.md](KAYTTOONOTTO.md)**.

### 1. Asenna
1. Lataa uusin `koti.apk` kohdasta **Releases → Latest**.
2. Siirrä tiedosto TV:lle, esimerkiksi Downloader-sovelluksella tai USB-tikulla, ja asenna se. Salli ensin TV:n asetuksista asennus tuntemattomista lähteistä sille sovellukselle, jolla asennat.

### 2. Aloita puhelimella
1. Avaa Koti. TV näyttää QR-koodin.
2. Lue koodi puhelimella. Puhelimeen aukeaa ohjattu aloitus, joka etenee vaihe kerrallaan:
   - **IPTV-tunnukset:** Xtream-palvelin, käyttäjätunnus ja salasana, tai M3U-osoite. Yhteys testataan heti.
   - **API-avaimet:** TMDB (kuvaukset ja julisteet), OMDb (IMDb- ja RT-arvosanat), MDBList (listat) ja SubDL (tekstitykset). Jokaisen kohdalla on linkki sivulle, josta saat ilmaisen avaimen. Avaimet voi lisätä myös myöhemmin.
3. TV lataa kanavat ja kirjaston. Sen jälkeen valitaan kielet, joiden kategoriat näytetään.

### 3. Tee Kodista TV:n koti (Google TV)
Google TV ei anna vaihtaa aloitusnäkymää suoraan. Koti hoitaa sen saavutettavuuspalvelulla:
- Kytke **Asetukset → Järjestelmä → Saavutettavuus → Koti** päälle.
- Jos kytkin ei käänny ("rajoitettu asetus"), anna lupa kerran ADB:llä (esim. puhelimen Bugjaeger-sovelluksella):
  ```
  adb shell pm grant fi.koti.tv android.permission.WRITE_SECURE_SETTINGS
  ```
  Sen jälkeen Koti kytkee palvelun itse päälle.

### 4. Päivitykset
Koti tarkistaa päivitykset tästä reposta: **Asetukset → Tarkista päivitys**. Kaikki versiot on allekirjoitettu samalla avaimella, joten päivitys asentuu vanhan päälle ja asetukset säilyvät.

---

## Huom
- Koti on henkilökohtainen projekti, ei virallinen tuote.
- Koti ei sisällä eikä jaa mitään TV- tai videosisältöä. IPTV-palvelu ja API-avaimet ovat käyttäjän omia.
- Jokaisen version muutoslista näkyy sen Release-sivulla.
