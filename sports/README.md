# Urheiludata (sports_data.json)

Koti-sovellus lukee tiedoston `sports/sports_data.json` (raw.githubusercontent.com), joten laitteet eivät kutsu urheilurajapintoja itse.

- `update_sports.py` hakee otteluohjelmat vain The Odds API:n ilmaisesta `/v4/sports/{sport}/events`-päätepisteestä ja
  sarjataulukot ESPN:stä, Euroliigan api-livestä ja liiga.fi:stä, ja yhtenäistää joukkueiden nimet (`ALIASES` + vertailu taulukkoon).
- `.github/workflows/update_sports.yml` ajaa sen 3 kertaa päivässä ja käsin (Actions → Päivitä urheiludata → Run workflow),
  ja committaa tiedoston vain, jos sisältö muuttui.
- Odds API -avain: repositorion Settings → Secrets and variables → Actions → `ODDS_API_KEY`. Ilman avainta otteluohjelmat jäävät tyhjiksi.

Rakenne: `updated_at`, `leagues.<id>` = `name`, `sport`, `schedule` (tulevat), `standings` (järjestyksessä),
`sources` ja mahdolliset `stale` / `errors`. Ei logo-osoitteita.
