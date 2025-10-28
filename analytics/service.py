import sqlite3
import threading
import time
from typing import Dict, Any

from config import Config


class AnalyticsService:
    """SQLite-backed request analytics.

    Uses a single connection per thread. Tables are created on initialization.
    """

    def __init__(self, db_path: str) -> None:
        self._db_path = db_path
        self._lock = threading.Lock()
        self._start_time = time.time()
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self._db_path, check_same_thread=False)

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS requests (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ts REAL NOT NULL,
                    method TEXT NOT NULL,
                    path TEXT NOT NULL,
                    status INTEGER NOT NULL,
                    duration_ms REAL NOT NULL
                )
                """
            )
            conn.commit()

    def record(self, endpoint: str, status_code: int, duration_ms: float) -> None:
        method, path = endpoint.split(" ", 1)
        with self._lock, self._connect() as conn:
            conn.execute(
                "INSERT INTO requests (ts, method, path, status, duration_ms) VALUES (?, ?, ?, ?, ?)",
                (time.time(), method, path, int(status_code), float(duration_ms)),
            )
            conn.commit()

    def summary(self) -> Dict[str, Any]:
        uptime_s = time.time() - self._start_time
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute("SELECT COUNT(*), SUM(duration_ms), SUM(CASE WHEN status >= 400 THEN 1 ELSE 0 END) FROM requests")
            row = cur.fetchone() or (0, 0.0, 0)
            total, total_ms, total_errors = row[0] or 0, row[1] or 0.0, row[2] or 0
        avg_ms = (total_ms / total) if total > 0 else 0.0
        error_rate = (total_errors / total) if total > 0 else 0.0
        return {
            "uptime_seconds": round(uptime_s, 2),
            "total_requests": int(total),
            "total_errors": int(total_errors),
            "avg_processing_time_ms": round(avg_ms, 2),
            "error_rate": round(error_rate, 4),
        }

    def endpoints(self) -> Dict[str, Any]:
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                """
                SELECT method || ' ' || path AS endpoint,
                       COUNT(*) AS count,
                       SUM(CASE WHEN status >= 400 THEN 1 ELSE 0 END) AS errors,
                       AVG(duration_ms) AS avg_ms,
                       MAX(ts) AS last_ts,
                       (
                         SELECT status FROM requests r2
                         WHERE r2.method = r.method AND r2.path = r.path
                         ORDER BY r2.ts DESC LIMIT 1
                       ) AS last_status
                FROM requests r
                GROUP BY endpoint
                ORDER BY count DESC
                """
            )
            results = {}
            for endpoint, count, errors, avg_ms, last_ts, last_status in cur.fetchall() or []:
                results[endpoint] = {
                    "count": int(count or 0),
                    "errors": int(errors or 0),
                    "avg_ms": float(avg_ms or 0.0),
                    "last_status": int(last_status or 0) if last_status is not None else None,
                    "last_ts": float(last_ts or 0.0) if last_ts is not None else None,
                }
            return results


# Singleton instance for simple apps
analytics_service = AnalyticsService(Config.ANALYTICS_DB_PATH)


