#!/usr/bin/env python3
"""
Kodin urheiludata: hakee sarjojen otteluohjelmat, tulokset ja sarjataulukot ja kirjoittaa ne yhteen
tiedostoon sports/sports_data.json, jota Koti-sovellus lukee (yksi pyyntö laitteelta, ei avaimia sovelluksessa).

Lähteet (kaikki ilmaisia):
  - Otteluohjelma: The Odds API v4 GET /v4/sports/{sport_key}/events (ei kuluta krediittejä). Avain ODDS_API_KEY.
    Jos avainta ei ole tai sarjaa ei ole Odds API:ssa, ohjelma otetaan ESPN:stä / Euroliigan API:sta / liiga.fi:stä.
  - Sarjataulukot ja tulokset: ESPN:n julkiset JSON-päätepisteet, Euroliigan api-live.euroleague.net, liiga.fi/api/v2.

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
    # Tapahtumalajit: gaala / osakilpailu yhtenä rivinä (Odds API listaisi UFC:n ottelut yksitellen).
    "ufc": ("UFC", "mma", None, "mma/ufc", None),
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

def espn_scoreboard(path, sport, days_back, days_fwd):
    """Koko jakso yhdellä pyynnöllä; jos ESPN hylkää pitkän jakson (400), haetaan viikko kerrallaan, sitten päivä kerrallaan."""
    today = now_utc().date()
    start, end = today - dt.timedelta(days=days_back), today + dt.timedelta(days=days_fwd)
    url = f"https://site.api.espn.com/apis/site/v2/sports/{path}/scoreboard"

    def fetch(a, b):
        rng = a.strftime('%Y%m%d') if a == b else f"{a.strftime('%Y%m%d')}-{b.strftime('%Y%m%d')}"
        return get_json(url, {"dates": rng, "limit": 300})

    def span(a, b, step):
        events, seen = [], set()
        d = a
        while d <= b:
            e = min(b, d + dt.timedelta(days=step - 1))
            try:
                part = fetch(d, e)
            except urllib.error.HTTPError as err:
                if err.code != 400 or step == 1:
                    raise
                part = span(d, e, 1)
            for ev in (part or {}).get("events", []):
                if ev.get("id") not in seen:
                    seen.add(ev.get("id")); events.append(ev)
            d = e + dt.timedelta(days=1)
        return {"events": events}

    try:
        return fetch(start, end)
    except urllib.error.HTTPError as err:
        if err.code != 400:
            raise
    return span(start, end, 7)


def espn_games(data, tm, event_sport):
    """(tulevat, tulokset) ESPN:n scoreboardista."""
    upcoming, results = [], []
    for e in (data or {}).get("events", []):
        comps = e.get("competitions") or []
        st = ((e.get("status") or {}).get("type") or {})
        state = st.get("state", "pre")
        name = (st.get("name") or "").upper()
        if "POSTPONED" in name or "CANCEL" in name:
            status = "postponed"
        elif state == "post" or st.get("completed"):
            status = "final"
        elif state == "in":
            status = "live"
        else:
            status = "scheduled"
        if event_sport:
            last = comps[-1] if comps else {}
            winner = None
            if status == "final":
                for c in last.get("competitors") or []:
                    if c.get("order") == 1 or c.get("winner"):
                        winner = (c.get("athlete") or {}).get("displayName")
                        break
            venue = ((last.get("venue") or {}).get("fullName")) or ((e.get("circuit") or {}).get("fullName"))
            g = {"id": str(e.get("id")), "commence_time": iso(e.get("date")), "home_team_id": slug(e.get("name", "")),
                 "home_team_name": e.get("name", ""), "away_team_id": "", "away_team_name": "", "status": status}
            if venue: g["venue"] = venue
            if winner: g["winner"] = winner
            (results if status == "final" else upcoming).append(g)
            continue
        comp = comps[0] if comps else {}
        home = away = None
        for c in comp.get("competitors") or []:
            if c.get("homeAway") == "home": home = c
            else: away = c
        if not home or not away:
            continue
        hn = (home.get("team") or {}).get("displayName", ""); an = (away.get("team") or {}).get("displayName", "")
        venue = (comp.get("venue") or {}).get("fullName")
        if status == "final":
            results.append(game(e.get("id"), e.get("date"), hn, an, tm, home_score=num(home.get("score")), away_score=num(away.get("score")), venue=venue, status=status))
        else:
            hs = num(home.get("score")) if status == "live" else None
            as_ = num(away.get("score")) if status == "live" else None
            upcoming.append(game(e.get("id"), e.get("date"), hn, an, tm, status=status, venue=venue, home_score=hs, away_score=as_))
    return upcoming, results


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
            elif sport == "hockey":
                pts, gd = v("points"), v("differential") or v("pointDifferential")
            else:
                pts, gd = None, v("pointDifferential") or v("differential")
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
    upcoming, results = [], []
    now = now_utc()
    for g in data:
        start = iso(g.get("utcDate")) or iso(g.get("date"))
        if not start:
            continue
        t = dt.datetime.fromisoformat(start.replace("Z", "+00:00"))
        if not (now - dt.timedelta(days=7) <= t <= now + dt.timedelta(days=60)):
            continue
        hn = ((g.get("local") or {}).get("club") or {}).get("name", "")
        an = ((g.get("road") or {}).get("club") or {}).get("name", "")
        venue = (g.get("venue") or {}).get("name")
        if g.get("played"):
            results.append(game(g.get("gameCode"), start, hn, an, tm, home_score=num((g.get("local") or {}).get("score")),
                                away_score=num((g.get("road") or {}).get("score")), venue=venue, status="final", round=g.get("round")))
        else:
            upcoming.append(game(g.get("gameCode"), start, hn, an, tm, venue=venue, status="scheduled", round=g.get("round")))
    return upcoming, results, standings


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
    games = get_json("https://liiga.fi/api/v2/games", {"season": season, "tournament": "runkosarja"})
    upcoming, results = [], []
    now = now_utc()
    for g in games or []:
        start = iso(g.get("start"))
        if not start:
            continue
        t = dt.datetime.fromisoformat(start.replace("Z", "+00:00"))
        if not (now - dt.timedelta(days=7) <= t <= now + dt.timedelta(days=60)):
            continue
        h, a = g.get("homeTeam") or {}, g.get("awayTeam") or {}
        hn, an = h.get("teamName") or "", a.get("teamName") or ""
        if g.get("ended"):
            results.append(game(g.get("id"), start, hn, an, tm, home_score=num(h.get("goals")), away_score=num(a.get("goals")), status="final"))
        else:
            upcoming.append(game(g.get("id"), start, hn, an, tm, status="live" if g.get("started") else "scheduled"))
    return upcoming, results, standings


# ---------------- kokoaminen ----------------

def build_league(lid, prev):
    name, sport, odds_key, espn, special = LEAGUES[lid]
    tm = TeamMap()
    upcoming, results, standings, sources, errors = [], [], [], [], []
    event_sport = sport in ("mma", "racing")

    # 1) Taulukko ja tulokset (taulukon nimet kanonisiksi ennen otteluohjelmaa).
    try:
        if special == "liiga":
            upcoming, results, standings = liiga(tm); sources.append("liiga.fi")
        elif special in ("E", "U"):
            upcoming, results, standings = euroleague(special, tm); sources.append("euroleague")
    except Exception as e:  # noqa: BLE001
        errors.append(f"{special}: {e}")
    if espn:
        if sport != "mma":
            try:
                standings = espn_standings(espn, sport, tm); sources.append("espn-standings")
            except Exception as e:  # noqa: BLE001
                errors.append(f"espn standings: {e}")
        try:
            many = sport in ("basketball", "hockey")
            back, fwd = (21, 120) if event_sport else ((3, 21) if many else (7, 42))
            upcoming, results = espn_games(espn_scoreboard(espn, sport, back, fwd), tm, event_sport); sources.append("espn-scoreboard")
        except Exception as e:  # noqa: BLE001
            errors.append(f"espn scoreboard: {e}")

    # 2) Otteluohjelma The Odds API:sta (ilmainen events-päätepiste), jos avain on. Korvaa muiden lähteiden tulevat.
    if odds_key and ODDS_KEY and not event_sport:
        try:
            odds = odds_schedule(odds_key, tm)
            if odds:
                # ESPN/liiga.fi-tieto käynnissä olevista (tilanne) säilyy, muuten Odds API:n lista.
                live = {(g["home_team_id"], g["away_team_id"]): g for g in upcoming if g.get("status") == "live"}
                upcoming = [live.get((g["home_team_id"], g["away_team_id"]), g) for g in odds]
                sources.append("the-odds-api")
        except Exception as e:  # noqa: BLE001
            errors.append(f"odds: {e}")

    upcoming.sort(key=lambda g: g.get("commence_time") or "")
    results.sort(key=lambda g: g.get("commence_time") or "", reverse=True)
    entry = {"name": name, "sport": sport, "schedule": upcoming, "standings": standings, "results": results[:60], "sources": sources}
    # Vikasietoisuus: epäonnistunut osa korvataan edellisen ajon tiedolla.
    if prev:
        for k in ("schedule", "standings", "results"):
            if not entry[k] and prev.get(k):
                entry[k] = prev[k]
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
            leagues[lid] = dict(prev.get(lid) or {"name": LEAGUES[lid][0], "sport": LEAGUES[lid][1], "schedule": [], "standings": [], "results": []})
            leagues[lid]["errors"] = [str(e)]
        e = leagues[lid]
        print(f"{lid:11s} ohjelma {len(e.get('schedule', [])):4d}  tulokset {len(e.get('results', [])):3d}  taulukko {len(e.get('standings', [])):3d}  "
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
