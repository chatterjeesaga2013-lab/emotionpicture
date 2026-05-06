 """
VibeMatch — AI Movie & Series Recommendation App
Runs 100% offline on Android

Supports two data sources:
  1. movies.db (SQLite — 300K+ movies from TMDb)
  2. Hardcoded fallback (220+ movies from database.py)
"""

import os
import math
import re
import random
import sqlite3
from collections import Counter, defaultdict
from functools import partial

from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen, SlideTransition
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.widget import Widget
from kivy.properties import StringProperty
from kivy.metrics import dp, sp
from kivy.core.window import Window

Window.clearcolor = (0.059, 0.059, 0.102, 1)

from database import VIBES, MOVIES, QUIZ_QUESTIONS


# ═══════════════════════════════════════════════════════
#  VIBE MATCHING ENGINE (Pure Python TF-IDF)
#  Matches user mood text → best vibes
#  Same for both SQLite and hardcoded modes
# ═══════════════════════════════════════════════════════

STOP_WORDS = {
    'the', 'a', 'an', 'is', 'are', 'was', 'were', 'be', 'been', 'being',
    'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could',
    'should', 'may', 'might', 'shall', 'can', 'to', 'of', 'in', 'for',
    'on', 'with', 'at', 'by', 'from', 'as', 'into', 'through', 'during',
    'before', 'after', 'above', 'below', 'between', 'out', 'off', 'over',
    'under', 'again', 'further', 'then', 'once', 'here', 'there', 'when',
    'where', 'why', 'how', 'all', 'each', 'every', 'both', 'few', 'more',
    'most', 'other', 'some', 'such', 'no', 'nor', 'not', 'only', 'own',
    'same', 'so', 'than', 'too', 'very', 'just', 'because', 'but', 'and',
    'or', 'if', 'while', 'about', 'up', 'down', 'that', 'this', 'these',
    'those', 'it', 'its', 'i', 'me', 'my', 'we', 'our', 'you', 'your',
    'he', 'him', 'his', 'she', 'her', 'they', 'them', 'their', 'what',
    'which', 'who', 'whom', 'like', 'want', 'need', 'feel', 'feeling',
    'something', 'thing', 'things', 'really', 'get', 'got', 'make',
    'made', 'know', 'think', 'see', 'look', 'looking', 'much', 'way',
    'also', 'well', 'back', 'even', 'give', 'day', 'right', 'come',
    'take', 'good', 'new', 'first', 'last', 'long', 'great', 'little',
    'just', 'life', 'man', 'world', 'still', 'find', 'going', 'movie',
    'film', 'show', 'movies', 'films', 'shows', 'watching', 'watch',
}


class VibeMatcher:
    """Matches mood text to vibes using TF-IDF cosine similarity."""

    def __init__(self):
        self.vibe_ids = list(VIBES.keys())
        self.vibe_profiles = []
        self.idf = {}
        self._build()

    @staticmethod
    def tokenize(text):
        words = re.findall(r'[a-z]+', text.lower())
        return [w for w in words if w not in STOP_WORDS and len(w) > 2]

    def _build(self):
        docs = []
        for vid in self.vibe_ids:
            v = VIBES[vid]
            text = ' '.join([
                (v['name'] + ' ') * 3,
                (v['tagline'] + ' ') * 2,
                v['description'],
                (' '.join(v['mood_keywords']) + ' ') * 4,
                (' '.join(v['feelings']) + ' ') * 3,
            ])
            docs.append(self.tokenize(text))

        n_docs = len(docs)
        doc_freq = defaultdict(int)
        for doc in docs:
            for w in set(doc):
                doc_freq[w] += 1

        self.idf = {
            w: math.log((n_docs + 1) / (c + 1)) + 1.0
            for w, c in doc_freq.items()
        }

        self.vibe_profiles = []
        for doc in docs:
            tf = Counter(doc)
            mx = max(tf.values()) if tf else 1
            p = {}
            for w, c in tf.items():
                p[w] = (0.5 + 0.5 * c / mx) * self.idf.get(w, 1.0)
            self.vibe_profiles.append(p)

    def match(self, text, top_k=5):
        tokens = self.tokenize(text)
        if not tokens:
            return [(self.vibe_ids[0], 0.1)]

        tf = Counter(tokens)
        mx = max(tf.values())
        query = {}
        for w, c in tf.items():
            query[w] = (0.5 + 0.5 * c / mx) * self.idf.get(w, 1.0)

        scores = []
        for i, p in enumerate(self.vibe_profiles):
            common = set(query) & set(p)
            if not common:
                scores.append((self.vibe_ids[i], 0.0))
                continue
            dot = sum(query[w] * p[w] for w in common)
            na = math.sqrt(sum(v * v for v in query.values()))
            nb = math.sqrt(sum(v * v for v in p.values()))
            sim = dot / (na * nb) if na and nb else 0
            scores.append((self.vibe_ids[i], sim))

        scores.sort(key=lambda x: x[1], reverse=True)
        return scores[:top_k]

    def process_quiz(self, answers):
        weights = defaultdict(float)
        for qi, ai in enumerate(answers):
            if qi >= len(QUIZ_QUESTIONS):
                break
            q = QUIZ_QUESTIONS[qi]
            if ai >= len(q['options']):
                continue
            _, wm = q['options'][ai]
            for vid, w in wm.items():
                weights[vid] += w

        if not weights:
            return []
        mx = max(weights.values())
        result = sorted(weights.items(), key=lambda x: x[1], reverse=True)
        return [(v, round(w / mx, 3)) for v, w in result if w > 0]


# ═══════════════════════════════════════════════════════
#  MOVIE DATA SOURCE — SQLite or Hardcoded
# ═══════════════════════════════════════════════════════

def _score_label(score, max_score):
    ratio = score / max_score if max_score > 0 else 0
    if ratio >= 0.85:
        return "Perfect Match"
    elif ratio >= 0.65:
        return "Strong Match"
    elif ratio >= 0.45:
        return "Good Match"
    elif ratio >= 0.25:
        return "Decent Match"
    return "Worth a Try"


class HardcodedSource:
    """Movie data from the hardcoded MOVIES list in database.py."""

    def __init__(self):
        self.movies = MOVIES

    def get_count(self):
        m = sum(1 for x in self.movies if x['type'] == 'movie')
        s = sum(1 for x in self.movies if x['type'] == 'series')
        return m, s

    def recommend(self, vibe_scores, n=10, include_series=True,
                  exclude=None):
        exclude = exclude or set()
        scored = []
        for movie in self.movies:
            if movie['title'] in exclude:
                continue
            if not include_series and movie['type'] == 'series':
                continue
            score = 0.0
            matches = []
            for vid, weight in vibe_scores:
                if vid in movie['vibes']:
                    pos = movie['vibes'].index(vid)
                    score += weight * (1.0 / (1 + pos * 0.3))
                    matches.append(vid)
            if score > 0:
                score *= 1 + (len(matches) - 1) * 0.15
                scored.append((movie, score, matches))

        scored.sort(key=lambda x: x[1], reverse=True)
        ms = scored[0][1] if scored else 1
        results = []
        for movie, score, matches in scored[:n]:
            results.append({
                'movie': movie,
                'score': round(score, 3),
                'matched_vibes': matches,
                'match_strength': _score_label(score, ms),
            })
        return results

    def search(self, query):
        q = query.lower()
        results = []
        for m in self.movies:
            sc = 0
            if q in m['title'].lower():
                sc += 10
            for g in m['genres']:
                if q in g.lower():
                    sc += 3
            for t in m['tags']:
                if q in t.lower():
                    sc += 2
            if q in m.get('desc', '').lower():
                sc += 1
            if sc > 0:
                results.append((m, sc))
        results.sort(key=lambda x: x[1], reverse=True)
        return [r[0] for r in results[:20]]

    def find_similar(self, title, n=10):
        target = None
        for m in self.movies:
            if title.lower() in m['title'].lower():
                target = m
                break
        if not target:
            return None, []
        vs = [(v, 1.0 / (1 + i * 0.3))
              for i, v in enumerate(target['vibes'])]
        recs = self.recommend(vs, n=n + 1, exclude={target['title']})
        return target, recs[:n]

    def random_vibe(self, n=8):
        vid = random.choice(list(VIBES.keys()))
        recs = self.recommend([(vid, 1.0)], n=n)
        return vid, recs


class SQLiteSource:
    """Movie data from the full SQLite database."""

    def __init__(self, db_path):
        self.db = sqlite3.connect(db_path)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("PRAGMA cache_size=5000")

    def get_count(self):
        c = self.db.cursor()
        c.execute("SELECT COUNT(*) FROM media WHERE type='movie'")
        m = c.fetchone()[0]
        c.execute("SELECT COUNT(*) FROM media WHERE type='series'")
        s = c.fetchone()[0]
        return m, s

    def recommend(self, vibe_scores, n=10, include_series=True,
                  exclude=None):
        if not vibe_scores:
            return []

        # Build dynamic CASE expression for weighted scoring
        cases = []
        params = []
        vibe_ids = []
        for vid, weight in vibe_scores[:5]:
            cases.append("WHEN mv.vibe_id = ? THEN ?")
            params.extend([vid, weight])
            vibe_ids.append(vid)

        case_expr = "CASE " + " ".join(cases) + " ELSE 0 END"
        placeholders = ",".join(["?"] * len(vibe_ids))
        type_filter = "" if include_series else "AND m.type = 'movie'"

        query = f"""
            SELECT m.id, m.title, m.original_title, m.year,
                   m.overview, m.type, m.vote_average,
                   m.vote_count, m.original_language,
                   SUM(({case_expr}) *
                       (1.0 / (1 + (mv.rank - 1) * 0.3)))
                   * (1.0 + (COUNT(*) - 1) * 0.15) AS match_score,
                   GROUP_CONCAT(mv.vibe_id, ',') AS matched_vibes
            FROM media m
            JOIN media_vibes mv ON mv.media_id = m.id
            WHERE mv.vibe_id IN ({placeholders})
            {type_filter}
            GROUP BY m.id
            HAVING match_score > 0
            ORDER BY match_score DESC, m.vote_count DESC
            LIMIT ?
        """

        all_params = params + vibe_ids + [n + 5]

        try:
            cursor = self.db.cursor()
            cursor.execute(query, all_params)
            rows = cursor.fetchall()
        except sqlite3.Error:
            return []

        if not rows:
            return []

        max_s = rows[0]["match_score"] if rows else 1
        results = []
        exclude = exclude or set()

        for row in rows:
            if row["title"] in exclude:
                continue
            if len(results) >= n:
                break

            matched = (row["matched_vibes"] or "").split(",")
            matched = [v for v in matched if v in VIBES]

            movie_data = {
                'title': row["title"],
                'year': row["year"] or "",
                'desc': (row["overview"] or "")[:200],
                'type': row["type"],
                'vibes': matched,
                'genres': self._get_genres(row["id"]),
                'tags': [],
                'vote_average': row["vote_average"],
                'language': row["original_language"],
            }

            results.append({
                'movie': movie_data,
                'score': round(row["match_score"], 3),
                'matched_vibes': matched[:3],
                'match_strength': _score_label(
                    row["match_score"], max_s
                ),
            })

        return results

    def _get_genres(self, media_id):
        try:
            c = self.db.cursor()
            c.execute(
                "SELECT genre FROM media_genres WHERE media_id=?",
                (media_id,)
            )
            return [r[0] for r in c.fetchall()]
        except sqlite3.Error:
            return []

    def search(self, query):
        c = self.db.cursor()
        clean = re.sub(r'[^\w\s]', '', query)
        words = clean.split()
        if not words:
            return []

        fts_q = " OR ".join(f'"{w}"' for w in words if len(w) > 1)
        if not fts_q:
            return []

        try:
            c.execute("""
                SELECT m.id, m.title, m.year, m.overview,
                       m.type, m.original_language
                FROM media_fts fts
                JOIN media m ON m.id = fts.rowid
                WHERE media_fts MATCH ?
                ORDER BY rank
                LIMIT 25
            """, (fts_q,))
            rows = c.fetchall()
        except sqlite3.Error:
            return []

        results = []
        for r in rows:
            vibes = self._get_vibes(r[0])
            results.append({
                'title': r[1],
                'year': r[2] or "",
                'desc': (r[3] or "")[:150],
                'type': r[4],
                'vibes': vibes,
                'genres': self._get_genres(r[0]),
                'tags': [],
                'language': r[5],
            })
        return results

    def _get_vibes(self, media_id):
        try:
            c = self.db.cursor()
            c.execute(
                "SELECT vibe_id FROM media_vibes "
                "WHERE media_id=? ORDER BY rank LIMIT 3",
                (media_id,)
            )
            return [r[0] for r in c.fetchall()]
        except sqlite3.Error:
            return []

    def find_similar(self, title, n=10):
        c = self.db.cursor()
        try:
            c.execute(
                "SELECT id, title, year, overview, type "
                "FROM media WHERE title LIKE ? "
                "ORDER BY vote_count DESC LIMIT 1",
                (f"%{title}%",)
            )
            row = c.fetchone()
        except sqlite3.Error:
            return None, []

        if not row:
            return None, []

        vibes = self._get_vibes(row[0])
        target = {
            'title': row[1], 'year': row[2] or "",
            'desc': (row[3] or "")[:200], 'type': row[4],
            'vibes': vibes, 'genres': self._get_genres(row[0]),
            'tags': [],
        }

        vs = [(v, 1.0 / (1 + i * 0.3)) for i, v in enumerate(vibes)]
        recs = self.recommend(vs, n=n + 1, exclude={target['title']})
        return target, recs[:n]

    def random_vibe(self, n=8):
        vid = random.choice(list(VIBES.keys()))
        recs = self.recommend([(vid, 1.0)], n=n)
        return vid, recs


# ═══════════════════════════════════════════════════════
#  INITIALIZE THE RIGHT DATA SOURCE
# ═══════════════════════════════════════════════════════

vibe_matcher = VibeMatcher()

_db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        'movies.db')
if os.path.exists(_db_path):
    data_source = SQLiteSource(_db_path)
    _m, _s = data_source.get_count()
    DB_INFO = f"{_m:,} movies & {_s:,} series | SQLite | 100% offline"
else:
    data_source = HardcodedSource()
    _m, _s = data_source.get_count()
    DB_INFO = f"{_m} movies & {_s} series | Built-in | 100% offline"


# ═══════════════════════════════════════════════════════
#  KIVY UI LAYOUT (same visual design, wired to data_source)
# ═══════════════════════════════════════════════════════

KV = '''
#:import dp kivy.metrics.dp
#:import sp kivy.metrics.sp

<HomeScreen>:
    BoxLayout:
        orientation: "vertical"
        Widget:
            size_hint_y: None
            height: dp(45)
        Label:
            text: "VibeMatch"
            font_size: sp(44)
            bold: True
            color: 0.914, 0.271, 0.376, 1
            size_hint_y: None
            height: dp(58)
        Label:
            text: "Tell me how you feel.\\nI\\'ll tell you what to watch."
            font_size: sp(14)
            color: 0.533, 0.533, 0.667, 1
            halign: "center"
            size_hint_y: None
            height: dp(48)
        Widget:
            size_hint_y: None
            height: dp(18)
        ScrollView:
            do_scroll_x: False
            bar_width: 0
            BoxLayout:
                orientation: "vertical"
                size_hint_y: None
                height: self.minimum_height
                padding: dp(22), 0, dp(22), dp(24)
                spacing: dp(12)
                Button:
                    text: "Describe Your Mood"
                    size_hint_y: None
                    height: dp(58)
                    font_size: sp(16)
                    bold: True
                    background_normal: ""
                    background_color: 0.102, 0.102, 0.180, 1
                    on_release: root.manager.current = "mood"
                Button:
                    text: "Browse 25 Vibes"
                    size_hint_y: None
                    height: dp(58)
                    font_size: sp(16)
                    bold: True
                    background_normal: ""
                    background_color: 0.102, 0.102, 0.180, 1
                    on_release: root.manager.current = "browse"
                Button:
                    text: "Take Mood Quiz"
                    size_hint_y: None
                    height: dp(58)
                    font_size: sp(16)
                    bold: True
                    background_normal: ""
                    background_color: 0.102, 0.102, 0.180, 1
                    on_release: root.manager.current = "quiz"
                Button:
                    text: "Find Similar Movie"
                    size_hint_y: None
                    height: dp(58)
                    font_size: sp(16)
                    bold: True
                    background_normal: ""
                    background_color: 0.102, 0.102, 0.180, 1
                    on_release: root.manager.current = "similar"
                Button:
                    text: "Surprise Me!"
                    size_hint_y: None
                    height: dp(58)
                    font_size: sp(16)
                    bold: True
                    background_normal: ""
                    background_color: 0.322, 0.208, 0.510, 1
                    on_release: root.go_surprise()
                Button:
                    text: "Search Database"
                    size_hint_y: None
                    height: dp(58)
                    font_size: sp(16)
                    bold: True
                    background_normal: ""
                    background_color: 0.102, 0.102, 0.180, 1
                    on_release: root.manager.current = "search"
        Label:
            id: db_info_label
            text: ""
            font_size: sp(10)
            color: 0.35, 0.35, 0.50, 1
            size_hint_y: None
            height: dp(32)

<MoodScreen>:
    BoxLayout:
        orientation: "vertical"
        BoxLayout:
            size_hint_y: None
            height: dp(52)
            padding: dp(4)
            canvas.before:
                Color:
                    rgba: 0.086, 0.129, 0.243, 1
                Rectangle:
                    pos: self.pos
                    size: self.size
            Button:
                text: "< Back"
                size_hint_x: None
                width: dp(80)
                font_size: sp(14)
                background_normal: ""
                background_color: 0, 0, 0, 0
                color: 0.914, 0.271, 0.376, 1
                on_release: root.manager.current = "home"
            Label:
                text: "Describe Your Mood"
                font_size: sp(17)
                bold: True
        BoxLayout:
            size_hint_y: None
            height: dp(100)
            padding: dp(14), dp(8)
            TextInput:
                id: mood_input
                hint_text: "e.g. I feel lonely and want something atmospheric..."
                multiline: True
                font_size: sp(14)
                background_color: 0.102, 0.102, 0.180, 1
                foreground_color: 0.933, 0.933, 1.0, 1
                cursor_color: 0.914, 0.271, 0.376, 1
                hint_text_color: 0.4, 0.4, 0.55, 1
                padding: dp(12)
        Button:
            text: "Find Movies"
            size_hint: 0.5, None
            height: dp(46)
            pos_hint: {"center_x": 0.5}
            font_size: sp(15)
            bold: True
            background_normal: ""
            background_color: 0.914, 0.271, 0.376, 1
            on_release: root.analyze()
        Widget:
            size_hint_y: None
            height: dp(6)
        ScrollView:
            do_scroll_x: False
            bar_width: dp(2)
            bar_color: 0.914, 0.271, 0.376, 0.5
            BoxLayout:
                id: mood_results
                orientation: "vertical"
                size_hint_y: None
                height: self.minimum_height
                padding: dp(10), dp(4), dp(10), dp(20)
                spacing: dp(8)

<BrowseScreen>:
    BoxLayout:
        orientation: "vertical"
        BoxLayout:
            size_hint_y: None
            height: dp(52)
            padding: dp(4)
            canvas.before:
                Color:
                    rgba: 0.086, 0.129, 0.243, 1
                Rectangle:
                    pos: self.pos
                    size: self.size
            Button:
                text: "< Back"
                size_hint_x: None
                width: dp(80)
                font_size: sp(14)
                background_normal: ""
                background_color: 0, 0, 0, 0
                color: 0.914, 0.271, 0.376, 1
                on_release: root.manager.current = "home"
            Label:
                text: "Browse 25 Vibes"
                font_size: sp(17)
                bold: True
        ScrollView:
            do_scroll_x: False
            bar_width: dp(2)
            BoxLayout:
                id: vibe_list
                orientation: "vertical"
                size_hint_y: None
                height: self.minimum_height
                padding: dp(10), dp(6)
                spacing: dp(8)

<VibeDetailScreen>:
    BoxLayout:
        orientation: "vertical"
        BoxLayout:
            size_hint_y: None
            height: dp(52)
            padding: dp(4)
            canvas.before:
                Color:
                    rgba: 0.086, 0.129, 0.243, 1
                Rectangle:
                    pos: self.pos
                    size: self.size
            Button:
                text: "< Back"
                size_hint_x: None
                width: dp(80)
                font_size: sp(14)
                background_normal: ""
                background_color: 0, 0, 0, 0
                color: 0.914, 0.271, 0.376, 1
                on_release: root.go_back()
            Label:
                id: vibe_title_label
                text: ""
                font_size: sp(16)
                bold: True
        ScrollView:
            do_scroll_x: False
            bar_width: dp(2)
            BoxLayout:
                id: vibe_content
                orientation: "vertical"
                size_hint_y: None
                height: self.minimum_height
                padding: dp(10), dp(6)
                spacing: dp(8)

<QuizScreen>:
    BoxLayout:
        orientation: "vertical"
        BoxLayout:
            size_hint_y: None
            height: dp(52)
            padding: dp(4)
            canvas.before:
                Color:
                    rgba: 0.086, 0.129, 0.243, 1
                Rectangle:
                    pos: self.pos
                    size: self.size
            Button:
                text: "< Back"
                size_hint_x: None
                width: dp(80)
                font_size: sp(14)
                background_normal: ""
                background_color: 0, 0, 0, 0
                color: 0.914, 0.271, 0.376, 1
                on_release: root.manager.current = "home"
            Label:
                text: "Mood Quiz"
                font_size: sp(17)
                bold: True
        ScrollView:
            do_scroll_x: False
            bar_width: dp(2)
            BoxLayout:
                id: quiz_content
                orientation: "vertical"
                size_hint_y: None
                height: self.minimum_height
                padding: dp(10), dp(8), dp(10), dp(24)
                spacing: dp(10)

<SearchScreen>:
    BoxLayout:
        orientation: "vertical"
        BoxLayout:
            size_hint_y: None
            height: dp(52)
            padding: dp(4)
            canvas.before:
                Color:
                    rgba: 0.086, 0.129, 0.243, 1
                Rectangle:
                    pos: self.pos
                    size: self.size
            Button:
                text: "< Back"
                size_hint_x: None
                width: dp(80)
                font_size: sp(14)
                background_normal: ""
                background_color: 0, 0, 0, 0
                color: 0.914, 0.271, 0.376, 1
                on_release: root.manager.current = "home"
            Label:
                text: "Search"
                font_size: sp(17)
                bold: True
        BoxLayout:
            size_hint_y: None
            height: dp(54)
            padding: dp(10), dp(4)
            spacing: dp(8)
            TextInput:
                id: search_input
                hint_text: "Title, genre, or keyword..."
                multiline: False
                font_size: sp(14)
                background_color: 0.102, 0.102, 0.180, 1
                foreground_color: 0.933, 0.933, 1.0, 1
                cursor_color: 0.914, 0.271, 0.376, 1
                hint_text_color: 0.4, 0.4, 0.55, 1
                padding: dp(12)
                on_text_validate: root.do_search()
            Button:
                text: "Go"
                size_hint_x: None
                width: dp(60)
                font_size: sp(15)
                bold: True
                background_normal: ""
                background_color: 0.914, 0.271, 0.376, 1
                on_release: root.do_search()
        ScrollView:
            do_scroll_x: False
            bar_width: dp(2)
            BoxLayout:
                id: search_results
                orientation: "vertical"
                size_hint_y: None
                height: self.minimum_height
                padding: dp(10), dp(4)
                spacing: dp(8)

<SimilarScreen>:
    BoxLayout:
        orientation: "vertical"
        BoxLayout:
            size_hint_y: None
            height: dp(52)
            padding: dp(4)
            canvas.before:
                Color:
                    rgba: 0.086, 0.129, 0.243, 1
                Rectangle:
                    pos: self.pos
                    size: self.size
            Button:
                text: "< Back"
                size_hint_x: None
                width: dp(80)
                font_size: sp(14)
                background_normal: ""
                background_color: 0, 0, 0, 0
                color: 0.914, 0.271, 0.376, 1
                on_release: root.manager.current = "home"
            Label:
                text: "Find Similar"
                font_size: sp(17)
                bold: True
        BoxLayout:
            size_hint_y: None
            height: dp(54)
            padding: dp(10), dp(4)
            spacing: dp(8)
            TextInput:
                id: similar_input
                hint_text: "Enter a movie or show title..."
                multiline: False
                font_size: sp(14)
                background_color: 0.102, 0.102, 0.180, 1
                foreground_color: 0.933, 0.933, 1.0, 1
                cursor_color: 0.914, 0.271, 0.376, 1
                hint_text_color: 0.4, 0.4, 0.55, 1
                padding: dp(12)
                on_text_validate: root.find()
            Button:
                text: "Find"
                size_hint_x: None
                width: dp(70)
                font_size: sp(15)
                bold: True
                background_normal: ""
                background_color: 0.914, 0.271, 0.376, 1
                on_release: root.find()
        ScrollView:
            do_scroll_x: False
            bar_width: dp(2)
            BoxLayout:
                id: similar_results
                orientation: "vertical"
                size_hint_y: None
                height: self.minimum_height
                padding: dp(10), dp(4)
                spacing: dp(8)
'''

Builder.load_string(KV)


# ═══════════════════════════════════════════════════════
#  UI HELPERS
# ═══════════════════════════════════════════════════════

def make_movie_card(rec):
    m = rec['movie']
    tag = '  [TV Series]' if m['type'] == 'series' else ''
    vibes = '  |  '.join(
        VIBES[v]['name']
        for v in rec.get('matched_vibes', m.get('vibes', []))[:2]
        if v in VIBES
    )
    desc = m['desc']
    if len(desc) > 110:
        desc = desc[:107] + '...'

    strength = rec.get('match_strength', '')
    if 'Perfect' in strength:
        sc = '00e5ff'
    elif 'Strong' in strength:
        sc = 'ff6b35'
    elif 'Good' in strength:
        sc = 'ffd700'
    else:
        sc = 'a855f7'

    rating = m.get('vote_average', 0)
    rating_str = f"  ★{rating:.1f}" if rating else ""

    text = (
        f"[b]{m['title']}[/b]  ({m['year']}){tag}{rating_str}\n"
        f"[color={sc}]{strength}[/color]\n"
        f"[color=8888aa]{desc}[/color]\n"
        f"[color=e94560]{vibes}[/color]"
    )

    btn = Button(
        text=text, markup=True,
        size_hint_y=None, height=dp(135),
        font_size=sp(13), halign='left', valign='top',
        background_normal='',
        background_color=(0.102, 0.102, 0.180, 1),
        padding=[dp(14), dp(10)],
        color=(0.933, 0.933, 1.0, 1),
    )
    btn.bind(size=lambda w, s: setattr(
        w, 'text_size', (s[0] - dp(28), None)
    ))
    return btn


def make_search_card(m):
    vibes = '  |  '.join(
        VIBES[v]['name'] for v in m.get('vibes', [])[:2] if v in VIBES
    )
    tag = '  [TV]' if m['type'] == 'series' else ''
    desc = m.get('desc', '')
    if len(desc) > 80:
        desc = desc[:77] + '...'

    text = (
        f"[b]{m['title']}[/b]  ({m.get('year', '')}){tag}\n"
        f"[color=8888aa]{desc}[/color]\n"
        f"[color=e94560]{vibes}[/color]"
    )
    btn = Button(
        text=text, markup=True,
        size_hint_y=None, height=dp(105),
        font_size=sp(13), halign='left', valign='top',
        background_normal='',
        background_color=(0.102, 0.102, 0.180, 1),
        padding=[dp(14), dp(10)],
        color=(0.933, 0.933, 1.0, 1),
    )
    btn.bind(size=lambda w, s: setattr(
        w, 'text_size', (s[0] - dp(28), None)
    ))
    return btn


def make_vibe_badge(vid, score=None):
    v = VIBES.get(vid)
    if not v:
        return Widget(size_hint_y=None, height=0)
    pct = f'  ({int(score * 100)}% match)' if score is not None else ''
    text = (
        f"[b]{v['emoji']}  {v['name']}[/b]{pct}\n"
        f"[color=8888aa]{v['tagline']}[/color]"
    )
    lbl = Label(
        text=text, markup=True,
        size_hint_y=None, height=dp(48),
        font_size=sp(13), halign='center',
        color=(0.933, 0.933, 1.0, 1),
    )
    lbl.bind(size=lambda w, s: setattr(
        w, 'text_size', (s[0] - dp(20), None)
    ))
    return lbl


def add_header(c, text):
    lbl = Label(
        text=f"[b]{text}[/b]", markup=True,
        size_hint_y=None, height=dp(36),
        font_size=sp(16),
        color=(0.914, 0.271, 0.376, 1), halign='left',
    )
    lbl.bind(size=lambda w, s: setattr(w, 'text_size', (s[0], None)))
    c.add_widget(lbl)


def add_spacer(c, h=8):
    c.add_widget(Widget(size_hint_y=None, height=dp(h)))


def add_info(c, text, color=(0.6, 0.6, 0.75, 1)):
    lbl = Label(
        text=text, size_hint_y=None, height=dp(36),
        font_size=sp(14), color=color, halign='center',
    )
    c.add_widget(lbl)


# ═══════════════════════════════════════════════════════
#  SCREENS
# ═══════════════════════════════════════════════════════

class HomeScreen(Screen):
    def on_enter(self):
        self.ids.db_info_label.text = DB_INFO

    def go_surprise(self):
        vid, recs = data_source.random_vibe(n=8)
        detail = self.manager.get_screen('vibe_detail')
        detail.source = 'home'
        detail.load_vibe(vid, recs)
        self.manager.current = 'vibe_detail'


class MoodScreen(Screen):
    def analyze(self):
        text = self.ids.mood_input.text.strip()
        if not text:
            return
        c = self.ids.mood_results
        c.clear_widgets()

        vibes = vibe_matcher.match(text, top_k=5)

        add_header(c, "Your Vibe DNA")
        for vid, score in vibes[:3]:
            c.add_widget(make_vibe_badge(vid, score))
        add_spacer(c, 12)

        recs = data_source.recommend(vibes, n=15)

        if recs:
            add_header(c, f"Recommendations ({len(recs)})")
            for rec in recs:
                c.add_widget(make_movie_card(rec))
        else:
            add_info(c, "No matches found. Try different words!",
                     (0.914, 0.271, 0.376, 1))


class BrowseScreen(Screen):
    _built = False

    def on_enter(self):
        if self._built:
            return
        c = self.ids.vibe_list
        for vid in VIBES:
            v = VIBES[vid]
            btn = Button(
                text=f"  {v['emoji']}  {v['name']}\n  {v['tagline']}",
                size_hint_y=None, height=dp(74),
                font_size=sp(14), halign='left', valign='center',
                background_normal='',
                background_color=(0.102, 0.102, 0.180, 1),
                color=(0.933, 0.933, 1.0, 1),
                padding=[dp(16), dp(8)],
            )
            btn.bind(size=lambda w, s: setattr(
                w, 'text_size', (s[0] - dp(32), None)
            ))
            btn.bind(on_release=partial(self._tap, vid))
            c.add_widget(btn)
        self._built = True

    def _tap(self, vid, *a):
        d = self.manager.get_screen('vibe_detail')
        d.source = 'browse'
        d.load_vibe(vid)
        self.manager.current = 'vibe_detail'


class VibeDetailScreen(Screen):
    source = StringProperty('browse')

    def go_back(self):
        self.manager.current = self.source

    def load_vibe(self, vibe_id, recs=None):
        v = VIBES.get(vibe_id)
        if not v:
            return

        self.ids.vibe_title_label.text = f"{v['emoji']}  {v['name']}"
        c = self.ids.vibe_content
        c.clear_widgets()

        dl = Label(
            text=v['description'],
            size_hint_y=None, font_size=sp(13),
            color=(0.65, 0.65, 0.78, 1),
            halign='left', valign='top',
        )
        dl.bind(size=lambda w, s: setattr(
            w, 'text_size', (s[0] - dp(10), None)
        ))
        dl.bind(texture_size=lambda w, ts: setattr(
            w, 'height', max(ts[1] + dp(10), dp(40))
        ))
        c.add_widget(dl)

        kw = '  '.join(v['mood_keywords'][:10])
        kl = Label(
            text=f"[color=e94560]{kw}[/color]", markup=True,
            size_hint_y=None, height=dp(35),
            font_size=sp(11), halign='left',
        )
        kl.bind(size=lambda w, s: setattr(
            w, 'text_size', (s[0], None)
        ))
        c.add_widget(kl)

        add_spacer(c, 10)

        if recs is None:
            recs = data_source.recommend([(vibe_id, 1.0)], n=15)

        add_header(c, f"Movies & Shows ({len(recs)})")
        for rec in recs:
            c.add_widget(make_movie_card(rec))


class QuizScreen(Screen):
    def on_enter(self):
        self.qi = 0
        self.answers = []
        self._show_q()

    def _show_q(self):
        c = self.ids.quiz_content
        c.clear_widgets()

        if self.qi >= len(QUIZ_QUESTIONS):
            self._results()
            return

        q = QUIZ_QUESTIONS[self.qi]
        total = len(QUIZ_QUESTIONS)
        pct = int(self.qi / total * 100)

        c.add_widget(Label(
            text=(f"[color=8888aa]Question {self.qi + 1} of {total}"
                  f"[/color]  [color=e94560]{pct}%[/color]"),
            markup=True, size_hint_y=None, height=dp(28),
            font_size=sp(12),
        ))

        add_spacer(c, 4)

        ql = Label(
            text=q['question'],
            size_hint_y=None, font_size=sp(18), bold=True,
            color=(0.933, 0.933, 1.0, 1),
            halign='center', valign='center',
        )
        ql.bind(size=lambda w, s: setattr(
            w, 'text_size', (s[0] - dp(20), None)
        ))
        ql.bind(texture_size=lambda w, ts: setattr(
            w, 'height', max(ts[1] + dp(10), dp(50))
        ))
        c.add_widget(ql)

        add_spacer(c, 10)

        for i, (text, _) in enumerate(q['options']):
            btn = Button(
                text=text, size_hint_y=None, height=dp(58),
                font_size=sp(13), halign='left', valign='center',
                background_normal='',
                background_color=(0.102, 0.102, 0.180, 1),
                color=(0.933, 0.933, 1.0, 1),
                padding=[dp(16), dp(8)],
            )
            btn.bind(size=lambda w, s: setattr(
                w, 'text_size', (s[0] - dp(32), None)
            ))
            btn.bind(on_release=partial(self._ans, i))
            c.add_widget(btn)

    def _ans(self, idx, *a):
        self.answers.append(idx)
        self.qi += 1
        self._show_q()

    def _results(self):
        c = self.ids.quiz_content
        c.clear_widgets()

        vs = vibe_matcher.process_quiz(self.answers)
        if not vs:
            add_info(c, "Try again!", (0.914, 0.271, 0.376, 1))
            return

        add_header(c, "Your Vibe DNA")
        for vid, score in vs[:3]:
            c.add_widget(make_vibe_badge(vid, score))
        add_spacer(c, 14)

        recs = data_source.recommend(vs[:5], n=15)
        add_header(c, f"Recommendations ({len(recs)})")
        for rec in recs:
            c.add_widget(make_movie_card(rec))

        add_spacer(c, 14)
        rb = Button(
            text="Retake Quiz",
            size_hint=(0.5, None), height=dp(46),
            pos_hint={'center_x': 0.5},
            font_size=sp(14), bold=True,
            background_normal='',
            background_color=(0.322, 0.208, 0.510, 1),
        )
        rb.bind(on_release=lambda *x: self._retake())
        c.add_widget(rb)

    def _retake(self):
        self.qi = 0
        self.answers = []
        self._show_q()


class SearchScreen(Screen):
    def do_search(self):
        query = self.ids.search_input.text.strip()
        if not query:
            return
        c = self.ids.search_results
        c.clear_widgets()

        results = data_source.search(query)
        if not results:
            add_info(c, f"No results for '{query}'",
                     (0.914, 0.271, 0.376, 1))
            return

        showing = results[:20]
        add_header(c, f"Results ({len(showing)})")
        for m in showing:
            c.add_widget(make_search_card(m))


class SimilarScreen(Screen):
    def find(self):
        title = self.ids.similar_input.text.strip()
        if not title:
            return
        c = self.ids.similar_results
        c.clear_widgets()

        target, recs = data_source.find_similar(title, n=12)
        if target is None:
            add_info(c, f"'{title}' not found.\nTry a different title.",
                     (0.914, 0.271, 0.376, 1))
            return

        vibes_str = ', '.join(
            VIBES[v]['name'] for v in target.get('vibes', [])[:3]
            if v in VIBES
        )
        sl = Label(
            text=(f"[b]Similar to: {target['title']}[/b]"
                  f"  ({target.get('year', '')})\n"
                  f"[color=8888aa]Vibes: {vibes_str}[/color]"),
            markup=True, size_hint_y=None, height=dp(55),
            font_size=sp(14),
            color=(0.933, 0.933, 1.0, 1), halign='center',
        )
        sl.bind(size=lambda w, s: setattr(
            w, 'text_size', (s[0], None)
        ))
        c.add_widget(sl)
        add_spacer(c, 10)

        if recs:
            add_header(c, f"Similar Titles ({len(recs)})")
            for rec in recs:
                c.add_widget(make_movie_card(rec))
        else:
            add_info(c, "No similar titles found.")


# ═══════════════════════════════════════════════════════
#  APP
# ═══════════════════════════════════════════════════════

class VibematchApp(App):
    def build(self):
        self.title = 'VibeMatch'
        Window.bind(on_keyboard=self._back)
        sm = ScreenManager(transition=SlideTransition(duration=0.2))
        sm.add_widget(HomeScreen(name='home'))
        sm.add_widget(MoodScreen(name='mood'))
        sm.add_widget(BrowseScreen(name='browse'))
        sm.add_widget(VibeDetailScreen(name='vibe_detail'))
        sm.add_widget(QuizScreen(name='quiz'))
        sm.add_widget(SearchScreen(name='search'))
        sm.add_widget(SimilarScreen(name='similar'))
        return sm

    def _back(self, window, key, *a):
        if key == 27:
            sm = self.root
            if sm.current == 'vibe_detail':
                scr = sm.get_screen('vibe_detail')
                sm.current = scr.source
                return True
            elif sm.current != 'home':
                sm.current = 'home'
                return True
        return False


if __name__ == '__main__':
    VibematchApp().run()