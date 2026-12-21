# Koti – kotinäkymä Android TV:lle ja Google TV:lle

Koti korvaa TV:n oman aloitusnäkymän. Sen tilalle tulee selkeä, nopea ja mainokseton koti, joka kokoaa yhteen paikkaan sovellukset, IPTV-kanavat, TV-oppaan, elokuvat, sarjat ja urheilun.

Tämä repo sisältää vain **valmiit asennuspaketit** (`koti.apk`). Lähdekoodi on erillisessä yksityisessä repossa.

📘 **[Käyttöohje](KAYTTOONOTTO.md)**: asennus, ohjattu käyttöönotto, API-avaimet, asetukset, saavutettavuus, YouTuben mainosten ohitus, napit ja ADB-komennot.

---

## Asennus Downloaderilla (helpoin)

1. Asenna TV:lle **Downloader** (AFTVnews) Google Playsta.
2. Salli Downloaderille asennus tuntemattomista lähteistä: *TV:n asetukset → Yksityisyys / Tietoturva → Tuntemattomat sovellukset → Downloader*.
3. Avaa Downloader ja kirjoita koodi **`6098254`**, tai osoite **http://aftv.news/6098254**.
4. Lataus alkaa, ja Downloader kysyy asennusta. Valitse **Asenna**, sitten **Avaa**.

Vaihtoehtoisesti lataa uusin `koti.apk` kohdasta **Releases → Latest** ja siirrä se TV:lle muistitikulla tai ADB:llä.

---

## Mitä hyötyä Kodista on

- **Ei mainoksia eikä pyytämättömiä suosituksia.** Näkyvissä on vain se, mitä itse käytät.
- **Kaikki yhdessä paikassa.** Sovellukset, suorat kanavat, TV-opas, elokuvat, sarjat ja urheilu samassa yläpalkissa. Erillistä IPTV-sovellusta ei tarvita.
- **Elokuvat ja sarjat kuin suoratoistopalvelussa.** Kuvaukset, julisteet, nimilogot, trailerit, näyttelijät, palkinnot ja arvosanat (IMDb, Rotten Tomatoes).
- **Nopea.** Tiedot tallennetaan laitteelle, joten haku, kategoriat ja rivit toimivat heti. Heikommille laitteille on kevyt tila.
- **Näköisesi.** Etusivun asettelu, tausta, kello, yläpalkki, korttikoko, fontti ja värit valitaan itse.
- **Puhelin apuna.** Tunnukset, avaimet ja listat kirjoitetaan puhelimella, ja puhelinta voi käyttää kaukosäätimenä.

---

## Ominaisuudet (1.3.8)

### Ohjattu käyttöönotto
- Ensimmäisellä avauksella TV näyttää ohjatun käyttöönoton, yksi asia sivulla: kieli, täytetäänkö puhelimella vai kaukosäätimellä, IPTV-tunnukset, lataus, TMDB-, OMDb- ja MDBList-avaimet ohjeineen, maat ja kielet sekä ulkoasu.
- Puhelimella täyttäminen: lue QR-koodi, niin pitkät osoitteet ja avaimet kirjoitetaan puhelimella. Samassa kohdassa voi palauttaa varmuuskopion.
- Elokuvien ja sarjojen tietojen haku alkaa heti, ja edistyminen näkyy oikeassa yläkulmassa ensimmäisen kerran ajan.

### Etusivu ja ulkoasu
- Kolme etusivua: tavallinen (hero + rivit), koko ruudun hero ja minimalistinen (kello, sovellukset ja Jatka katsomista).
- Hero näyttää valitun kohteen taustakuvan, nimilogon ja trailerin. Heron tummennus ja trailerin koko ovat säädettävissä.
- Jatka katsomista -rivillä myös Netflixin ja Disney+:n kesken jääneet, oikeilla kuvilla ja tiedoilla.
- Taustat (aurora, viisto, viivat, oma kuva puhelimelta), kellon tyyli, yläpalkin tyyli (pilleri tai laajeneva), korttikoko, kohdistuksen tyyli, fonttikoko ja väripaketit.
- **Kevyt tila** heikommille laitteille (valitaan asetuksista).
- Näytönsäästäjä elokuvien julisteilla, myös Androidin omana näytönsäästäjänä.

### Haku
- Kodin oma näppäimistö, viimeisimmät haut ja tulokset välilehdillä (elokuvat, sarjat, kokoelmat, kanavat, sovellukset).

### IPTV ja TV-opas
- Xtream Codes ja M3U (get.php-osoite muunnetaan automaattisesti Xtreamiksi). Varapalvelimet, jos pääpalvelin ei vastaa.
- TV-näkymä: kapea kategoriapaneeli ja 3 tunnin opas. Ohjelmakohdistin liikkuu ohjelma kerrallaan, ja valitun ohjelman tiedoissa näkyy kolme seuraavaa.
- **Opastila soittimessa:** oikea nuoli avaa koko ruudun kuvan päälle neljän kanavan oppaan.
- Opas palvelulta tai omasta XMLTV-osoitteesta. Ohjelmat osuvat oikeille kanaville myös maakohtaisilla etuliitteillä.
- Suosikit, omat ryhmät, piilotus, uudelleennimeäminen, maakoodisuodatin ja saman kanavan laatujen yhdistäminen.

### Elokuvat ja sarjat
- Kategoriat (myös julisteseinä- ja taustakuvanäkymä), automaattiset genret, suodattimet ja järjestys (IMDb, Rotten Tomatoes, uusimmat, nimi).
- Rivit: Sinulle (peukkujen perusteella), palkitut (Oscar, Emmy, Golden Globe), teemarivit (esim. aikamatkat, ryöstöt, true crime), MDBList-listat ja kokoelmat.
- Tietosivu: kuvaus, arvosanat, palkinnot, traileri, näyttelijät, kokoelma, suositukset, versiot (laatu ja ääni) ja peukut.
- Sarjoissa jaksot ensin ja kausilista. Oma lista, katsotut ja Uudet jaksot.
- Jos elokuvan tiedosto ei toimi, soitin vaihtaa itse saman elokuvan toiseen versioon samasta kohdasta.

### Urheilu
- Otteluohjelmat, tulokset, sarjataulukot, pörssit ja pudotuspelikaaviot: jalkapallo (UCL, suuret sarjat, Veikkausliiga), NHL ja Liiga, NBA, Euroliiga ja Korisliiga, NFL, UFC ja muita.
- Joukkueiden logot ja värit, suosikkijoukkueet, muistutukset ja suosikkikanavat.
- Kanava löytyy TV-oppaasta automaattisesti, ja keltainen nappi avaa käynnissä olevan ottelun suoraan koko ruudulle.

### Soitin
- Ääniraidat, tekstitykset, automaattinen tekstityskieli ja SubDL-haku. Raitavalinnat muistetaan.
- Ääni- ja tekstitysviive, yötila, puheen korostus ja kuvasuhteet.
- Kelaus suorassa lähetyksessä, edellinen kanava, intron ohitus ja seuraava jakso.

### Kaukosäädin, puhelin ja muut
- Nappien uudelleenmääritys, pikavalikko, uniajastin, YouTuben mainosten ohitus ja HDMI-tulojen vaihto.
- Puhelimella: kaukosäädin, kategoriat, kanavat, opas, kanavien yhdistäminen, API-avaimet, logot, taustakuva ja varmuuskopio.
- Trakt-synkronointi, WireGuard-VPN ja linkit omiin suoratoistopalveluihin.

---

## Tee Kodista TV:n koti (Google TV)

Google TV ei anna vaihtaa aloitusnäkymää suoraan. Koti hoitaa sen saavutettavuuspalvelulla:
- Kytke **Asetukset → Järjestelmä → Saavutettavuus → Koti** päälle.
- Jos kytkin ei käänny ("rajoitettu asetus"), anna lupa kerran ADB:llä:
  ```
  adb shell pm grant fi.koti.tv android.permission.WRITE_SECURE_SETTINGS
  ```
  Sen jälkeen Koti pitää palvelun itse päällä. Tarkemmin [käyttöohjeen](KAYTTOONOTTO.md) kohdassa 5.

## Päivitykset

Koti tarkistaa päivitykset tästä reposta: **Asetukset → Järjestelmä → Päivitykset**. Kaikki versiot on allekirjoitettu samalla avaimella, joten päivitys asentuu vanhan päälle ja asetukset säilyvät. Jokaisen version muutoslista näkyy sen Release-sivulla.

---

## Huom
- Koti on henkilökohtainen projekti, ei virallinen tuote.
- Koti ei sisällä eikä jaa mitään TV- tai videosisältöä. IPTV-palvelu ja API-avaimet ovat käyttäjän omia.
- Elokuvien ja sarjojen tiedot: TMDB. Tämä tuote käyttää TMDB:n rajapintaa, mutta TMDB ei ole hyväksynyt eikä sertifioinut sitä.
