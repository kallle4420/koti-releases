# Koti – kotinäkymä Android TV:lle ja Google TV:lle

Koti korvaa TV:n oman aloitusnäkymän. Sen tilalle tulee selkeä, nopea ja mainokseton koti, joka kokoaa yhteen paikkaan sovellukset, IPTV-kanavat, TV-oppaan, elokuvat, sarjat ja urheilun.

Tämä repo sisältää vain **valmiit asennuspaketit** (`koti.apk`). Lähdekoodi on erillisessä yksityisessä repossa.

📘 **[Käyttöohje](KAYTTOONOTTO.md)**: asennus, ohjattu käyttöönotto, API-avaimet, asetukset, saavutettavuus, YouTuben mainosten ohitus, napit ja ADB-komennot.

📱 **[Koti puhelimelle](https://github.com/kallle4420/Koti-phone-releases)**: samat elokuvat, sarjat, kanavat ja urheilu Android-puhelimella.

---

## Asennus Downloaderilla (helpoin)

1. Asenna TV:lle **Downloader** (AFTVnews) Google Playsta.
2. Salli Downloaderille asennus tuntemattomista lähteistä: *TV:n asetukset → Yksityisyys / Tietoturva → Tuntemattomat sovellukset → Downloader*.
3. Avaa Downloader ja kirjoita koodi **`6098254`**, tai osoite **http://aftv.news/6098254**.
4. Lataus alkaa, ja Downloader kysyy asennusta. Valitse **Asenna**, sitten **Avaa**.

Vaihtoehtoisesti lataa uusin `koti.apk` [uusimman version sivulta](https://github.com/kallle4420/koti-releases/releases/latest) ja siirrä se TV:lle muistitikulla tai ADB:llä.

---

## Mitä hyötyä Kodista on

- **Ei mainoksia eikä pyytämättömiä suosituksia.** Näkyvissä on vain se, mitä itse käytät.
- **Kaikki yhdessä paikassa.** Sovellukset, suorat kanavat, TV-opas, elokuvat, sarjat ja urheilu samassa yläpalkissa. Erillistä IPTV-sovellusta ei tarvita.
- **Elokuvat ja sarjat kuin suoratoistopalvelussa.** Kuvaukset, julisteet, nimilogot, trailerit, näyttelijät, palkinnot ja arvosanat (IMDb, Rotten Tomatoes).
- **Nopea.** Tiedot tallennetaan laitteelle, joten haku, kategoriat ja rivit toimivat heti. Heikommille laitteille on kevyt tila.
- **Näköisesi.** Etusivun asettelu, tausta, kello, yläpalkki, korttikoko, fontti ja värit valitaan itse.
- **Puhelin apuna.** Tunnukset, avaimet ja listat kirjoitetaan puhelimella, ja puhelinta voi käyttää kaukosäätimenä.

---

## Ominaisuudet (1.4.2)

### Käyttöönotto
- Ohjattu käyttöönotto suomeksi tai englanniksi: tunnukset, lataus, maat, lisäpalvelut ja värit.
- Lue QR-koodi, niin tunnukset ja avaimet kirjoitetaan puhelimella. Kaukosäätimelläkin onnistuu.
- Varmuuskopion voi palauttaa heti alussa.

### Etusivu ja ulkoasu
- Etusivun, elokuvien ja sarjojen tyylit, esimerkiksi **Karuselli** ja **Laajeneva kortti**.
- Yläpalkit, kuten Kutistuva, Leveä palkki ja Reunapalkki.
- Iso taustakuva, nimilogo ja traileri valitusta elokuvasta tai sarjasta. Kuvan tummennus on säädettävissä.
- Jatka katsomista -rivillä myös Netflixin ja Disney+:n kesken jääneet.
- Taustat, kello, korttikoko, fontti, väripaketit ja animaatiot. Asetuksissa iso esikatselu.
- Näytönsäästäjä elokuvien kuvilla ja **kevyt tila** heikommille laitteille.

### Haku ja Oma lista
- Yksi haku kaikkeen: elokuvat, sarjat, näyttelijät, kanavat, TV-ohjelmat ja sovellukset.
- Puhehaku ja kirjoitusvirheiden tunnistus. Gemini-haku löytää elokuvan juonen kuvauksella (oma avain).
- Oma lista, kokoelmat, pikasuodattimet ja katselutilastot.

### IPTV ja TV-opas
- Xtream Codes ja M3U, varapalvelimet ja opas palvelulta tai omasta XMLTV-osoitteesta.
- **Opasnäkymä:** iso esikatselu, maasuodatin ja ohjelma alusta, jos palvelu tukee sitä.
- Neljä kanavaa yhtä aikaa ruudulla ja pienoissoitin, joka jatkaa kanavaa Kodin muilla sivuilla.
- Muistutus mille tahansa tulevalle ohjelmalle.
- Suosikit, omat ryhmät, piilotus, uudelleennimeäminen ja oma kanavajärjestys.
- Ilmoitus ennen kuin IPTV-tilaus loppuu.

### Elokuvat ja sarjat
- Automaattiset kategoriat, suodattimet ja järjestys arvosanan, uutuuden tai nimen mukaan.
- Rivit: Sinulle, Top 25, Palkitut, teemarivit, MDBList-listat ja kokoelmat.
- Tietosivulla kuvaus, arvosanat, palkinnot, traileri, näyttelijät, suositukset ja eri versiot.
- Jokainen elokuva ja jakso jatkuu omasta kohdastaan.
- Jos tiedosto ei toimi, soitin vaihtaa itse saman elokuvan toiseen versioon.

### Urheilu
- Ottelut, livetulokset, sarjataulukot ja pörssit: jalkapallo, NHL, Liiga, NBA, Euroliiga, Korisliiga, NFL, UFC ja muita.
- Ottelun kanava löytyy TV-oppaasta automaattisesti.
- Suosikkijoukkueet, muistutukset ja mahdollisuus piilottaa tulokset.

### Soitin
- OK-napista kaikki yhdellä kertaa: napit, aikajana ja IPTV:ssä kuvan ja äänen laatu sekä viimeksi katsotut kanavat.
- Urheilusoittimessa ottelun joukkueet, tauko ja 30 sekunnin kelaus.
- Tekstitykset, SubDL-haku ja tekstityksen ajoitus. Tekstitys nousee nappien yläpuolelle.
- Dolby-, DTS- ja MP2-ääni kuuluu, vaikka laite ei osaisi purkaa sitä.
- Yötila, puheen korostus, kuvasuhteet, intron ohitus ja seuraava jakso.

### Kaukosäädin, puhelin ja muut
- Nappien uudelleenmääritys, pikavalikko, uniajastin, YouTuben mainosten ohitus ja HDMI-tulojen vaihto.
- Puhelin kaukosäätimenä sekä kanavien, avainten, logojen ja taustakuvan hallintaan.
- Trakt: Jatka katsomista, Oma lista, katsotut ja peukut samoina telkkarissa ja puhelimessa.
- Automaattinen varmuuskopio kerran päivässä, halutessa myös USB-tikulle.
- WireGuard-VPN ja linkit omiin suoratoistopalveluihin.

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
