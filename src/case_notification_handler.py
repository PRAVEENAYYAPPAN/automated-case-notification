"""
Case Notification Handler
Apex-equivalent logic for Python testing/simulation purposes.
Author: Praveena Ayyappan
"""

import json
import smtplib
from email.message import EmailMessage
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import Optional, List


@dataclass
class Case:
    id: str
    subject: str
    status: str
    priority: str
    owner_email: str
    requester_email: str
    created_date: datetime = field(default_factory=datetime.now)
    resolved_date: Optional[datetime] = None
    sla_breach_date: Optional[datetime] = None

    def time_open(self) -> timedelta:
        return datetime.now() - self.created_date

    def is_sla_breached(self) -> bool:
        if self.sla_breach_date:
            return datetime.now() > self.sla_breach_date
        return False


class CaseNotificationHandler:
    """
    Handles rule-based notifications for case lifecycle events.
    Mirrors the Apex CaseNotificationHandler trigger logic.
    """

    SLA_HOURS = {
        "Critical": 4,
        "High":     24,
        "Medium":   72,
        "Low":      168,
    }

    VALID_TRANSITIONS = {
        "New":        ["In Progress", "Cancelled"],
        "In Progress":["Pending", "Resolved", "Escalated", "Cancelled"],
        "Pending":    ["In Progress", "Resolved"],
        "Escalated":  ["In Progress", "Resolved"],
        "Resolved":   ["Closed", "Reopened"],
        "Reopened":   ["In Progress"],
        "Closed":     [],
        "Cancelled":  [],
    }

    def __init__(self, smtp_host: str = "localhost", smtp_port: int = 587):
        self.smtp_host = smtp_host
        self.smtp_port = smtp_port
        self.notifications_sent: List[dict] = []   # audit log

    # ─── Public Interface ─────────────────────────────────────────────────────

    def on_case_created(self, case: Case) -> None:
        """Fires when a new case is inserted."""
        case.sla_breach_date = datetime.now() + timedelta(
            hours=self.SLA_HOURS.get(case.priority, 72)
        )
        self._send_notification(
            to=case.requester_email,
            subject=f"[Case #{case.id}] Submitted: {case.subject}",
            body=self._build_creation_body(case)
        )
        self._log("CREATED", case)

    def on_status_changed(self, case: Case, old_status: str) -> None:
        """Fires when case status changes."""
        if not self._is_valid_transition(old_status, case.status):
            raise ValueError(
                f"Invalid transition: {old_status} → {case.status}"
            )

        self._send_notification(
            to=case.owner_email,
            subject=f"[Case #{case.id}] Status Updated → {case.status}",
            body=self._build_status_body(case, old_status)
        )

        if case.status == "Resolved":
            case.resolved_date = datetime.now()
            self._send_notification(
                to=case.requester_email,
                subject=f"[Case #{case.id}] Resolved ✅",
                body=self._build_resolution_body(case)
            )

        self._log("STATUS_CHANGED", case, extra={"from": old_status})

    def check_sla_breaches(self, cases: List[Case]) -> List[Case]:
        """Identifies cases approaching or past SLA breach."""
        breached = []
        for c in cases:
            if c.status not in ("Closed", "Resolved", "Cancelled") and c.is_sla_breached():
                breached.append(c)
                self._send_notification(
                    to=c.owner_email,
                    subject=f"🚨 SLA Breach Alert — Case #{c.id}",
                    body=self._build_sla_body(c)
                )
        return breached

    # ─── Private Helpers ──────────────────────────────────────────────────────

    def _send_notification(self, to: str, subject: str, body: str) -> None:
        """Sends an email notification (simulated here; use real SMTP in prod)."""
        record = {
            "to": to, "subject": subject,
            "timestamp": datetime.now().isoformat()
        }
        self.notifications_sent.append(record)
        print(f"[EMAIL] To: {to} | Subject: {subject}")

    def _is_valid_transition(self, from_status: str, to_status: str) -> bool:
        return to_status in self.VALID_TRANSITIONS.get(from_status, [])

    def _log(self, event: str, case: Case, extra: dict = None) -> None:
        log = {"event": event, "case_id": case.id,
               "status": case.status, "timestamp": datetime.now().isoformat()}
        if extra:
            log.update(extra)
        print(f"[LOG] {json.dumps(log)}")

    def _build_creation_body(self, case: Case) -> str:
        return (
            f"Dear Customer,\n\n"
            f"Your case has been received:\n"
            f"  ID       : {case.id}\n"
            f"  Subject  : {case.subject}\n"
            f"  Priority : {case.priority}\n"
            f"  SLA Due  : {case.sla_breach_date.strftime('%Y-%m-%d %H:%M')}\n\n"
            f"We will update you as soon as possible.\n\nBest regards,\nSupport Team"
        )

    def _build_status_body(self, case: Case, old_status: str) -> str:
        return (
            f"Status Update:\n"
            f"  Case     : {case.id} — {case.subject}\n"
            f"  From     : {old_status}\n"
            f"  To       : {case.status}\n"
            f"  Time     : {datetime.now().strftime('%Y-%m-%d %H:%M')}"
        )

    def _build_resolution_body(self, case: Case) -> str:
        time_open = case.time_open()
        return (
            f"Your case #{case.id} has been resolved.\n"
            f"  Subject      : {case.subject}\n"
            f"  Time to Resolve: {str(time_open).split('.')[0]}\n\n"
            f"If you are not satisfied, please reply to reopen."
        )

    def _build_sla_body(self, case: Case) -> str:
        return (
            f"⚠️ SLA BREACH ALERT\n"
            f"  Case    : {case.id} — {case.subject}\n"
            f"  Status  : {case.status}\n"
            f"  SLA Due : {case.sla_breach_date.strftime('%Y-%m-%d %H:%M')}\n\n"
            f"Please action this case immediately."
        )


# ─── Demo ────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    handler = CaseNotificationHandler()

    c = Case(
        id="CASE-001",
        subject="Cannot access Salesforce",
        status="New",
        priority="High",
        owner_email="agent@example.com",
        requester_email="user@example.com"
    )

    handler.on_case_created(c)
    c.status = "In Progress"
    handler.on_status_changed(c, old_status="New")
    c.status = "Resolved"
    handler.on_status_changed(c, old_status="In Progress")
