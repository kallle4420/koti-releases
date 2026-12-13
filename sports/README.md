# Urheiludata (sports_data.json)

Koti-sovellus lukee tiedoston `sports/sports_data.json` (raw.githubusercontent.com), joten laitteet eivät kutsu urheilurajapintoja itse.

- `update_sports.py` hakee otteluohjelmat (The Odds API:n ilmainen `/v4/sports/{sport}/events`, varalla ESPN / Euroliiga / liiga.fi),
  tulokset ja sarjataulukot (ESPN, Euroliigan api-live, liiga.fi) ja yhtenäistää joukkueiden nimet (`ALIASES` + vertailu taulukkoon).
- `.github/workflows/update_sports.yml` ajaa sen 3 kertaa päivässä ja käsin (Actions → Päivitä urheiludata → Run workflow),
  ja committaa tiedoston vain, jos sisältö muuttui.
- Odds API -avain: repositorion Settings → Secrets and variables → Actions → `ODDS_API_KEY`. Ilman avainta ohjelma tulee varalähteistä.

Rakenne: `updated_at`, `leagues.<id>` = `name`, `sport`, `schedule` (tulevat), `standings` (järjestyksessä), `results` (viimeisimmät),
`sources` ja mahdolliset `stale` / `errors`. Ei logo-osoitteita.
