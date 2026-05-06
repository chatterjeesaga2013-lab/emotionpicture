#!/usr/bin/env python3
"""
VibeMatch Full Database Builder

Downloads ALL movies & TV shows from TMDb, classifies each
into emotional vibes using TF-IDF, builds SQLite database.

Usage:
  1. Set your TMDB_API_KEY below
  2. pip install requests
  3. python build_full_database.py
  4. Wait 4-6 hours (resumable — safe to stop and restart)
  5. Copy movies.db to your app folder
"""

import os
import sys
import json
import time
import math
import re
import sqlite3
import requests
from collections import Counter, defaultdict, deque
from pathlib import Path

# ─── IMPORT VIBE DEFINITIONS ────────────────────────
from database import VIBES


# ═══════════════════════════════════════════════════════
#  CONFIGURATION — EDIT THIS
# ═══════════════════════════════════════════════════════

TMDB_API_KEY = ""   # ← PASTE YOUR FREE API KEY HERE

# Minimum votes to include (lower = more movies, slower build)
#   5   → ~350,000 movies  (~400 MB database)
#   10  → ~200,000 movies  (~250 MB database)
#   50  → ~80,000 movies   (~100 MB database)
#   100 → ~45,000 movies   (~60 MB database)
MIN_VOTES = 5

# Year range to download
YEAR_START = 1900
YEAR_END = 2025

# Output paths
DATA_DIR = Path("build_data")
MOVIES_RAW = DATA_DIR / "movies_raw.jsonl"
SERIES_RAW = DATA_DIR / "series_raw.jsonl"
CLASSIFIED_FILE = DATA_DIR / "classified.jsonl"
DB_OUTPUT = Path("movies.db")


# ═══════════════════════════════════════════════════════
#  TMDb GENRE ID → NAME MAPPING
# ═══════════════════════════════════════════════════════

MOVIE_GENRE_MAP = {
    28: "Action", 12: "Adventure", 16: "Animation",
    35: "Comedy", 80: "Crime", 99: "Documentary",
    18: "Drama", 10751: "Family", 14: "Fantasy",
    36: "History", 27: "Horror", 10402: "Music",
    9648: "Mystery", 10749: "Romance",
    878: "Science Fiction", 10770: "TV Movie",
    53: "Thriller", 10752: "War", 37: "Western",
}

TV_GENRE_MAP = {
    10759: "Action & Adventure", 16: "Animation",
    35: "Comedy", 80: "Crime", 99: "Documentary",
    18: "Drama", 10751: "Family", 10762: "Kids",
    9648: "Mystery", 10763: "News", 10764: "Reality",
    10765: "Sci-Fi & Fantasy", 10766: "Soap",
    10767: "Talk", 10768: "War & Politics", 37: "Western",
}

# Fallback: when overview is too short, use genres to guess vibes
GENRE_VIBE_FALLBACK = {
    "Action": ["adrenaline_epic", "spectacle_fun"],
    "Adventure": ["adrenaline_epic", "wanderlust"],
    "Animation": ["surreal_dreamlike", "found_family"],
    "Comedy": ["raunchy_fun", "warm_comfort", "quirky_indie"],
    "Crime": ["stylish_crime", "dark_gritty"],
    "Documentary": ["authentic_real"],
    "Drama": ["authentic_real", "cathartic_cry", "beautiful_ache"],
    "Family": ["warm_comfort", "found_family"],
    "Fantasy": ["surreal_dreamlike", "adrenaline_epic"],
    "History": ["authentic_real", "cathartic_cry"],
    "Horror": ["creeping_dread", "dark_gritty"],
    "Music": ["musical_euphoria"],
    "Mystery": ["mind_bending", "psychological_thriller"],
    "Romance": ["bittersweet_romance", "warm_comfort"],
    "Science Fiction": ["cosmic_wonder", "mind_bending"],
    "Sci-Fi & Fantasy": ["cosmic_wonder", "mind_bending"],
    "Thriller": ["psychological_thriller", "dark_gritty"],
    "War": ["dark_gritty", "cathartic_cry"],
    "War & Politics": ["dark_gritty", "anti_establishment"],
    "Western": ["dark_gritty", "adrenaline_epic"],
    "Action & Adventure": ["adrenaline_epic", "spectacle_fun"],
    "Kids": ["warm_comfort", "found_family"],
    "TV Movie": ["warm_comfort"],
    "Reality": ["authentic_real"],
    "Soap": ["bittersweet_romance"],
    "Talk": ["authentic_real"],
    "News": ["authentic_real"],
}


# ═══════════════════════════════════════════════════════
#  RATE LIMITER
# ═══════════════════════════════════════════════════════

class RateLimiter:
    """Respects TMDb API limit: 40 requests per 10 seconds."""

    def __init__(self, max_req=38, period=10):
        self.max_req = max_req
        self.period = period
        self.timestamps = deque()

    def wait(self):
        now = time.time()
        while self.timestamps and now - self.timestamps[0] > self.period:
            self.timestamps.popleft()
        if len(self.timestamps) >= self.max_req:
            sleep_time = self.period - (now - self.timestamps[0]) + 0.2
            if sleep_time > 0:
                time.sleep(sleep_time)
        self.timestamps.append(time.time())


limiter = RateLimiter()


# ═══════════════════════════════════════════════════════
#  TMDb API HELPERS
# ═══════════════════════════════════════════════════════

def tmdb_get(endpoint, params=None):
    """Rate-limited TMDb API request with retry."""
    if not TMDB_API_KEY:
        print("\n❌ ERROR: Set your TMDB_API_KEY at the top of this file!")
        print("   Get a free key at: https://www.themoviedb.org/settings/api")
        sys.exit(1)

    limiter.wait()
    url = f"https://api.themoviedb.org/3/{endpoint}"
    if params is None:
        params = {}
    params["api_key"] = TMDB_API_KEY

    for attempt in range(5):
        try:
            resp = requests.get(url, params=params, timeout=20)
            if resp.status_code == 200:
                return resp.json()
            elif resp.status_code == 429:
                wait = int(resp.headers.get("Retry-After", 5))
                print(f"    Rate limited, waiting {wait}s...")
                time.sleep(wait + 1)
            elif resp.status_code == 401:
                print("\n❌ Invalid API key! Check your TMDB_API_KEY.")
                sys.exit(1)
            else:
                time.sleep(1)
        except requests.RequestException:
            time.sleep(2)

    return None


# ═══════════════════════════════════════════════════════
#  STEP 1: DOWNLOAD ALL MOVIES
# ═══════════════════════════════════════════════════════

def load_existing_ids(filepath):
    """Load already-downloaded IDs for resume support."""
    ids = set()
    if filepath.exists():
        with open(filepath, "r", encoding="utf-8") as f:
            for line in f:
                try:
                    ids.add(json.loads(line)["id"])
                except (json.JSONDecodeError, KeyError):
                    pass
    return ids


def download_discover(media_type, output_file, genre_map):
    """
    Download all entries using TMDb discover endpoint.
    Iterates year by year, page by page.
    Automatically splits years with >10,000 results.
    """
    existing = load_existing_ids(output_file)
    if existing:
        print(f"  Resuming: {len(existing):,} already downloaded")

    total_new = 0
    total_skipped = 0
    endpoint = f"discover/{media_type}"

    # Date field names differ between movie and tv
    if media_type == "movie":
        date_field_gte = "primary_release_date.gte"
        date_field_lte = "primary_release_date.lte"
    else:
        date_field_gte = "first_air_date.gte"
        date_field_lte = "first_air_date.lte"

    with open(output_file, "a", encoding="utf-8") as f:

        for year in range(YEAR_START, YEAR_END + 1):

            # Try the whole year first
            date_ranges = [(f"{year}-01-01", f"{year}-12-31")]

            for date_start, date_end in date_ranges:
                # Get first page to check total
                result = tmdb_get(endpoint, {
                    date_field_gte: date_start,
                    date_field_lte: date_end,
                    "vote_count.gte": MIN_VOTES,
                    "sort_by": "popularity.desc",
                    "page": 1,
                    "language": "en-US",
                })

                if not result:
                    continue

                total_pages = min(result.get("total_pages", 0), 500)
                total_results = result.get("total_results", 0)

                if total_results == 0:
                    continue

                # If too many results, split into quarters
                if total_pages >= 500 and date_start.endswith("01-01"):
                    quarters = [
                        (f"{year}-01-01", f"{year}-03-31"),
                        (f"{year}-04-01", f"{year}-06-30"),
                        (f"{year}-07-01", f"{year}-09-30"),
                        (f"{year}-10-01", f"{year}-12-31"),
                    ]
                    # Replace current range with quarters
                    date_ranges.extend(quarters)
                    continue

                # Process first page results
                year_count = 0
                year_count += process_page(
                    result, media_type, genre_map,
                    existing, f, year
                )

                # Process remaining pages
                for page in range(2, total_pages + 1):
                    result = tmdb_get(endpoint, {
                        date_field_gte: date_start,
                        date_field_lte: date_end,
                        "vote_count.gte": MIN_VOTES,
                        "sort_by": "popularity.desc",
                        "page": page,
                        "language": "en-US",
                    })
                    if not result:
                        continue

                    year_count += process_page(
                        result, media_type, genre_map,
                        existing, f, year
                    )

                total_new += year_count

            # Progress per year
            label = "movies" if media_type == "movie" else "series"
            print(f"  {year}: downloaded — total so far: "
                  f"{total_new + len(existing):,} {label}")

    return total_new + len(existing)


def process_page(result, media_type, genre_map, existing, f, year):
    """Process one page of discover results."""
    count = 0
    for item in result.get("results", []):
        mid = item.get("id")
        if not mid or mid in existing:
            continue

        # Skip adult content
        if item.get("adult", False):
            continue

        # Resolve genre IDs to names
        genres = []
        for gid in item.get("genre_ids", []):
            name = genre_map.get(gid)
            if name:
                genres.append(name)

        # Extract year from date
        if media_type == "movie":
            date_str = item.get("release_date", "")
        else:
            date_str = item.get("first_air_date", "")
        item_year = date_str[:4] if date_str else str(year)

        # Build record
        record = {
            "id": mid,
            "title": item.get("title") or item.get("name", ""),
            "original_title": (item.get("original_title")
                               or item.get("original_name", "")),
            "year": item_year,
            "overview": item.get("overview", ""),
            "genres": genres,
            "vote_average": item.get("vote_average", 0),
            "vote_count": item.get("vote_count", 0),
            "popularity": item.get("popularity", 0),
            "original_language": item.get("original_language", ""),
            "type": "movie" if media_type == "movie" else "series",
        }

        f.write(json.dumps(record, ensure_ascii=False) + "\n")
        existing.add(mid)
        count += 1

    return count


# ═══════════════════════════════════════════════════════
#  STEP 2: CLASSIFY EVERY MOVIE INTO VIBES
# ═══════════════════════════════════════════════════════

STOP_WORDS = {
    'the', 'a', 'an', 'is', 'are', 'was', 'were', 'be', 'been',
    'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will',
    'would', 'could', 'should', 'may', 'might', 'shall', 'can',
    'to', 'of', 'in', 'for', 'on', 'with', 'at', 'by', 'from',
    'as', 'into', 'through', 'during', 'before', 'after', 'above',
    'below', 'between', 'out', 'off', 'over', 'under', 'again',
    'then', 'once', 'here', 'there', 'when', 'where', 'why', 'how',
    'all', 'each', 'every', 'both', 'few', 'more', 'most', 'other',
    'some', 'such', 'no', 'nor', 'not', 'only', 'own', 'same', 'so',
    'than', 'too', 'very', 'just', 'because', 'but', 'and', 'or',
    'if', 'while', 'about', 'up', 'down', 'that', 'this', 'these',
    'those', 'it', 'its', 'i', 'me', 'my', 'we', 'our', 'you',
    'your', 'he', 'him', 'his', 'she', 'her', 'they', 'them',
    'their', 'what', 'which', 'who', 'whom', 'must', 'also', 'back',
    'well', 'even', 'new', 'first', 'last', 'two', 'one', 'three',
}


class VibeClassifier:
    """
    Pure Python TF-IDF classifier.
    Assigns top 3 vibes to each movie based on overview + genres.
    """

    def __init__(self):
        self.vibe_ids = list(VIBES.keys())
        self.vibe_profiles = []
        self.idf = {}
        self._build_profiles()

    @staticmethod
    def tokenize(text):
        words = re.findall(r'[a-z]+', text.lower())
        return [w for w in words if w not in STOP_WORDS and len(w) > 2]

    def _build_profiles(self):
        """Build TF-IDF profiles for all 25 vibes."""
        docs = []
        for vid in self.vibe_ids:
            v = VIBES[vid]
            text = ' '.join([
                (v['name'] + ' ') * 3,
                (v['tagline'] + ' ') * 2,
                v['description'],
                (' '.join(v['mood_keywords']) + ' ') * 5,
                (' '.join(v['feelings']) + ' ') * 3,
            ])
            docs.append(self.tokenize(text))

        n = len(docs)
        doc_freq = defaultdict(int)
        for doc in docs:
            for w in set(doc):
                doc_freq[w] += 1

        self.idf = {
            w: math.log((n + 1) / (c + 1)) + 1.0
            for w, c in doc_freq.items()
        }

        self.vibe_profiles = []
        for doc in docs:
            tf = Counter(doc)
            mx = max(tf.values()) if tf else 1
            profile = {}
            for w, c in tf.items():
                profile[w] = (0.5 + 0.5 * c / mx) * self.idf.get(w, 1.0)
            self.vibe_profiles.append(profile)

    def _cosine(self, a, b):
        common = set(a) & set(b)
        if not common:
            return 0.0
        dot = sum(a[w] * b[w] for w in common)
        na = math.sqrt(sum(v * v for v in a.values()))
        nb = math.sqrt(sum(v * v for v in b.values()))
        if na == 0 or nb == 0:
            return 0.0
        return dot / (na * nb)

    def classify(self, overview, genres):
        """
        Classify a single movie into its top 3 vibes.
        Returns: [(vibe_id, score), ...]
        """
        # Build text from overview + genres (genres repeated for weight)
        genre_text = ' '.join(genres) if genres else ''
        full_text = overview + ' ' + (genre_text + ' ') * 3

        tokens = self.tokenize(full_text)

        # If very little text, use genre fallback
        if len(tokens) < 5:
            return self._genre_fallback(genres)

        # Build query TF-IDF
        tf = Counter(tokens)
        mx = max(tf.values()) if tf else 1
        query = {}
        for w, c in tf.items():
            query[w] = (0.5 + 0.5 * c / mx) * self.idf.get(w, 1.0)

        # Score against all vibes
        scores = []
        for i, profile in enumerate(self.vibe_profiles):
            sim = self._cosine(query, profile)
            scores.append((self.vibe_ids[i], sim))

        scores.sort(key=lambda x: x[1], reverse=True)

        # Take top 3 with minimum threshold
        result = []
        for vid, score in scores[:3]:
            if score > 0.01 or len(result) == 0:
                result.append((vid, round(score, 4)))

        # If scores are very low, boost with genre fallback
        if result[0][1] < 0.05:
            fallback = self._genre_fallback(genres)
            if fallback:
                # Merge: keep top result, add fallback vibes
                existing_ids = {v[0] for v in result}
                for vid, score in fallback:
                    if vid not in existing_ids and len(result) < 3:
                        result.append((vid, score))

        return result[:3]

    def _genre_fallback(self, genres):
        """Assign vibes based purely on genres."""
        vibe_counts = defaultdict(float)
        for genre in genres:
            for vibe in GENRE_VIBE_FALLBACK.get(genre, []):
                vibe_counts[vibe] += 0.1

        if not vibe_counts:
            return [("warm_comfort", 0.05)]

        sorted_vibes = sorted(
            vibe_counts.items(), key=lambda x: x[1], reverse=True
        )
        return sorted_vibes[:3]


def classify_all():
    """Read raw downloads, classify each, save results."""
    classifier = VibeClassifier()

    # Count total entries
    total = 0
    for raw_file in [MOVIES_RAW, SERIES_RAW]:
        if raw_file.exists():
            with open(raw_file, "r", encoding="utf-8") as f:
                total += sum(1 for _ in f)

    print(f"\n  Total entries to classify: {total:,}")

    # Check for resume
    done_ids = set()
    if CLASSIFIED_FILE.exists():
        with open(CLASSIFIED_FILE, "r", encoding="utf-8") as f:
            for line in f:
                try:
                    done_ids.add(json.loads(line)["id"])
                except (json.JSONDecodeError, KeyError):
                    pass
        if done_ids:
            print(f"  Resuming: {len(done_ids):,} already classified")

    processed = len(done_ids)
    start_time = time.time()

    with open(CLASSIFIED_FILE, "a", encoding="utf-8") as fout:
        for raw_file in [MOVIES_RAW, SERIES_RAW]:
            if not raw_file.exists():
                continue

            with open(raw_file, "r", encoding="utf-8") as fin:
                for line in fin:
                    try:
                        entry = json.loads(line)
                    except json.JSONDecodeError:
                        continue

                    if entry["id"] in done_ids:
                        continue

                    # Classify
                    vibes = classifier.classify(
                        entry.get("overview", ""),
                        entry.get("genres", [])
                    )

                    entry["vibes"] = [
                        {"vibe_id": vid, "score": score}
                        for vid, score in vibes
                    ]

                    fout.write(
                        json.dumps(entry, ensure_ascii=False) + "\n"
                    )

                    processed += 1
                    if processed % 5000 == 0:
                        elapsed = time.time() - start_time
                        rate = (processed - len(done_ids)) / elapsed
                        remaining = (total - processed) / rate if rate > 0 else 0
                        mins_left = int(remaining / 60)
                        print(
                            f"  Classified: {processed:,}/{total:,} "
                            f"({processed/total*100:.1f}%) — "
                            f"~{mins_left} min remaining"
                        )

    return processed


# ═══════════════════════════════════════════════════════
#  STEP 3: BUILD SQLITE DATABASE
# ═══════════════════════════════════════════════════════

def build_sqlite():
    """Build the final SQLite database from classified data."""

    if DB_OUTPUT.exists():
        DB_OUTPUT.unlink()

    conn = sqlite3.connect(str(DB_OUTPUT))
    cur = conn.cursor()

    # Create tables
    cur.executescript("""
        CREATE TABLE media (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            original_title TEXT,
            year TEXT,
            overview TEXT,
            type TEXT NOT NULL,
            vote_average REAL DEFAULT 0,
            vote_count INTEGER DEFAULT 0,
            popularity REAL DEFAULT 0,
            original_language TEXT
        );

        CREATE TABLE media_genres (
            media_id INTEGER,
            genre TEXT,
            FOREIGN KEY (media_id) REFERENCES media(id)
        );

        CREATE TABLE media_vibes (
            media_id INTEGER,
            vibe_id TEXT NOT NULL,
            score REAL NOT NULL,
            rank INTEGER NOT NULL,
            FOREIGN KEY (media_id) REFERENCES media(id)
        );

        CREATE VIRTUAL TABLE media_fts USING fts5(
            title, original_title, overview,
            content='media', content_rowid='id'
        );
    """)

    # Insert data
    count = 0
    with open(CLASSIFIED_FILE, "r", encoding="utf-8") as f:
        for line in f:
            try:
                m = json.loads(line)
            except json.JSONDecodeError:
                continue

            cur.execute("""
                INSERT OR IGNORE INTO media
                (id, title, original_title, year, overview,
                 type, vote_average, vote_count, popularity,
                 original_language)
                VALUES (?,?,?,?,?,?,?,?,?,?)
            """, (
                m["id"], m["title"], m.get("original_title", ""),
                m.get("year", ""), m.get("overview", ""),
                m["type"], m.get("vote_average", 0),
                m.get("vote_count", 0), m.get("popularity", 0),
                m.get("original_language", ""),
            ))

            mid = m["id"]

            for genre in m.get("genres", []):
                cur.execute(
                    "INSERT INTO media_genres VALUES (?,?)",
                    (mid, genre)
                )

            for rank, vibe in enumerate(m.get("vibes", []), 1):
                cur.execute(
                    "INSERT INTO media_vibes VALUES (?,?,?,?)",
                    (mid, vibe["vibe_id"], vibe["score"], rank)
                )

            count += 1
            if count % 25000 == 0:
                conn.commit()
                print(f"  Inserted: {count:,}")

    conn.commit()

    # Build FTS index
    print("  Building full-text search index...")
    cur.execute("""
        INSERT INTO media_fts(rowid, title, original_title, overview)
        SELECT id, title, original_title, overview FROM media
    """)

    # Build indices
    print("  Building database indices...")
    cur.executescript("""
        CREATE INDEX idx_mv_vibe ON media_vibes(vibe_id);
        CREATE INDEX idx_mv_media ON media_vibes(media_id);
        CREATE INDEX idx_mg_genre ON media_genres(genre);
        CREATE INDEX idx_mg_media ON media_genres(media_id);
        CREATE INDEX idx_m_type ON media(type);
        CREATE INDEX idx_m_lang ON media(original_language);
        CREATE INDEX idx_m_votes ON media(vote_count DESC);
        CREATE INDEX idx_m_pop ON media(popularity DESC);
        CREATE INDEX idx_m_year ON media(year);
    """)

    conn.commit()

    # Optimize
    print("  Optimizing database...")
    cur.execute("ANALYZE")
    cur.execute("VACUUM")
    conn.commit()

    # Stats
    cur.execute("SELECT COUNT(*) FROM media WHERE type='movie'")
    n_movies = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM media WHERE type='series'")
    n_series = cur.fetchone()[0]
    cur.execute("SELECT COUNT(DISTINCT original_language) FROM media")
    n_langs = cur.fetchone()[0]
    cur.execute(
        "SELECT MIN(year), MAX(year) FROM media WHERE year != ''"
    )
    yr = cur.fetchone()

    conn.close()

    size_mb = DB_OUTPUT.stat().st_size / (1024 * 1024)

    return n_movies, n_series, n_langs, yr, size_mb


# ═══════════════════════════════════════════════════════
#  MAIN PIPELINE
# ═══════════════════════════════════════════════════════

def main():
    print("=" * 65)
    print("  🎬 VibeMatch Full Database Builder")
    print("=" * 65)

    if not TMDB_API_KEY:
        print("\n❌ You need a TMDb API key!")
        print("   1. Go to: https://www.themoviedb.org/settings/api")
        print("   2. Sign up (free)")
        print("   3. Request an API key (choose 'Developer')")
        print("   4. Paste the key into TMDB_API_KEY at the top")
        print("   5. Run this script again")
        sys.exit(1)

    DATA_DIR.mkdir(exist_ok=True)
    overall_start = time.time()

    # ── STEP 1A: Download Movies ─────────────────────
    print(f"\n{'─'*65}")
    print("📥 STEP 1/4: Downloading ALL movies from TMDb...")
    print(f"   Years: {YEAR_START}-{YEAR_END}")
    print(f"   Min votes: {MIN_VOTES}")
    print(f"   (This takes 1-3 hours. Safe to stop & restart.)")
    print(f"{'─'*65}\n")

    n_movies = download_discover("movie", MOVIES_RAW, MOVIE_GENRE_MAP)
    print(f"\n  ✅ Movies: {n_movies:,}")

    # ── STEP 1B: Download TV Series ──────────────────
    print(f"\n{'─'*65}")
    print("📥 STEP 2/4: Downloading ALL TV series from TMDb...")
    print(f"{'─'*65}\n")

    n_series = download_discover("tv", SERIES_RAW, TV_GENRE_MAP)
    print(f"\n  ✅ Series: {n_series:,}")

    # ── STEP 2: Classify ─────────────────────────────
    print(f"\n{'─'*65}")
    print("🧠 STEP 3/4: Classifying every entry into vibes...")
    print("   Using TF-IDF text analysis against 25 vibe profiles")
    print(f"{'─'*65}")

    total_classified = classify_all()
    print(f"\n  ✅ Classified: {total_classified:,} entries")

    # ── STEP 3: Build SQLite ─────────────────────────
    print(f"\n{'─'*65}")
    print("🗃️  STEP 4/4: Building SQLite database...")
    print(f"{'─'*65}\n")

    n_mov, n_ser, n_lang, yr, size = build_sqlite()

    # ── DONE ─────────────────────────────────────────
    elapsed = time.time() - overall_start
    hours = int(elapsed // 3600)
    mins = int((elapsed % 3600) // 60)

    print(f"\n{'='*65}")
    print(f"  ✅ DATABASE BUILD COMPLETE!")
    print(f"{'='*65}")
    print(f"  Movies:      {n_mov:,}")
    print(f"  TV Series:   {n_ser:,}")
    print(f"  Languages:   {n_lang}")
    print(f"  Year range:  {yr[0]} — {yr[1]}")
    print(f"  Database:    {DB_OUTPUT} ({size:.1f} MB)")
    print(f"  Build time:  {hours}h {mins}m")
    print(f"{'='*65}")
    print(f"\n  NEXT STEP:")
    print(f"  Copy '{DB_OUTPUT}' into your vibematch_apk/ folder")
    print(f"  Then rebuild the APK with: buildozer android debug")
    print(f"{'='*65}\n")


if __name__ == "__main__":
    main()