from __future__ import annotations

import json
import sqlite3
from collections import Counter
from collections.abc import Iterator
from contextlib import contextmanager
from datetime import UTC, datetime
from pathlib import Path
from threading import RLock
from typing import Any
from uuid import uuid4

from app.schemas import DashboardStatistics, VerificationReport


class Database:
    def __init__(self, path: Path):
        self.path = path
        self._write_lock = RLock()

    @contextmanager
    def connect(self) -> Iterator[sqlite3.Connection]:
        connection = sqlite3.connect(self.path, timeout=10, check_same_thread=False)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        try:
            yield connection
        finally:
            connection.close()

    def initialize(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self._write_lock, self.connect() as connection:
            connection.executescript(
                """
                PRAGMA journal_mode = WAL;
                CREATE TABLE IF NOT EXISTS users (
                    id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE COLLATE NOCASE,
                    password_hash TEXT NOT NULL,
                    created_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS analyses (
                    id TEXT PRIMARY KEY,
                    status TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    input_json TEXT NOT NULL,
                    report_json TEXT,
                    error TEXT,
                    user_id TEXT,
                    FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE SET NULL
                );
                CREATE INDEX IF NOT EXISTS idx_analyses_created_at
                    ON analyses(created_at DESC);
                CREATE INDEX IF NOT EXISTS idx_analyses_user_id
                    ON analyses(user_id);
                """
            )
            connection.commit()

    def create_analysis(
        self, payload: dict[str, Any], user_id: str | None = None
    ) -> str:
        analysis_id = str(uuid4())
        now = datetime.now(UTC).isoformat()
        with self._write_lock, self.connect() as connection:
            connection.execute(
                """
                INSERT INTO analyses(id, status, created_at, updated_at, input_json, user_id)
                VALUES (?, 'pending', ?, ?, ?, ?)
                """,
                (analysis_id, now, now, json.dumps(payload), user_id),
            )
            connection.commit()
        return analysis_id

    def set_processing(self, analysis_id: str) -> None:
        self._set_status(analysis_id, "processing")

    def fail_analysis(self, analysis_id: str, error: str) -> None:
        self._set_status(analysis_id, "failed", error=error[:500])

    def complete_analysis(self, analysis_id: str, report: VerificationReport) -> None:
        now = datetime.now(UTC).isoformat()
        serialized = report.model_dump_json(by_alias=True)
        with self._write_lock, self.connect() as connection:
            connection.execute(
                """
                UPDATE analyses
                SET status = 'completed', updated_at = ?, report_json = ?, error = NULL
                WHERE id = ?
                """,
                (now, serialized, analysis_id),
            )
            connection.commit()

    def _set_status(
        self, analysis_id: str, status: str, error: str | None = None
    ) -> None:
        now = datetime.now(UTC).isoformat()
        with self._write_lock, self.connect() as connection:
            connection.execute(
                "UPDATE analyses SET status = ?, updated_at = ?, error = ? WHERE id = ?",
                (status, now, error, analysis_id),
            )
            connection.commit()

    def get_analysis(self, analysis_id: str) -> dict[str, Any] | None:
        with self.connect() as connection:
            row = connection.execute(
                "SELECT * FROM analyses WHERE id = ?", (analysis_id,)
            ).fetchone()
        if row is None:
            return None
        result = dict(row)
        result["input"] = json.loads(result.pop("input_json"))
        result["report"] = (
            VerificationReport.model_validate_json(result.pop("report_json"))
            if result.get("report_json")
            else None
        )
        return result

    def recent_reports(
        self, limit: int = 20, user_id: str | None = None
    ) -> list[VerificationReport]:
        if user_id is None:
            return []
        with self.connect() as connection:
            rows = connection.execute(
                """
                SELECT report_json FROM analyses
                WHERE status = 'completed' AND report_json IS NOT NULL AND user_id = ?
                ORDER BY created_at DESC LIMIT ?
                """,
                (user_id, limit),
            ).fetchall()
        return [
            VerificationReport.model_validate_json(row["report_json"]) for row in rows
        ]

    def all_reports(self, limit: int = 10_000) -> list[VerificationReport]:
        with self.connect() as connection:
            rows = connection.execute(
                """
                SELECT report_json FROM analyses
                WHERE status = 'completed' AND report_json IS NOT NULL
                ORDER BY created_at DESC LIMIT ?
                """,
                (limit,),
            ).fetchall()
        return [
            VerificationReport.model_validate_json(row["report_json"]) for row in rows
        ]

    def dashboard_statistics(self) -> DashboardStatistics:
        reports = self.all_reports()
        claims = [claim for report in reports for claim in report.claims]
        supported = sum(claim.verdict == "Supported" for claim in claims)
        contradicted = sum(claim.verdict == "Contradicted" for claim in claims)
        uncertain = len(claims) - supported - contradicted
        average = (
            round(sum(report.credibility.score for report in reports) / len(reports))
            if reports
            else 0
        )

        credibility_buckets = Counter(
            self._credibility_bucket(report.credibility.score) for report in reports
        )
        topics = Counter(report.article.topic or "Uncategorized" for report in reports)
        return DashboardStatistics(
            total_analyses=len(reports),
            supported_claims=supported,
            contradicted_claims=contradicted,
            uncertain_claims=uncertain,
            average_credibility=average,
            credibility_distribution=[
                {"name": name, "value": credibility_buckets[name]}
                for name in [
                    "Highly supported",
                    "Mostly supported",
                    "Mixed",
                    "Poorly supported",
                    "Contradicted",
                ]
            ],
            topic_distribution=[
                {"name": name, "value": value} for name, value in topics.most_common(8)
            ],
        )

    @staticmethod
    def _credibility_bucket(score: int) -> str:
        if score >= 85:
            return "Highly supported"
        if score >= 70:
            return "Mostly supported"
        if score >= 50:
            return "Mixed"
        if score >= 30:
            return "Poorly supported"
        return "Contradicted"

    def create_user(self, name: str, email: str, password_hash: str) -> dict[str, str]:
        user = {
            "id": str(uuid4()),
            "name": name,
            "email": email.lower(),
            "created_at": datetime.now(UTC).isoformat(),
        }
        with self._write_lock, self.connect() as connection:
            connection.execute(
                """
                INSERT INTO users(id, name, email, password_hash, created_at)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    user["id"],
                    user["name"],
                    user["email"],
                    password_hash,
                    user["created_at"],
                ),
            )
            connection.commit()
        return user

    def get_user_by_email(self, email: str) -> dict[str, str] | None:
        with self.connect() as connection:
            row = connection.execute(
                "SELECT * FROM users WHERE email = ? COLLATE NOCASE", (email,)
            ).fetchone()
        return dict(row) if row else None

    def get_user(self, user_id: str) -> dict[str, str] | None:
        with self.connect() as connection:
            row = connection.execute(
                "SELECT * FROM users WHERE id = ?", (user_id,)
            ).fetchone()
        return dict(row) if row else None
