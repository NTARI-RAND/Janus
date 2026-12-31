#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""JFA conformance suite — bound to the official document
(janus-facing-architecture.md: the 2026-08-24 rebuild, restructured on
2026-12-10 so that The Standard holds the terms, the lines and the layers).

The prior instrument and its suite are preserved in Historical Docs as
*-pre-rebuild-2026-08-24.*. Their clause-numbered IDs are retired; this
suite's registry cites the new document's sections by name and its lines
by number (L1-L12). Where an invariant descends from the prior registry,
the old ID is noted for lineage. Which concepts carried, changed, or
retired is recorded in jfa-concept-triage-2026-08-24.md.

What it checks, executably, right now (the DOCUMENT checks):
  * Each of the twelve required sections appears once, in order and in its
    place: the level-two sections Introduction, The Standard and References,
    and, directly inside The Standard, License, Terms, The Lines That Cannot
    Be Crossed, Functional layers and the five layers (Substrate, Record,
    Covenant, Governance, Economy & Information). Other sections, such as the
    worked example, may appear anywhere.
  * Every layer section carries the three tiers in order:
    Protocol, Orchestration, Frontend.
  * The lines section carries exactly twelve numbered lines.
  * Every registered invariant's anchor phrase appears inside the section
    that carries it, so the text and this registry cannot drift apart.
  * Licensing is stated: AGPL-3.0-only, and no CC BY-SA.
  * Retired concepts stay retired: the document must not reintroduce
    replay/mirror ledger state, countersigned checkpoints, or the old
    no-central-chain rule (all retired or reversed by the 2026-08-24
    triage), and must carry no product names.
  * The document is PII-free beyond the organizational footer.
  * History is preserved: when the Historical Docs folder sits beside the
    document, a prior instrument is in it.
  * The stack's own open-questions file exists beside the official
    document and its entries carry status.

What it does NOT check, and says so (the DELEGATED registry):
  Invariants that bind running software (zero-sum issuance, the public
  chain, exit survival, ...) or a governance instrument (recallable
  delegates, the escrow-to-credit switch, ...) can only be enforced by
  tests living beside that code or that instrument. They are carried here
  as a registry with stable IDs and reported as delegated and unbound
  until a repo ships tests citing those IDs. Reporting them as "checked"
  from here would be self-attestation wearing a test runner — the
  stand-in is labeled instead.

Usage:
  python jfa-conformance-suite.py                 # check the document
  python jfa-conformance-suite.py --doc PATH      # check another copy
  python jfa-conformance-suite.py --list          # print the registry
  python jfa-conformance-suite.py --explain ID   # show one invariant
  python jfa-conformance-suite.py --project PATH  # check a project repo's
                                                  # open-questions deliverable
  python jfa-conformance-suite.py --bindings REPO [REPO ...]
                                                  # also report which delegated
                                                  # invariants those repos bind
  python jfa-conformance-suite.py --json [...]    # print the same check run as
                                                  # one JSON object instead

What --json prints:
  One JSON object on stdout, with the same exit code as the text report.
  "format" is 1. "mode" is "document" or "project", and "target" is the
  checked path. "result" is "pass", "fail" or "error"; an error, such as a
  missing document, also carries an "error" message. Each entry of "checks"
  has "group" (document, project or bindings), "id" (D1, P1, B1, ...),
  "name", "passed", "detail", and "required", which is false only for the
  warning-level P5. "delegated" lists every delegated invariant in registry
  order with "id", "binding", "note", "status" ("bound" when a scanned repo
  cites it in a test, otherwise "unbound") and its "citations" ("repo",
  "path", "test"); it is empty in project mode. "notes" lists tests that
  cite an instrument- or document-bound ID: listed, binding nothing. --json
  cannot be combined with --list or --explain.

What --bindings does, and what it does not:
  Given one or more implementation repositories (local paths), it scans
  their test files for test functions named TestInvariant_<ID>_<Name>,
  with any "-" in the ID written "_", and marks each registered
  implementation invariant those names cite as BOUND. That is the binding
  P1-001 §9.14(b) defines: "complete when a repository ships tests citing
  the identifier." It does NOT run those tests: whether a bound test
  passes is reported by that repository's own CI, never here, so the
  label says "test present" and nothing more (§9.15). A citation of an
  unregistered ID fails the run, since a misspelled ID would otherwise
  bind nothing silently. A test citing an instrument- or document-bound
  ID is listed but binds nothing: instruments bind through their venue
  tooling (§9.14(c)). Recognized test files: Go *_test.go
  ("func TestInvariant_..."), and JavaScript/TypeScript *.test.* and
  *.spec.* ("test(" / "it(" / "describe(" with a "TestInvariant_..."
  title). Standard library only; offline; no toolchain for the scanned
  language is needed.

Exit code 0 when every executed check passes or a registry query succeeds.
Exit code 1 when a check fails or an invariant ID is unknown.

Software and the specification it verifies: AGPL-3.0-only.
"""

import argparse
import glob
import io
import json
import os
import re
import sys
from collections import Counter, namedtuple

# --------------------------------------------------------------------------
# The invariant registry.
#
# id       stable identifier a repo's test suite cites (e.g. "L3",
#          "REC-topology")
# section  the section whose text must contain the anchor (section key,
#          see SECTION_KEYS)
# anchor   normalized phrase that MUST appear inside that section (see
#          normalize)
# binding  where executable enforcement must live:
#            "document"       -- enforced fully by this suite (presence)
#            "implementation" -- enforced by tests beside the code
#            "instrument"     -- enforced by a governance instrument and
#                                its venue tooling
# note     where the delegated enforcement is expected to land; lineage to
#          the pre-rebuild registry where one exists
# --------------------------------------------------------------------------

Invariant = namedtuple("Invariant", "id section anchor binding note")

REGISTRY = [
    # Introduction — posture
    Invariant("INTRO-janus", "intro", "produces and consumes value at the same time",
              "document", "posture statement; carried by presence (reworded 2026-08-27; re-anchored 2026-12-10)"),
    Invariant("INTRO-endogenous", "intro", "money that members issue to one another as they trade",
              "document", "posture statement; carried by presence (re-anchored 2026-12-10, when the Introduction defined mutual credit without the word \"endogenous\")"),
    # Terms — the definitions The Standard relies on (section new 2026-12-10).
    # The definitions of Public chain and Witness state the record topology,
    # the witness pool and the routing of claims.
    Invariant("REC-public-chain", "terms", "one chain of hashes distributed across the substrate",
              "implementation", "record tests: single public chain on substrate serving non-parties (reverses old 9.3; re-anchored to the Public chain definition 2026-12-10)"),
    Invariant("REC-witness-work", "terms", "witnesses are compensated for the use of their machines",
              "implementation", "substrate tests: witnessing assigned as compensated work of the record layer (reworded 2026-08-27; anchor retracked 2026-09-17; re-anchored to the Witness definition 2026-12-10)"),
    Invariant("REC-witness-minimum", "terms", "each operator hires two random witnesses",
              "implementation", "deployment tests: each operator platform has two witnesses, drawn at random (was 8.3; reworded 2026-08-25; re-anchored to the Witness definition 2026-12-10, which no longer states the unfederated label)"),
    Invariant("REC-witness-draw", "terms", "drawn from a pool of users who sign up to provide witnessing service",
              "implementation", "record tests: witnesses are drawn only from the pool of users who signed up to provide witnessing service (lineage REC-witness-work; new 2026-10-07 as a draw seeded from the public chain; re-anchored to the Witness definition 2026-12-10, which states the pool and not the seed)"),
    Invariant("COV-adjudicators", "terms", "their conduct as adjudicators",
              "implementation", "covenant tests: witnesses are rated on their conduct as adjudicators (was 7.2-adjudicator-rated; anchor retracked 2026-09-30; re-anchored to the Witness definition 2026-12-10)"),
    Invariant("COV-operators-adjudicate", "terms", "against a prosumer the operator",
              "implementation", "dispute tests: the operator decides a prosumer's claim against another prosumer on its platform (new 2026-08-25; re-anchored to the Witness definition 2026-12-10)"),
    Invariant("COV-operator-dispute-witnesses", "terms", "against an operator the witnesses",
              "implementation", "dispute tests: the witnesses decide a prosumer's claim against an operator, so no operator decides its own case (new 2026-09-22; instrument-bound until 2026-12-10, when the Witness definition stated the routing)"),
    Invariant("COV-witness-adjudication", "terms", "across instances the witnesses of the orchestrator",
              "implementation", "dispute tests: the orchestrator's witnesses decide claims across instances (new 2026-08-25; re-anchored to the Witness definition 2026-12-10)"),
    # Substrate layer — the protocol tier
    Invariant("SUB-no-inbound-requirement", "substrate", "without requiring open inbound ports or a static address",
              "implementation", "node tests: a node registers, heartbeats, polls for work and reports over outbound connections only - no listening port, no static IP, behind NAT/CGNAT and dynamic addressing; the residential case of L11 (new 2026-09-08; sentence restored to the protocol tier 2026-12-10)"),
    # Governance and E&I operational detail (delegates/recall, reopening decided
    # matters, operator economic management, the hybrid definition) moved to the
    # bylaws and companion-article level on 2026-08-27; GOV-delegates, GOV-reopen,
    # EI-operator-economy and EI-hybrid are retired from this registry.
    # Retired 2026-12-10, because the document no longer states them: the
    # Principles section is gone (P-coordinate-check, P-cost-of-leaving,
    # P-lean-code); the Substrate and Record tiers no longer state the
    # two-host rule or the six holders (SUB-redundant-execution,
    # REC-six-holders); L4 carries what crosses between communities
    # (REC-truth-not-currency); and the Governance layer no longer states the
    # membership terms (GOV-prosumer-membership).
    # The lines that cannot be crossed
    Invariant("L1", "lines", "always summing to zero",
              "implementation", "economy tests: each exchange moves two balances netting to zero (was 7.1-zero-sum)"),
    Invariant("L2", "lines", "earned never bought and never redeemable for fiat",
              "implementation", "economy tests: no purchase path, no redemption path (was 9.6)"),
    Invariant("L3", "lines", "no shared unit no conversion between communities",
              "implementation", "economy tests: sovereign units; no convertibility (was 9.7)"),
    Invariant("L4", "lines", "value stays home only truth crosses",
              "implementation", "cross-community tests: only recorded history crosses (was 9.8; carries REC-truth-not-currency from 2026-12-10)"),
    Invariant("L5", "lines", "bound atomically by the public chain",
              "implementation", "cross-community tests: paired sovereign spends bound by the chain; no clearer (was 7.2-atomic-cross, mechanism changed)"),
    Invariant("L6", "lines", "forgive harm by annotating never by erasing",
              "implementation", "record tests: no update-in-place, no delete; dismissal is annotation (was 9.1)"),
    Invariant("L7", "lines", "no identities in the shared record",
              "implementation", "commons schema tests: hashes, types, timestamps, references only (was 9.2; restored 2026-08-24; \"no narratives\" dropped from the line 2026-12-10)"),
    Invariant("L8", "lines", "reputation is never one number",
              "implementation", "covenant tests: full distribution carried; no scalar score anywhere (was 9.4; re-anchored 2026-12-10, when the line came to show the history of ratings at each level)"),
    Invariant("L9", "lines", "trust or faith",
              "implementation", "economy tests: reputation decides only whether a prosumer trades on trust (escrow) or on faith (credit); nothing else is derived from it (was 9.5; operator-set 2026-08-25; rewritten 2026-12-10, when the credit limit left the line)"),
    Invariant("L10", "lines", "published to the frontend tier of the governance layer",
              "instrument", "escrow switch to hybrid or full mutual credit gated by operator capacity, ratification by the prosumer network, and published local authorizations to provide mutual credit services, or a published finding that none is required (was 8.7; regated 2026-08-25; review->authorization 2026-08-31; null case 2026-08-31; ratification 2026-10-07; ratification of either switch, and publication to the governance layer's frontend tier, 2026-12-10)"),
    Invariant("L11", "lines", "whose removal could stop the network",
              "implementation", "deployment tests: participant-owned hardware; no hosting chokepoint (was 8.1)"),
    Invariant("L12", "lines", "survive any frontend",
              "implementation", "exit tests: positions and history survive frontend and operator loss via the public chain and per-party records (was 7.3-exit/9.9, mechanism changed)"),
]

# The required sections in document order: (key, the heading each must match,
# the key of the section that must hold it). A section with no parent key is a
# level-two section; one with a parent key must sit directly inside it.
SECTION_KEYS = [
    ("intro", "Introduction", None),
    ("standard", "The Standard", None),
    ("license", "License", "standard"),
    ("terms", "Terms", "standard"),
    ("lines", "The Lines That Cannot Be Crossed", "standard"),
    ("functional", "Functional layers", "standard"),
    ("substrate", "Substrate Layer", "standard"),
    ("record", "Record Layer", "standard"),
    ("covenant", "Covenant Layer", "standard"),
    ("governance", "Governance Layer", "standard"),
    ("ei", "Economy & Information Layer", "standard"),
    ("references", "References", None),
]
SECTION_TITLES = dict((key, title) for key, title, _ in SECTION_KEYS)

LAYER_KEYS = ["substrate", "record", "covenant", "governance", "ei"]
TIER_TITLES = ["Protocol Tier", "Orchestration Tier", "Frontend Tier"]
LINE_COUNT = 12

# Product names must not appear anywhere: the document is product-agnostic.
# LBTAS is the covenant, not a product, and may be named wherever the Covenant
# layer label would otherwise be undefined (principal's decision, 2026-09-30).
PRODUCT_NAMES = ["Sohocloud", "SoHoLINK", "Cloudy", "Slack", "Discord", "Mycelium",
                 "Agrinet", "NTARI/OS", "GitHub", "Wix", "Fruitful"]

# Concepts the 2026-08-24 triage retired or reversed; their anchor phrases
# must NOT reappear in the document.
RETIRED_ANCHORS = [
    ("replay of the sealed record", "replay/mirror was retired"),
    ("replayable from sealed records", "replay/mirror was retired"),
    ("countersign", "countersigned checkpoints superseded by the public chain"),
    ("there is no central chain", "reversed: the public chain is the architecture"),
    ("no central chain", "reversed: the public chain is the architecture"),
]


def normalize(text):
    """Lowercase; strip markdown emphasis; fold dashes and punctuation to
    spaces; collapse whitespace. Anchors are written in this normal form."""
    text = text.lower()
    text = re.sub(r"[*_`>#|]", "", text)
    text = re.sub(u"[–—-]", " ", text)
    text = re.sub(u"[(),;:.\"'“”‘’?!→·&\\[\\]]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


class Result:
    def __init__(self, name, ok, detail=""):
        self.name, self.ok, self.detail = name, ok, detail


def parse_document(doc):
    """Return one section for each heading, in document order.

    A section runs from its heading to the next heading at the same or a
    higher level, so its text holds the sections nested inside it. Each
    section records its heading level, the index of the section that holds it
    ("parent", None at the outermost level), the titles of the headings
    directly inside it ("subs") and the numbers of the numbered lines in its
    text ("line_numbers"). Fenced code stays in the text but contributes no
    headings or line numbers.
    """
    atx_heading = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+(.*)|$)")
    setext_underline = re.compile(r"^ {0,3}(-+|=+)[ \t]*$")
    fence_opener = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
    other_block = re.compile(
        r"^(?: {0,3}\t| {4}| {0,3}(?:>|<|(?:[-+*]|\d+[.)])(?:[ \t]|$)"
        r"|(?:-[ \t]*){3,}$|(?:\*[ \t]*){3,}$|(?:_[ \t]*){3,}$))"
    )
    numbered_line = re.compile(r"^(\d+)\.(?:\s|$)")
    sections = []
    open_sections = []
    paragraph = []
    fence_closer = None
    for line in doc.splitlines():
        if fence_closer is not None:
            for index in open_sections:
                sections[index]["text"].append(line + "\n")
            if fence_closer.fullmatch(line):
                fence_closer = None
            continue

        fence = fence_opener.match(line)
        heading = atx_heading.match(line)
        underline = setext_underline.match(line)
        level, title, title_lines = 0, "", 0
        if fence and (fence[1][0] == "~" or "`" not in fence[2]):
            marker = fence[1]
            fence_closer = re.compile(rf" {{0,3}}{marker[0]}{{{len(marker)},}}[ \t]*")
            paragraph.clear()
        elif heading:
            level = len(heading[1])
            title = re.sub(r"[ \t]+#+[ \t]*$", "", heading[2] or "").strip()
            paragraph.clear()
        elif underline:
            if paragraph:
                level = 2 if underline[1][0] == "-" else 1
                title, title_lines = " ".join(paragraph), len(paragraph)
            paragraph.clear()
        elif not line.strip() or other_block.match(line):
            paragraph.clear()
        else:
            paragraph.append(line.strip())

        if level:
            # The heading closes every open section at its level or deeper. A
            # setext title was first read as paragraph text, so take it back
            # out of the sections it closes.
            while open_sections and sections[open_sections[-1]]["level"] >= level:
                closed = sections[open_sections.pop()]
                if title_lines:
                    del closed["text"][-title_lines:]
            for index in open_sections:
                sections[index]["text"].append(line + "\n")
            parent = open_sections[-1] if open_sections else None
            if parent is not None:
                sections[parent]["subs"].append(title)
            sections.append({"title": title, "level": level, "parent": parent,
                             "text": [], "subs": [], "line_numbers": []})
            open_sections.append(len(sections) - 1)
            continue

        number = numbered_line.match(line)
        for index in open_sections:
            if number:
                sections[index]["line_numbers"].append(number[1])
            sections[index]["text"].append(line + "\n")

    for section in sections:
        section["text"] = "".join(section["text"])
    return sections


def find_required(sections):
    """Map each required section key to the indexes of the headings that match it.

    A key with no parent key matches a level-two heading with its title. A key
    with a parent key matches a heading with its title directly inside a
    heading that matches the parent key. SECTION_KEYS lists every parent
    before its children.
    """
    titles = [normalize(sec["title"]) for sec in sections]
    found = {}
    for key, title, parent_key in SECTION_KEYS:
        wanted = normalize(title)
        parents = None if parent_key is None else set(found[parent_key])
        found[key] = [index for index, sec in enumerate(sections)
                      if titles[index] == wanted
                      and (sec["level"] == 2 if parents is None
                           else sec["parent"] in parents)]
    return found


def key_sections(sections):
    """Map section keys to the first parsed section that matches each."""
    return dict((key, sections[indexes[0]])
                for key, indexes in find_required(sections).items() if indexes)


# --------------------------------------------------------------------------
# Document checks
# --------------------------------------------------------------------------

def check_sections(sections):
    found = find_required(sections)
    problems = []
    duplicates = [normalize(title) for key, title, _ in SECTION_KEYS
                  if len(found[key]) > 1]
    if duplicates:
        problems.append("duplicate required sections: %s" % ", ".join(duplicates))
    missing = [normalize(title) for key, title, _ in SECTION_KEYS if not found[key]]
    if missing:
        problems.append("missing sections: %s" % ", ".join(missing))
    else:
        order = [found[key][0] for key, _, _ in SECTION_KEYS]
        if order != sorted(order):
            problems.append("sections out of order: %s"
                            % [normalize(sections[index]["title"]) for index in sorted(order)])
    return Result("D1 %d required sections present, in place, ordered, titled"
                  % len(SECTION_KEYS), not problems, "; ".join(problems))


def check_tiers(by_key):
    problems = []
    for key in LAYER_KEYS:
        sec = by_key.get(key)
        if sec is None:
            problems.append("layer '%s' absent" % key)
            continue
        if sec["subs"] != TIER_TITLES:
            problems.append("%s tiers %s, expected %s" % (key, sec["subs"], TIER_TITLES))
    return Result("D2 every layer carries Protocol/Orchestration/Frontend in order",
                  not problems, "; ".join(problems))


def check_lines(by_key):
    sec = by_key.get("lines")
    if sec is None:
        return Result("D3 the twelve lines intact", False, "lines section absent")
    numbers = [int(number) for number in sec["line_numbers"]]
    ok = numbers == list(range(1, LINE_COUNT + 1))
    return Result("D3 the twelve lines intact", ok,
                  "" if ok else "found numbered lines %s" % numbers)


def check_registry_anchors(by_key):
    problems = []
    normalized_sections = {}
    for inv in REGISTRY:
        sec = by_key.get(inv.section)
        if sec is None:
            problems.append("%s: section '%s' not found" % (inv.id, inv.section))
            continue
        if inv.section not in normalized_sections:
            normalized_sections[inv.section] = normalize(sec["text"])
        if inv.anchor not in normalized_sections[inv.section]:
            problems.append("%s: anchor absent from section '%s'" % (inv.id, inv.section))
    return Result("D4 registered anchors present in their sections", not problems,
                  "; ".join(problems) if problems
                  else "%d registered invariants anchored to their sections" % len(REGISTRY))


def check_licensing(doc):
    norm = normalize(doc)
    problems = []
    if "agpl 3 0 only" not in norm:
        problems.append("AGPL-3.0-only not stated")
    # The document left CC BY-SA on 2026-12-09: AGPL-3.0-only covers the
    # specification as well as the software.
    stated = [phrase for phrase in ("cc by sa", "sharealike", "creative commons")
              if phrase in norm]
    if stated:
        problems.append("CC BY-SA stated (%s)" % ", ".join(stated))
    return Result("D5 licensing stated (AGPL-3.0-only; no CC BY-SA)",
                  not problems, "; ".join(problems))


def check_retired(doc):
    norm = normalize(doc)
    hits = ["'%s' (%s)" % (anchor, why) for anchor, why in RETIRED_ANCHORS
            if anchor in norm]
    hits += [name for name in PRODUCT_NAMES
             if re.search(r"(?<![A-Za-z])" + re.escape(name) + r"(?![A-Za-z])", doc)]
    return Result("D6 retired concepts stay retired; no product names", not hits,
                  ("found: " + ", ".join(hits)) if hits else "")


def check_no_pii(doc):
    emails = set(re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", doc))
    emails.discard("info@ntari.org")
    return Result("D7 no PII beyond the organizational footer", not emails,
                  ("unexpected addresses: " + ", ".join(sorted(emails))) if emails else "")


def check_history(doc_path):
    # The document stopped naming Historical Docs on 2026-12-08; the folder
    # beside it must still hold the prior instruments.
    problems = []
    hist = os.path.join(os.path.dirname(os.path.abspath(doc_path)), "Historical Docs")
    detail = ""
    if os.path.isdir(hist):
        if not glob.glob(os.path.join(hist, "janus-facing-architecture-pre-*")):
            problems.append("Historical Docs holds no pre-* instrument")
        else:
            detail = "prior instrument preserved in Historical Docs"
    else:
        detail = "folder not beside this copy; not checked"
    return Result("D8 history preserved", not problems,
                  "; ".join(problems) if problems else detail)


def check_own_open_questions(doc_path):
    # The document names no open questions since 2026-12-09; the file beside
    # it must still exist, and its entries must carry status.
    problems = []
    oq = os.path.join(os.path.dirname(os.path.abspath(doc_path)), "OPEN-QUESTIONS.md")
    detail = ""
    if os.path.isfile(oq):
        text = io.open(oq, encoding="utf-8", errors="replace").read()
        if "status" not in normalize(text):
            problems.append("OPEN-QUESTIONS.md entries carry no status")
        else:
            detail = "OPEN-QUESTIONS.md present with status language"
    else:
        problems.append("OPEN-QUESTIONS.md absent beside the document")
    return Result("D9 the stack's own open-questions file is alive", not problems,
                  "; ".join(problems) if problems else detail)


# --------------------------------------------------------------------------
# Per-project check: the living open-questions deliverable
# --------------------------------------------------------------------------

def check_project(path):
    results = []
    candidates = ["OPEN-QUESTIONS.md", "OPEN_QUESTIONS.md", "open-questions.md",
                  os.path.join("docs", "open-questions.md")]
    found = None
    for c in candidates:
        p = os.path.join(path, c)
        if os.path.isfile(p):
            found = p
            break
    folder = os.path.join(path, "open-questions")
    if not found and os.path.isfile(os.path.join(folder, "README.md")):
        return check_project_folder(path, folder)
    if not found:
        results.append(Result("P1 open-questions document exists", False,
                              "none of: " + ", ".join(
                                  candidates + [os.path.join("open-questions", "README.md")])))
        return results
    text = io.open(found, encoding="utf-8", errors="replace").read()
    results.append(Result("P1 open-questions document exists", True, found))
    norm = normalize(text)
    entries = len(re.findall(r"^(?:#{2,4} |\- |\d+\. )", text, re.M))
    results.append(Result("P2 document has entries", entries > 0,
                          "%d candidate entries" % entries))
    has_status = "status" in norm
    results.append(Result("P3 entries carry status", has_status,
                          "" if has_status else "no 'status' language found"))
    has_constraints = ("constraint" in norm or "invariant" in norm
                       or "inherits" in norm or "line" in norm)
    results.append(Result("P4 entries name inherited constraints", has_constraints,
                          "" if has_constraints else
                          "no constraints/lines language found"))
    conf = os.path.join(path, "CONFORMANCE.md")
    results.append(Result("P5 conformance self-description present", os.path.isfile(conf),
                          conf if os.path.isfile(conf) else
                          "CONFORMANCE.md absent (warning-level: required once the repo "
                          "claims conformance)"))
    return results


def check_project_folder(path, folder):
    """The folder form of the open-questions deliverable.

    open-questions/README.md explains the list; every other Markdown file in
    the folder is one question, so each file is one entry. P2-P4 read the
    question files only: the README's template would otherwise satisfy the
    status and constraint checks on its own. A folder with no question files
    fails P2, as an empty single-file document does.
    """
    results = [Result("P1 open-questions document exists", True,
                      os.path.join(folder, "README.md") + " (folder form)")]
    files = sorted(f for f in os.listdir(folder)
                   if f.lower().endswith(".md") and f.lower() != "readme.md"
                   and os.path.isfile(os.path.join(folder, f)))
    results.append(Result("P2 document has entries", bool(files),
                          "%d question file%s" % (len(files), "" if len(files) == 1 else "s")))
    texts = dict((f, normalize(io.open(os.path.join(folder, f), encoding="utf-8",
                                       errors="replace").read())) for f in files)
    no_status = [f for f in files if "status" not in texts[f]]
    results.append(Result("P3 entries carry status", bool(files) and not no_status,
                          "no question files" if not files else
                          ("no 'status' language in: " + ", ".join(no_status)
                           if no_status else "")))
    no_constraints = [f for f in files
                      if not ("constraint" in texts[f] or "invariant" in texts[f]
                              or "inherits" in texts[f] or "line" in texts[f])]
    results.append(Result("P4 entries name inherited constraints",
                          bool(files) and not no_constraints,
                          "no question files" if not files else
                          ("no constraints/lines language in: " + ", ".join(no_constraints)
                           if no_constraints else "")))
    conf = os.path.join(path, "CONFORMANCE.md")
    results.append(Result("P5 conformance self-description present", os.path.isfile(conf),
                          conf if os.path.isfile(conf) else
                          "CONFORMANCE.md absent (warning-level: required once the repo "
                          "claims conformance)"))
    return results


# --------------------------------------------------------------------------
# Bindings: which delegated invariants implementation repos cite in tests
# --------------------------------------------------------------------------

Citation = namedtuple("Citation", "repo path test inv_id")

SKIP_DIRS = {".git", "vendor", "node_modules", "testdata", "dist", "build"}

GO_TEST = re.compile(r"^func\s+(TestInvariant_\w+)\s*\(\s*\w+\s+\*testing\.T\s*\)", re.M)
JS_TEST = re.compile(r"\b(?:test|it|describe)\s*\(\s*[\'\"`](TestInvariant_\w+)")


def _is_test_file(name):
    if name.endswith("_test.go"):
        return GO_TEST
    if re.search(r"\.(test|spec)\.(js|jsx|ts|tsx|mjs|cjs)$", name):
        return JS_TEST
    return None


def resolve_test_id(test_name):
    """Map TestInvariant_<ID>_<Name> to a registered ID by the longest
    registered ID (with "-" written "_") that the name starts with and that
    is followed by "_" or the end. Returns None when nothing matches."""
    rest = test_name[len("TestInvariant_"):]
    best = None
    for inv in REGISTRY:
        key = inv.id.replace("-", "_")
        if rest == key or rest.startswith(key + "_"):
            if best is None or len(key) > len(best.id.replace("-", "_")):
                best = inv
    return best.id if best else None


def scan_bindings(repo):
    """Return (citations, unknown) for one repository path: every
    TestInvariant_ test function found in its test files, resolved to a
    registry ID, and the test names that cite no registered ID."""
    citations, unknown = [], []
    label = os.path.basename(os.path.abspath(repo))
    for root, dirs, files in os.walk(repo):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in sorted(files):
            pattern = _is_test_file(name)
            if pattern is None:
                continue
            path = os.path.join(root, name)
            rel = os.path.relpath(path, repo).replace(os.sep, "/")
            text = io.open(path, encoding="utf-8", errors="replace").read()
            for test in pattern.findall(text):
                inv_id = resolve_test_id(test)
                if inv_id is None:
                    unknown.append(Citation(label, rel, test, None))
                else:
                    citations.append(Citation(label, rel, test, inv_id))
    return citations, unknown


def check_bindings(repos):
    """Scan every repo; return (results, citations_by_id, informational)."""
    results, by_id, info = [], {}, []
    binding_of = dict((inv.id, inv.binding) for inv in REGISTRY)
    for repo in repos:
        if not os.path.isdir(repo):
            results.append(Result("B1 bindings repo readable: %s" % repo, False,
                                  "not a directory"))
            continue
        citations, unknown = scan_bindings(repo)
        results.append(Result("B1 bindings repo readable: %s" % repo, True,
                              "%d TestInvariant_ tests found" % (len(citations) + len(unknown))))
        if unknown:
            results.append(Result(
                "B2 every TestInvariant_ test cites a registered ID: %s" % repo, False,
                "; ".join("%s (%s)" % (c.test, c.path) for c in unknown)))
        else:
            results.append(Result(
                "B2 every TestInvariant_ test cites a registered ID: %s" % repo, True))
        for c in citations:
            if binding_of[c.inv_id] == "implementation":
                by_id.setdefault(c.inv_id, []).append(c)
            else:
                info.append(c)
    return results, by_id, info


# --------------------------------------------------------------------------
# Reporting
# --------------------------------------------------------------------------

def print_results(title, results):
    print(title)
    print("-" * len(title))
    for r in results:
        mark = "[PASS]" if r.ok else "[FAIL]"
        line = "%s %s" % (mark, r.name)
        if r.detail:
            line += " -- " + r.detail
        print(line)
    print()


def print_delegation(bound=None, info=None):
    """List delegated invariants. With bound (from --bindings), mark those a
    scanned repo cites in a test as BOUND — test present, not executed here."""
    delegated = [inv for inv in REGISTRY if inv.binding != "document"]
    if bound is None:
        print("Delegated invariants (labeled stand-ins; unbound until a repo or")
        print("instrument ships checks citing these IDs)")
        print("-" * 60)
        for inv in delegated:
            print("[DELEGATED:%s] %-22s %s" % (inv.binding, inv.id, inv.note))
        print()
        print("%d of %d registered invariants are delegated; this suite binds the"
              % (len(delegated), len(REGISTRY)))
        print("document layer only. A conformant repo cites the IDs above in its")
        print("own test suite; until then, its conformance is self-attested.")
        print()
        return

    print("Delegated invariants and their bindings (BOUND = a scanned repo ships")
    print("a test citing the ID; this suite does not run it -- pass/fail is that")
    print("repo's own CI. Everything else stays self-attested.)")
    print("-" * 60)
    for inv in delegated:
        cites = bound.get(inv.id, [])
        if cites:
            where = ", ".join("%s/%s %s" % (c.repo, c.path, c.test) for c in cites)
            print("[BOUND:%s] %-22s %s" % (inv.binding, inv.id, where))
        else:
            print("[DELEGATED:%s] %-22s %s" % (inv.binding, inv.id, inv.note))
    print()
    for c in info or []:
        print("[NOTE] %s/%s %s cites %s, which binds through an instrument or the"
              % (c.repo, c.path, c.test, c.inv_id))
        print("       document, not a test; listed, not counted")
    if info:
        print()
    impl = [inv for inv in delegated if inv.binding == "implementation"]
    inst = [inv for inv in delegated if inv.binding == "instrument"]
    n_impl = sum(1 for inv in impl if inv.id in bound)
    print("%d of %d implementation-bound invariants are bound by tests (test"
          % (n_impl, len(impl)))
    print("present; results come from each repo's CI). %d of %d instrument-bound"
          % (0, len(inst)))
    print("invariants are bound here: instruments bind through their venue tooling.")
    print("%d of %d delegated invariants remain self-attested."
          % (len(delegated) - n_impl, len(delegated)))
    print()


def _check_entry(group, result, required=True):
    check_id, _, name = result.name.partition(" ")
    return {"group": group, "id": check_id, "name": name, "passed": result.ok,
            "detail": result.detail, "required": required}


def _citation_entry(c):
    return {"repo": c.repo, "path": c.path, "test": c.test}


def json_report(mode, target, checks, delegated, notes, ok, error=None):
    """The --json report: the same checks, delegation and outcome the text
    report prints, keyed for CI consumers instead of laid out for reading."""
    report = {"format": 1, "mode": mode, "target": target,
              "result": "error" if error else ("pass" if ok else "fail"),
              "checks": checks, "delegated": delegated, "notes": notes}
    if error:
        report["error"] = error
    return report


def delegation_entries(bound=None):
    """Delegated invariants in registry order, marked bound when a scanned
    repo cites them in a test. Bound means test present, not executed here."""
    entries = []
    for inv in REGISTRY:
        if inv.binding == "document":
            continue
        cites = (bound or {}).get(inv.id, [])
        entries.append({"id": inv.id, "binding": inv.binding, "note": inv.note,
                        "status": "bound" if cites else "unbound",
                        "citations": [_citation_entry(c) for c in cites]})
    return entries


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description="JFA conformance suite")
    ap.add_argument("--doc", default=os.path.join(here, "janus-facing-architecture.md"))
    ap.add_argument("--project", help="path to a project repo to check for the "
                                      "open-questions deliverable")
    registry_view = ap.add_mutually_exclusive_group()
    registry_view.add_argument("--list", action="store_true",
                               help="print the invariant registry")
    registry_view.add_argument("--explain", metavar="ID",
                               help="show one invariant (hyphens or underscores)")
    ap.add_argument("--bindings", nargs="+", metavar="REPO",
                    help="implementation repo path(s) to scan for TestInvariant_<ID> "
                         "tests; reports which delegated invariants they bind")
    ap.add_argument("--json", action="store_true",
                    help="print the check run as one JSON object instead of text")
    args = ap.parse_args()
    if args.json and (args.list or args.explain is not None):
        ap.error("--json reports a check run; it cannot be combined with --list or --explain")

    if args.explain is not None:
        inv = next((entry for entry in REGISTRY if entry.id == args.explain), None)
        if inv is None:
            lookup_id = args.explain.replace("_", "-")
            inv = next((entry for entry in REGISTRY
                        if entry.id.replace("_", "-") == lookup_id), None)
        if inv is not None:
            print(f"Invariant: {inv.id}")
            print(f"Section: {SECTION_TITLES[inv.section]}")
            print(f"Anchor: {inv.anchor}")
            print(f"Enforcement: {inv.binding}")
            print(f"Expected evidence: {inv.note}")
            return 0
        print(f"Unknown invariant ID: {args.explain!r}. Use --list to see registered IDs.",
              file=sys.stderr)
        return 1

    if args.list:
        for inv in REGISTRY:
            print("%-22s section %-11s [%s] anchor='%s'"
                  % (inv.id, inv.section, inv.binding, inv.anchor))
            print("        Expected evidence: %s" % inv.note)
        return 0

    all_ok = True
    mode, target = ("project", args.project) if args.project else ("document", args.doc)

    def error(message):
        if args.json:
            print(json.dumps(json_report(mode, target, [], [], [], False, message), indent=2))
        else:
            print(message)
        return 1

    if args.project and args.bindings:
        return error("--bindings reports against the document; run it without --project")

    if args.project:
        results = check_project(args.project)
        # P5 is warning-level; it reports but does not fail the run.
        all_ok = all(r.ok for r in results if not r.name.startswith("P5"))
        if args.json:
            checks = [_check_entry("project", r, not r.name.startswith("P5")) for r in results]
            print(json.dumps(json_report(mode, target, checks, [], [], all_ok), indent=2))
            return 0 if all_ok else 1
        print_results("PROJECT CHECKS: %s" % args.project, results)
    else:
        if not os.path.isfile(args.doc):
            return error("document not found: %s" % args.doc)
        doc = io.open(args.doc, encoding="utf-8").read()
        sections = parse_document(doc)
        by_key = key_sections(sections)
        results = [
            check_sections(sections),
            check_tiers(by_key),
            check_lines(by_key),
            check_registry_anchors(by_key),
            check_licensing(doc),
            check_retired(doc),
            check_no_pii(doc),
            check_history(args.doc),
            check_own_open_questions(args.doc),
        ]
        all_ok = all(r.ok for r in results)
        if args.json:
            checks = [_check_entry("document", r) for r in results]
            bound, notes = None, []
            if args.bindings:
                b_results, bound, info = check_bindings(args.bindings)
                checks += [_check_entry("bindings", r) for r in b_results]
                all_ok = all_ok and all(r.ok for r in b_results)
                notes = [dict(_citation_entry(c), invariant=c.inv_id) for c in info]
            print(json.dumps(json_report(mode, target, checks, delegation_entries(bound),
                                         notes, all_ok), indent=2))
            return 0 if all_ok else 1
        print_results("DOCUMENT CHECKS: %s" % os.path.basename(args.doc), results)
        if args.bindings:
            b_results, bound, info = check_bindings(args.bindings)
            print_results("BINDINGS CHECKS", b_results)
            print_delegation(bound, info)
            all_ok = all_ok and all(r.ok for r in b_results)
        else:
            print_delegation()

    print("RESULT: %s" % ("all executed checks PASS" if all_ok else "FAILURES present"))
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
