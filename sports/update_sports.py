#!/usr/bin/env python3
"""
Kodin urheiludata: hakee sarjojen otteluohjelmat, tulokset ja sarjataulukot ja kirjoittaa ne yhteen
tiedostoon sports/sports_data.json, jota Koti-sovellus lukee (yksi pyyntö laitteelta, ei avaimia sovelluksessa).

Lähteet (kaikki ilmaisia):
  - Otteluohjelma: VAIN The Odds API v4 GET /v4/sports/{sport_key}/events (ei kuluta krediittejä). Avain ODDS_API_KEY.
  - Sarjataulukot (Karli: ESPN ja Euroliiga vain taulukoihin): ESPN:n julkiset standings-päätepisteet,
    Euroliigan api-live.euroleague.net ja liiga.fi/api/v2/standings. Tuloksia ei haeta.

Vikasietoisuus: jokainen sarja omassa try/exceptissä. Jos sarjan haku epäonnistuu, edellisen ajon tieto säilyy
(merkitään "stale"). Haut tehdään peräkkäin, pienellä tauolla ja selkeällä User-Agentilla. Ei logo-osoitteita.
Vain Pythonin vakiokirjasto.
"""
import datetime as dt
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sports_data.json")
UA = "KotiSportsBot/1.0 (+https://github.com/kallle4420/koti-releases; open source TV launcher)"
PAUSE = 1.0  # sekuntia pyyntöjen välillä (kohteliaisuus)
ODDS_KEY = os.environ.get("ODDS_API_KEY", "").strip()

# id: (nimi, laji, Odds API -avain tai None, ESPN-polku tai None, erikoislähde)
LEAGUES = {
    "liiga": ("Liiga", "hockey", "icehockey_liiga", None, "liiga"),
    "nhl": ("NHL", "hockey", "icehockey_nhl", "hockey/nhl", None),
    "euroleague": ("Euroliiga", "basketball", "basketball_euroleague", None, "E"),
    "eurocup": ("Eurocup", "basketball", None, None, "U"),
    "nba": ("NBA", "basketball", "basketball_nba", "basketball/nba", None),
    "wnba": ("WNBA", "basketball", "basketball_wnba", "basketball/wnba", None),
    "ncaab": ("NCAA-koripallo", "basketball", "basketball_ncaab", "basketball/mens-college-basketball", None),
    "ucl": ("Mestarien liiga", "soccer", "soccer_uefa_champs_league", "soccer/uefa.champions", None),
    "eng": ("Valioliiga", "soccer", "soccer_epl", "soccer/eng.1", None),
    "esp": ("LaLiga", "soccer", "soccer_spain_la_liga", "soccer/esp.1", None),
    "ger": ("Bundesliga", "soccer", "soccer_germany_bundesliga", "soccer/ger.1", None),
    "ita": ("Serie A", "soccer", "soccer_italy_serie_a", "soccer/ita.1", None),
    "fra": ("Ligue 1", "soccer", "soccer_france_ligue_one", "soccer/fra.1", None),
    "ned": ("Eredivisie", "soccer", "soccer_netherlands_eredivisie", "soccer/ned.1", None),
    "por": ("Liga Portugal", "soccer", "soccer_portugal_primeira_liga", "soccer/por.1", None),
    "uel": ("Eurooppa-liiga", "soccer", "soccer_uefa_europa_league", "soccer/uefa.europa", None),
    "fin": ("Veikkausliiga", "soccer", "soccer_finland_veikkausliiga", "soccer/fin.1", None),
    "nfl": ("NFL", "football", "americanfootball_nfl", "football/nfl", None),
    "ncaaf": ("NCAA-jenkkifutis", "football", "americanfootball_ncaaf", "football/college-football", None),
    # UFC: Odds API listaa ottelut yksitellen. F1 ja Eurocup: ei Odds API:ssa, vain taulukko.
    "ufc": ("UFC", "mma", "mma_mixed_martial_arts", None, None),
    "f1": ("Formula 1", "racing", None, "racing/f1", None),
}

# Joukkueiden nimien yhtenäistys: eri lähteiden nimet -> sisäinen id. Loput hoitaa slug() + vertailu taulukkoon.
ALIASES = {
    # Liiga
    "tappara tampere": "tappara", "tappara": "tappara", "ilves tampere": "ilves", "ilves": "ilves",
    "hifk helsinki": "hifk", "hifk": "hifk", "karpat oulu": "karpat", "oulun karpat": "karpat", "karpat": "karpat",
    "kalpa kuopio": "kalpa", "kalpa": "kalpa", "lukko rauma": "lukko", "rauman lukko": "lukko", "lukko": "lukko",
    "pelicans lahti": "pelicans", "lahti pelicans": "pelicans", "pelicans": "pelicans",
    "jyp jyvaskyla": "jyp", "jyp": "jyp", "kookoo kouvola": "kookoo", "kookoo": "kookoo",
    "saipa lappeenranta": "saipa", "saipa": "saipa", "vaasan sport": "sport", "sport vaasa": "sport", "sport": "sport",
    "assat pori": "assat", "porin assat": "assat", "assat": "assat", "tps turku": "tps", "tps": "tps",
    "hpk hameenlinna": "hpk", "hpk": "hpk", "jukurit mikkeli": "jukurit", "mikkelin jukurit": "jukurit", "jukurit": "jukurit",
    "kiekko espoo": "k-espoo", "k espoo": "k-espoo", "k-espoo": "k-espoo",
    # Euroliiga (sponsorinimet vaihtelevat)
    "anadolu efes istanbul": "anadolu-efes", "anadolu efes": "anadolu-efes", "efes": "anadolu-efes",
    "fenerbahce beko istanbul": "fenerbahce", "fenerbahce beko": "fenerbahce", "fenerbahce": "fenerbahce",
    "olympiacos piraeus": "olympiacos", "olympiacos": "olympiacos", "panathinaikos aktor athens": "panathinaikos",
    "panathinaikos athens": "panathinaikos", "panathinaikos": "panathinaikos", "fc barcelona": "barcelona", "barcelona": "barcelona",
    "real madrid": "real-madrid", "ea7 emporio armani milan": "olimpia-milano", "olimpia milano": "olimpia-milano", "olimpia milan": "olimpia-milano",
    "fc bayern munich": "bayern", "bayern munich": "bayern", "fc bayern munchen": "bayern", "bayern": "bayern",
    "maccabi playtika tel aviv": "maccabi-tel-aviv", "maccabi tel aviv": "maccabi-tel-aviv", "zalgiris kaunas": "zalgiris", "zalgiris": "zalgiris",
    "crvena zvezda meridianbet belgrade": "crvena-zvezda", "crvena zvezda": "crvena-zvezda", "red star belgrade": "crvena-zvezda",
    "partizan mozzart bet belgrade": "partizan", "partizan belgrade": "partizan", "partizan": "partizan",
    "virtus segafredo bologna": "virtus-bologna", "virtus bologna": "virtus-bologna", "ldlc asvel villeurbanne": "asvel", "asvel": "asvel",
    "as monaco": "monaco", "monaco": "monaco", "baskonia vitoria-gasteiz": "baskonia", "baskonia": "baskonia",
    "valencia basket": "valencia", "paris basketball": "paris", "hapoel tel aviv": "hapoel-tel-aviv", "dubai basketball": "dubai",
}

STOP = {"fc", "cf", "afc", "sc", "ac", "hc", "bc", "fk", "sk", "club", "de", "the", "cd", "ud", "sd", "rc", "ss", "as", "kk", "bk", "if", "ik"}


def strip_accents(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


def norm_name(s):
    s = strip_accents(s or "").lower().replace("&", " and ")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9\- ]", " ", s)).strip()


def slug(s):
    return re.sub(r"-+", "-", norm_name(s).replace(" ", "-")).strip("-") or "unknown"


def tokens(s):
    return {t for t in norm_name(s).replace("-", " ").split() if t not in STOP and len(t) > 2}


class TeamMap:
    """Sarjan joukkueet: taulukon nimet ovat kanonisia; otteluohjelman nimet sovitetaan niihin."""

    def __init__(self):
        self.known = {}  # id -> näyttönimi

    def add(self, name, ext_id=None):
        # Taulukon nimet ovat kanonisia: vain alias tai oma tunniste, ei sumeaa vertailua (Lakers ≠ Clippers).
        tid = ALIASES.get(norm_name(name)) or (slug(ext_id) if ext_id else slug(name))
        self.known.setdefault(tid, name)
        return tid

    def resolve(self, name, add=True):
        n = norm_name(name)
        if n in ALIASES:
            return ALIASES[n]
        s = slug(name)
        if s in self.known:
            return s
        # Paras sanapäällekkäisyys jo tunnettuihin (esim. "Manchester City" ~ "Man City" ei, mutta "Tappara Tampere" ~ "Tappara").
        # Yksiselitteinen paras sanapäällekkäisyys tunnettuihin ("Tappara Tampere" ~ "Tappara"); tasapelissä ei arvata.
        tk = tokens(name)
        scored = sorted(((len(tk & tokens(disp)), tid) for tid, disp in self.known.items()), reverse=True)
        if scored and scored[0][0] >= 1 and (len(scored) == 1 or scored[0][0] > scored[1][0]):
            return scored[0][1]
        if add:
            self.known.setdefault(s, name)
            return s
        return None


def get_json(url, params=None):
    if params:
        url += ("&" if "?" in url else "?") + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                data = json.loads(r.read().decode("utf-8"))
            time.sleep(PAUSE)
            return data
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and attempt < 2:
                time.sleep(5 * (attempt + 1))
                continue
            raise
        except (urllib.error.URLError, TimeoutError):
            if attempt < 2:
                time.sleep(5 * (attempt + 1))
                continue
            raise


def iso(t):
    """Aikaleima ISO-muotoon UTC:ssä (Z)."""
    if not t:
        return None
    t = t.strip()
    try:
        if re.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}Z$", t):
            t = t[:-1] + ":00Z"
        d = dt.datetime.fromisoformat(t.replace("Z", "+00:00"))
        if d.tzinfo is None:
            d = d.replace(tzinfo=dt.timezone.utc)
        return d.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        return None


def now_utc():
    return dt.datetime.now(dt.timezone.utc)


def game(gid, start, home, away, tm, **extra):
    g = {"id": str(gid), "commence_time": iso(start),
         "home_team_id": tm.resolve(home) if home else "", "home_team_name": home or "",
         "away_team_id": tm.resolve(away) if away else "", "away_team_name": away or ""}
    g.update({k: v for k, v in extra.items() if v is not None})
    return g


def standing(rank, tm, name, played, wins, losses, points, goal_diff, ext_id=None, **extra):
    r = {"rank": rank, "team_id": tm.add(name, ext_id), "team_name": name, "played": played, "wins": wins,
         "losses": losses, "points": points, "goal_diff": goal_diff}
    r.update({k: v for k, v in extra.items() if v is not None})
    return r


def num(v, default=None):
    try:
        f = float(v)
        return int(f) if f == int(f) else round(f, 3)
    except (TypeError, ValueError):
        return default


# ---------------- The Odds API ----------------

def odds_schedule(sport_key, tm):
    data = get_json(f"https://api.the-odds-api.com/v4/sports/{sport_key}/events", {"apiKey": ODDS_KEY, "dateFormat": "iso"})
    out = []
    for e in data or []:
        out.append(game(e.get("id"), e.get("commence_time"), e.get("home_team"), e.get("away_team"), tm))
    return out


# ---------------- ESPN ----------------

def espn_standings(path, sport, tm):
    data = get_json(f"https://site.api.espn.com/apis/v2/sports/{path}/standings")
    groups = []

    def walk(o):
        for ch in o.get("children") or []:
            s = ch.get("standings") or {}
            if s.get("entries"):
                groups.append((ch.get("name", ""), s))
            else:
                walk(ch)
    walk(data or {})
    if not groups and (data or {}).get("standings", {}).get("entries"):
        groups.append((data.get("name", ""), data["standings"]))
    rows = []
    for gname, s in groups:
        part = []
        for e in s.get("entries", []):
            t = e.get("team") or e.get("athlete") or {}
            stats = {x.get("name"): x for x in e.get("stats") or []}
            v = lambda n: num((stats.get(n) or {}).get("value"))
            name = t.get("displayName") or t.get("name") or ""
            played = v("gamesPlayed")
            wins, losses = v("wins"), v("losses")
            if sport == "racing":
                pts, gd = v("championshipPts") or v("points"), None
            elif sport == "soccer":
                pts, gd = v("points"), v("pointDifferential")
            else:
                # Maali-/piste-ero: tehdyt miinus päästetyt (ESPN:n "differential" on joissain lajeissa ottelua kohden).
                pf, pa = v("pointsFor"), v("pointsAgainst")
                gd = (pf - pa) if pf is not None and pa is not None else v("pointDifferential")
                pts = v("points") if sport == "hockey" else None
            if played is None and wins is not None and losses is not None:
                played = wins + losses + (v("ties") or 0) + (v("otLosses") or 0)
            rank = v("rank") if sport in ("soccer", "racing") else v("playoffSeed")
            part.append((rank, standing(0, tm, name, played, wins, losses, pts, gd, ext_id=None,
                                         ties=v("ties"), ot_losses=v("otLosses"), win_pct=v("winPercent"), games_behind=v("gamesBehind"),
                                         group=gname or None)))
        if part and all(r is not None for r, _ in part):
            part.sort(key=lambda x: x[0])
        for i, (_, r) in enumerate(part):
            r["rank"] = i + 1
            rows.append(r)
    return rows


# ---------------- Euroliiga / Eurocup ----------------

def euroleague(comp, tm):
    today = now_utc().date()
    season = f"{comp}{today.year if today.month >= 8 else today.year - 1}"
    base = "https://api-live.euroleague.net"
    games = get_json(f"{base}/v2/competitions/{comp}/seasons/{season}/games")
    data = (games or {}).get("data") or []
    # Taulukko ensin: sen nimet ovat kanoniset.
    last_round = max([g.get("round") or 0 for g in data if g.get("played") and (g.get("phaseType") or {}).get("code", "RS") == "RS"] or [0])
    standings = []
    for r in range(last_round, max(0, last_round - 2), -1):
        try:
            st = get_json(f"{base}/v3/competitions/{comp}/seasons/{season}/rounds/{r}/basicstandings")
        except Exception:
            continue
        teams = (st or {}).get("teams") or []
        if not teams:
            continue
        for i, t in enumerate(sorted(teams, key=lambda x: x.get("position") or 99)):
            c = t.get("club") or {}
            w, l = num(t.get("gamesWon"), 0), num(t.get("gamesLost"), 0)
            pf, pa = num(t.get("pointsFor"), 0), num(t.get("pointsAgainst"), 0)
            grp = (t.get("group") or {}).get("name") if isinstance(t.get("group"), dict) else t.get("groupName")
            standings.append(standing(t.get("position") or i + 1, tm, c.get("name", ""), num(t.get("gamesPlayed"), w + l), w, l, None, pf - pa,
                                      ext_id=None, win_pct=round(w / (w + l), 3) if w + l else None, group=grp or None))
        break
    return standings


# ---------------- Liiga ----------------

def liiga(tm):
    today = now_utc().date()
    season = today.year + 1 if today.month >= 7 else today.year  # liiga.fi: kauden PÄÄTTYMISvuosi
    st = get_json("https://liiga.fi/api/v2/standings/", {"season": season})
    standings = []
    rows = (st or {}).get("season") or []
    for i, t in enumerate(sorted(rows, key=lambda x: x.get("ranking") or 99)):
        name = t.get("teamName") or t.get("name") or ""
        ext = (t.get("teamId") or "").split(":")[-1] or None
        w = num(t.get("wins"), 0) + num(t.get("overtimeWins"), 0)
        l = num(t.get("losses"), 0) + num(t.get("overtimeLosses"), 0)
        gd = None
        if t.get("goals") is not None and t.get("goalsAgainst") is not None:
            gd = num(t.get("goals"), 0) - num(t.get("goalsAgainst"), 0)
        standings.append(standing(t.get("ranking") or i + 1, tm, name, num(t.get("games")), w, l, num(t.get("points")), gd, ext_id=ext,
                                  ot_wins=num(t.get("overtimeWins")), ot_losses=num(t.get("overtimeLosses"))))
    return standings


# ---------------- kokoaminen ----------------

def build_league(lid, prev):
    name, sport, odds_key, espn, special = LEAGUES[lid]
    tm = TeamMap()
    upcoming, standings, sources, errors = [], [], [], []

    # 1) Sarjataulukko ensin: sen nimet ovat kanoniset joukkueiden id:ille.
    try:
        if special == "liiga":
            standings = liiga(tm); sources.append("liiga.fi")
        elif special in ("E", "U"):
            standings = euroleague(special, tm); sources.append("euroleague")
        elif espn:
            standings = espn_standings(espn, sport, tm); sources.append("espn")
    except Exception as e:  # noqa: BLE001
        errors.append(f"standings: {e}")

    # 2) Otteluohjelma vain The Odds API:sta (ilmainen events-päätepiste).
    if odds_key:
        if not ODDS_KEY:
            errors.append("ODDS_API_KEY puuttuu")
        else:
            try:
                upcoming = odds_schedule(odds_key, tm); sources.append("the-odds-api")
            except Exception as e:  # noqa: BLE001
                errors.append(f"odds: {e}")

    upcoming.sort(key=lambda g: g.get("commence_time") or "")
    entry = {"name": name, "sport": sport, "schedule": upcoming, "standings": standings, "sources": sources}
    # Vikasietoisuus: epäonnistunut osa korvataan edellisen ajon tiedolla (menneet ottelut pois).
    if prev:
        now_s = now_utc().strftime("%Y-%m-%dT%H:%M:%SZ")
        if not upcoming and prev.get("schedule") and any("odds" in x or "ODDS" in x for x in errors):
            entry["schedule"] = [g for g in prev["schedule"] if (g.get("commence_time") or "") >= now_s[:10]]
            entry["stale"] = True
        if not standings and prev.get("standings") and any(x.startswith("standings") for x in errors):
            entry["standings"] = prev["standings"]
            entry["stale"] = True
    if errors:
        entry["errors"] = errors
    return entry


def main():
    prev = {}
    if os.path.exists(OUT):
        try:
            with open(OUT, encoding="utf-8") as f:
                prev = json.load(f).get("leagues", {})
        except Exception:  # noqa: BLE001
            prev = {}
    only = set(sys.argv[1:])
    leagues = {}
    for lid in LEAGUES:
        if only and lid not in only:
            if lid in prev:
                leagues[lid] = prev[lid]
            continue
        try:
            leagues[lid] = build_league(lid, prev.get(lid))
        except Exception as e:  # noqa: BLE001  (ei koskaan kaada koko ajoa)
            leagues[lid] = dict(prev.get(lid) or {"name": LEAGUES[lid][0], "sport": LEAGUES[lid][1], "schedule": [], "standings": []})
            leagues[lid]["errors"] = [str(e)]
        e = leagues[lid]
        print(f"{lid:11s} ohjelma {len(e.get('schedule', [])):4d}  taulukko {len(e.get('standings', [])):3d}  "
              f"{'+'.join(e.get('sources', []))} {('VIRHE ' + '; '.join(e['errors'])) if e.get('errors') else ''}", flush=True)
    data = {"updated_at": now_utc().strftime("%Y-%m-%dT%H:%M:%SZ"), "leagues": leagues}
    # Kirjoitetaan vain, jos sisältö muuttui (updated_at ei yksin aiheuta committia).
    if prev and json.dumps(prev, sort_keys=True) == json.dumps(leagues, sort_keys=True):
        print("Ei muutoksia.")
        return
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
    print(f"Kirjoitettu {OUT} ({os.path.getsize(OUT) // 1024} kt)")


if __name__ == "__main__":
    main()
