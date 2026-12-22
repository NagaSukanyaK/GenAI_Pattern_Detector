import hashlib
import re
import sqlite3
from contextlib import closing
from datetime import datetime
from pathlib import Path

DB_PATH = Path(__file__).with_name("history.db")


def _run(sql, params=()):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        conn.row_factory = sqlite3.Row
        with conn:  # commits on success
            cur = conn.execute(sql, params)
            return cur.fetchall(), cur.lastrowid


def _hash(code):
    return hashlib.sha256(code.strip().encode("utf-8")).hexdigest()


def init_db():
    _run("""CREATE TABLE IF NOT EXISTS analysis_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        created_at TEXT NOT NULL,
        code TEXT NOT NULL,
        code_hash TEXT NOT NULL,
        pattern TEXT,
        confidence TEXT,
        explanation TEXT)""")
    # Evaluation and recommendation results, linked to the code itself
    _run("""CREATE TABLE IF NOT EXISTS code_results (
        code_hash TEXT NOT NULL,
        kind TEXT NOT NULL,
        result TEXT NOT NULL,
        PRIMARY KEY (code_hash, kind))""")


def parse_detection(text):
    """Split Gemini's 'Pattern: / Confidence: / Reason:' reply into fields."""
    clean = text.replace("**", "")

    def grab(label, rest=r"([^\n]*)"):
        m = re.search(rf"^[ \t#\-*]*{label}[ \t]*:\s*{rest}", clean, re.I | re.M)
        return m.group(1).strip() if m else ""

    return (grab("Pattern") or "Unknown",
            grab("Confidence") or "Not given",
            grab("Reason", r"([\s\S]*)") or clean.strip())


def save_analysis(code, result_text):
    pattern, confidence, explanation = parse_detection(result_text)
    _, new_id = _run(
        "INSERT INTO analysis_history "
        "(created_at, code, code_hash, pattern, confidence, explanation) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), code, _hash(code),
         pattern, confidence, explanation))
    return new_id


def save_code_result(code, kind, result):
    """kind is 'evaluation' or 'recommendation'."""
    _run("INSERT OR REPLACE INTO code_results VALUES (?, ?, ?)",
         (_hash(code), kind, result))


def get_analysis(analysis_id):
    rows, _ = _run("SELECT * FROM analysis_history WHERE id = ?", (analysis_id,))
    if not rows:
        return None
    record = dict(rows[0])
    extras, _ = _run("SELECT kind, result FROM code_results WHERE code_hash = ?",
                     (record["code_hash"],))
    record.update({row["kind"]: row["result"] for row in extras})
    return record


def find_by_code(code):
    rows, _ = _run("SELECT id FROM analysis_history WHERE code_hash = ? "
                   "ORDER BY id DESC LIMIT 1", (_hash(code),))
    return get_analysis(rows[0]["id"]) if rows else None


def list_analyses():
    rows, _ = _run("SELECT id, created_at, pattern FROM analysis_history ORDER BY id DESC")
    return [dict(r) for r in rows]


def delete_analysis(analysis_id):
    _run("DELETE FROM analysis_history WHERE id = ?", (analysis_id,))
    _run("DELETE FROM code_results WHERE code_hash NOT IN "
         "(SELECT code_hash FROM analysis_history)")