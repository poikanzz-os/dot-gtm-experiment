#!/usr/bin/env python3
"""Check a saved Dot sourcing run. Verify source truth separately."""
import argparse
from collections import Counter
import csv
from datetime import date
from ipaddress import ip_address
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

ACCOUNT_FIELDS = (
    "account_id,campaign_id,company,domain,buying_unit,buyer_role,route,route_status,"
    "route_evidence_id,route_basis,signal_type,signal_fact,event_date,signal_status,"
    "checked_date,fit_evidence_id,signal_evidence_id,owner_evidence_id,"
    "supporting_evidence_id,fit_score,intent_score,owner_score,corroboration_score,"
    "total_score,confidence,angle,caveat"
).split(",")
EVIDENCE_FIELDS = (
    "evidence_id,account_id,kind,source_title,url,event_date,checked_date,observation"
).split(",")
KINDS = {"fit", "trigger", "owner", "route", "supporting"}
INTENT = {"active_investment": "3", "direct_demand": "4"}
LIMITS = {"fit_score": 3, "intent_score": 4, "owner_score": 2, "corroboration_score": 1}
HOSTNAME = re.compile(
    r"(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z][a-z0-9-]*",
    re.IGNORECASE,
)


def rows(path, fields):
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle, strict=True)
        if next(reader, None) != fields:
            raise ValueError(f"{path}: header differs from the run contract")
        result = []
        for record in reader:
            line = reader.line_num
            if len(record) != len(fields) or any("\n" in cell or "\r" in cell for cell in record):
                raise ValueError(f"{path}:{line}: wrong field count or embedded newline")
            result.append(dict(zip(fields, record)))
        return result


def is_date(value):
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def public_url(value):
    if any(char.isspace() or ord(char) < 32 or ord(char) == 127 for char in value) or "\\" in value:
        return False
    try:
        url = urlsplit(value)
        host = (url.hostname or "").rstrip(".")
        if url.scheme not in {"http", "https"} or url.username is not None or url.port == 0:
            return False
    except ValueError:
        return False
    try:
        address = ip_address(host)
    except ValueError:
        # .example is reserved for the documented offline fixture.
        return bool(HOSTNAME.fullmatch(host)) and not host.endswith(
            (".local", ".internal", ".localhost", ".test", ".invalid")
        )
    return address.is_global and not address.is_multicast


def canonical_domain(value):
    host = value.lower().rstrip(".")
    return host[4:] if host.startswith("www.") else host


def source_key(value):
    parts = urlsplit(value)
    return canonical_domain(parts.hostname), parts.path.rstrip("/"), parts.query


def index_unique(records, field, errors):
    output = {}
    for record in records:
        key = record[field].strip().casefold()
        if field == "domain":
            key = canonical_domain(key)
        elif field == "buying_unit":
            key = " ".join(key.split())
        if not key or key in output:
            errors.append(f"{record.get('account_id', '')}: blank or duplicate {field} {key!r}")
        output[key] = record
    return output


def evidence_index(records, accounts, errors):
    index = index_unique(records, "evidence_id", errors)
    for row in records:
        reference = row["evidence_id"]
        if not re.fullmatch(r"E[0-9]{3,}", reference):
            errors.append(f"{reference}: invalid evidence ID")
        if row["account_id"].casefold() not in accounts:
            errors.append(f"{reference}: account is missing")
        if row["kind"] not in KINDS:
            errors.append(f"{reference}: invalid evidence kind {row['kind']!r}")
        if not public_url(row["url"]):
            errors.append(f"{reference}: url must be a public HTTP(S) source")
        if not row["source_title"].strip() or not row["observation"].strip():
            errors.append(f"{reference}: missing title or observation")
        checked, event = row["checked_date"], row["event_date"]
        if not is_date(checked) or (event and (not is_date(event) or event > checked)):
            errors.append(f"{reference}: invalid event/check dates")
    return index


def validate_row(row, evidence, errors):
    account = row["account_id"]

    def fail(message):
        errors.append(f"{account}: {message}")

    def reference(field, kind):
        item = evidence.get(row[field].casefold())
        if not item or item["kind"] != kind or item["account_id"] != account:
            fail(f"{field} must reference this account's {kind} evidence")
            return None
        return item

    if not re.fullmatch(r"A[0-9]{3,}", account) or row["campaign_id"] != "DOT-01":
        fail("invalid account or campaign ID")
    if not public_url(f"https://{row['domain']}") or not re.fullmatch(
        r"[A-Za-z0-9.-]+", row["domain"]
    ):
        fail("invalid account domain")
    for field in ("company", "buying_unit", "buyer_role", "route_basis", "signal_fact", "angle", "caveat"):
        if not row[field].strip():
            fail(f"{field} is required")
    if row["route"] not in {"linkedin", "email"}:
        fail("invalid route")
    route = None
    if row["route_status"] == "public_verified":
        route = reference("route_evidence_id", "route")
    elif row["route_status"] != "private_checked" or row["route_evidence_id"]:
        fail("private_checked needs a blank route evidence ID; public_verified needs a route URL")

    fit = reference("fit_evidence_id", "fit")
    trigger = reference("signal_evidence_id", "trigger")
    owner_evidence = reference("owner_evidence_id", "owner")

    checked, event = row["checked_date"], row["event_date"]
    if not is_date(checked) or (event and (not is_date(event) or event > checked)):
        fail("invalid event/check dates")
    if row["signal_status"] not in {"dated", "verified_current"} or (
        row["signal_status"] == "dated" and not event
    ):
        fail("invalid timing status or missing dated event")
    if trigger and (trigger["event_date"], trigger["checked_date"]) != (event, checked):
        fail("event or check date differs from trigger evidence")
    if INTENT.get(row["signal_type"]) != row["intent_score"]:
        fail("signal type and intent score must agree")

    scores = []
    for field, maximum in LIMITS.items():
        value = row[field]
        if value not in {str(score) for score in range(maximum + 1)}:
            fail(f"{field} must be an integer from 0 to {maximum}")
            return None
        scores.append(int(value))
    fit_score, intent, owner, corroboration = scores
    if corroboration:
        supporting = reference("supporting_evidence_id", "supporting")
        baseline = {
            source_key(item["url"])
            for item in (fit, trigger, owner_evidence, route)
            if item and public_url(item["url"])
        }
        if supporting and public_url(supporting["url"]) and source_key(supporting["url"]) in baseline:
            fail("supporting evidence must be independent of the baseline sources")
    elif row["supporting_evidence_id"]:
        fail("zero corroboration needs a blank supporting evidence ID")
    if fit_score < 2 or intent < 3 or owner < 1:
        fail("qualifying score gate failed")
    total = sum(scores)
    if row["total_score"] != str(total):
        fail(f"total_score should be {total}")
    if row["confidence"] != ("high" if total >= 9 else "medium"):
        fail("confidence label differs from score")
    return (-total, -intent, -fit_score, -owner, account)


class ReviewParser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(1, f"{self.prog}: error: {message}\n")


def main():
    parser = ReviewParser(description=__doc__)
    parser.add_argument("--accounts", type=Path, default=Path("run/accounts.csv"))
    parser.add_argument("--evidence", type=Path, default=Path("run/evidence.csv"))
    parser.add_argument("--expected-count", type=int, required=True)
    options = parser.parse_args()
    try:
        accounts = rows(options.accounts, ACCOUNT_FIELDS)
        evidence = rows(options.evidence, EVIDENCE_FIELDS)
    except (OSError, UnicodeError, ValueError, csv.Error) as error:
        print(error)
        return 1

    errors = []
    if options.expected_count < 1 or len(accounts) != options.expected_count:
        errors.append(f"Expected {options.expected_count} qualified rows; found {len(accounts)}")
    accounts_by_id = index_unique(accounts, "account_id", errors)
    index_unique(accounts, "domain", errors)
    index_unique(accounts, "buying_unit", errors)
    evidence_by_id = evidence_index(evidence, accounts_by_id, errors)
    ranks = [validate_row(row, evidence_by_id, errors) for row in accounts]
    if all(rank is not None for rank in ranks) and ranks != sorted(ranks):
        errors.append("Accounts are out of rank order (total, intent, fit, owner, ID)")
    if errors:
        print("\n".join(errors))
        return 1

    confidence = Counter(row["confidence"] for row in accounts)
    print(f"Validated {len(accounts)} accounts | high {confidence['high']} | medium {confidence['medium']}")
    for row in accounts:
        print(f"{row['account_id']} {row['company']} {row['total_score']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
