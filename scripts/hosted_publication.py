"""Website-only checks for the *public* WELP 1.12.0 Hosted derivative and verifier result.

The trusted publisher runs WELP offline against the private originals before
publication. This consumer binds only the frozen public bytes, authority
receipts and verification output; hashes alone do not prove provider execution.
"""
from copy import deepcopy
import hashlib
import json
import re

SCHEMA = "welp.hosted-public-export/2"
METHODS = {
    "hosted-baseline": ("hosted-baseline/1", 58),
    "hosted-advanced-coding": ("hosted-coding-advanced/1", 3),
    "hosted-advanced-reasoning": ("hosted-reasoning-advanced/1", 3),
    "hosted-advanced-long-context": ("hosted-long-context-advanced/1", 4),
}
FIXTURES = dict(zip(METHODS, (
    "06e8683999a6d44ed54fa8e2386d05a12551f702cf2d0ad43b0c4e5a4baa2d3c",
    "5cde6f52b7d584e861fd56ad4215f3963b57440c324ec3e7b841c509efbf91d8",
    "1c63e9e55c9600b94fc678118f9faffbc559a4baa717eb904d06c717a9c84606",
    "6a17c6fc7a08ada74ef42778a925ab4f5ba1db7a71b7c0733fdbffa715e91d29",
)))

def sha(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()

def is_sha(value):
    return isinstance(value, str) and bool(re.fullmatch(r"[0-9a-f]{64}", value))

def content_sha(export):
    content = deepcopy(export)
    for key in ("schema", "disposition", "publication_state", "derivative_content_sha256",
                "derivative_envelope_sha256", "scientific_acceptance", "disclosure_authorization",
                "section_acceptances", "section_disclosures", "combined_disclosure_authorization"):
        content.pop(key, None)
    attribution = content.get("implementation_attribution") or {}
    attribution.pop("verified_by", None)
    attribution.pop("derivative_prepared_by", None)
    return sha(content)

def envelope_sha(export):
    payload = {k: export.get(k) for k in ("schema", "disposition", "publication_state", "derivative_content_sha256")}
    payload["original_derivative_prepared_by"] = export["implementation_attribution"]["derivative_prepared_by"]
    for key in ("scientific_acceptance", "disclosure_authorization", "section_acceptances",
                "section_disclosures", "combined_disclosure_authorization"):
        payload[key + "_sha256"] = sha(export[key]) if export.get(key) is not None else None
    return sha(payload)

def validate(raw, receipt, entry):
    """Reject held/synthetic/unbound public records before projection or rendering."""
    export = json.loads(raw)
    def require(condition, reason):
        if not condition:
            raise ValueError("Hosted publication: " + reason)
    require(export.get("schema") == SCHEMA and export.get("evidence_kind") == "HOSTED_API"
            and export.get("synthetic") is False, "not authentic Hosted export/2")
    require(export.get("disposition") == export.get("publication_state") == "PUBLICATION_READY",
            "derivative is not PUBLICATION_READY")
    require(entry.get("publication_state") == "published", "registry event is not published")
    require(isinstance(receipt, dict) and receipt.get("verified") is True
            and receipt.get("schema") == SCHEMA
            and receipt.get("disposition") == receipt.get("publication_state") == "PUBLICATION_READY"
            and receipt.get("synthetic") is not True, "missing successful public WELP verifier receipt")
    sections = export.get("hosted_sections")
    require(isinstance(sections, list) and bool(sections), "missing section inventory")
    names = [s.get("section") for s in sections]
    require(all(n in METHODS for n in names) and len(set(names)) == len(names)
            and names == [n for n in METHODS if n in names], "invalid ordered section inventory")
    require(entry.get("profile_id") in {s.get("profile_id") for s in sections},
            "registry profile does not belong to derivative")
    manifests = {}
    for s in sections:
        name = s["section"]
        method, denominator = METHODS[name]
        require(s.get("methodology") == method and is_sha(s.get("manifest_sha256"))
                and s.get("fixture_sha256") == FIXTURES[name], "invalid section method or frozen fixture identity")
        manifests[name] = s["manifest_sha256"]
        if name == "hosted-baseline":
            require((s.get("capability_totals") or {}).get("capability_identities") == denominator
                    and (s.get("performance_totals") or {}).get("workloads") == 2,
                    "incorrect baseline capability/workload inventory")
        else:
            require((s.get("totals") or {}).get("planned") == denominator,
                    "incorrect independent Advanced denominator")
    combined = export.get("export_mode") == "COMBINED_MULTI_SECTION"
    require(combined or len(sections) == 1, "multi-section derivative needs combined export")
    individual_authority = not combined
    expected_authority_content = export.get("derivative_content_sha256")
    if combined:
        require(export.get("included_sections") == names and receipt.get("included_sections") == names
                and receipt.get("export_mode") == "COMBINED_MULTI_SECTION",
                "combined verification inventory mismatch")
        accepts = export.get("section_acceptances") or {}
        if len(sections) > 1 or export.get("combined_disclosure_authorization"):
            disclosure = export.get("combined_disclosure_authorization") or {}
            require(disclosure.get("authorization_mode") == "COMBINED_MULTI_SECTION"
                    and disclosure.get("included_sections") == names
                    and disclosure.get("section_acceptance_sha256s") == {n: sha(accepts[n]) for n in names if n in accepts},
                    "missing exact combined disclosure")
        else:
            disclosure = (export.get("section_disclosures") or {}).get(names[0], {})
            individual_authority = True
            expected_authority_content = sections[0].get("section_derivative_content_sha256")
    else:
        require(export.get("methodology") == sections[0]["methodology"], "single section mismatch")
        if names[0] != "hosted-baseline":
            require(receipt.get("section") == names[0], "advanced verification section mismatch")
        accepts = {names[0]: export.get("scientific_acceptance") or {}}
        disclosure = export.get("disclosure_authorization") or {}
    require(set(accepts) == set(names), "section acceptance inventory mismatch")
    for name in names:
        acc = accepts[name]
        section = sections[names.index(name)]
        bound = (acc.get("accepted_sections") or {}).get(name, {})
        subject = acc.get("subject") or {}
        model = export.get("model") or {}
        reasoning = export.get("reasoning") or {}
        require(subject.get("provider_id") == (export.get("provider") or {}).get("id")
                and subject.get("model_key") == model.get("model_key")
                and subject.get("requested_model_id") == model.get("requested_model_id")
                and subject.get("reasoning_arm") == reasoning.get("arm")
                and (subject.get("reasoning_controls") or {}) == (reasoning.get("controls") or {}),
                "acceptance subject disagrees with the public deployment")
        require(acc.get("schema") == "welp-hosted-scientific-acceptance/1"
                and acc.get("decision") == "HUMAN_ACCEPTED"
                and acc.get("profile_id") == section.get("profile_id")
                and acc.get("profile_revision") == section.get("profile_revision")
                and bound.get("manifest_sha256") == manifests[name]
                and bound.get("fixture_sha256") == section.get("fixture_sha256")
                and bound.get("methodology") == section.get("methodology"),
                "acceptance does not bind section evidence")
    require(disclosure.get("schema") == "welp-hosted-disclosure-authorization/1"
            and disclosure.get("decision") == "DISCLOSURE_AUTHORIZED"
            and disclosure.get("authorized_sections") == manifests
            and disclosure.get("proposed_derivative_sha256") == expected_authority_content
            and is_sha(expected_authority_content)
            and is_sha(disclosure.get("authorization_source_sha256"))
            and (disclosure.get("rights_review") or {}).get("status") in {"CLEARED", "CLEARED_WITH_RESTRICTIONS"},
            "disclosure does not bind exact content, rights and section manifests")
    if individual_authority:
        require(disclosure.get("acceptance_receipt_sha256") == sha(accepts[names[0]]),
                "disclosure acceptance mismatch")
    if not individual_authority:
        require(disclosure.get("acceptance_receipt_sha256") == sha({n: sha(accepts[n]) for n in names}),
                "combined acceptance digest mismatch")
    require(content_sha(export) == export.get("derivative_content_sha256")
            and envelope_sha(export) == export.get("derivative_envelope_sha256"),
            "derivative content or envelope digest mismatch")
    require(receipt.get("derivative_file_sha256") == hashlib.sha256(raw).hexdigest()
            and receipt.get("derivative_content_sha256") == export["derivative_content_sha256"]
            and receipt.get("derivative_envelope_sha256") == export["derivative_envelope_sha256"]
            and receipt.get("original_derivative_prepared_by") == export["implementation_attribution"]["derivative_prepared_by"],
            "verifier receipt does not bind exact public derivative")
    preparer = export["implementation_attribution"]["derivative_prepared_by"]
    require(is_sha(preparer.get("source_sha256")) and is_sha(preparer.get("fixtures_sha256"))
            and preparer.get("exporter_schema") == SCHEMA and bool(preparer.get("prepared_utc"))
            and bool(preparer.get("attribution_class")), "original exporter identity missing")
    verifier = receipt.get("verified_by") or {}
    require(is_sha(verifier.get("source_sha256")) and is_sha(verifier.get("fixtures_sha256"))
            and bool(verifier.get("attribution_class")), "verifier implementation identity missing")
    return export
