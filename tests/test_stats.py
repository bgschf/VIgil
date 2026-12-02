from scanner.models import CATEGORY_KEYS
from scanner.stats import compute_stats


def report(status, summary=None, rule_ids=()):
    full = {key: 0 for key in CATEGORY_KEYS}
    full.update(summary or {})
    return {"status": status, "summary": full, "findings": [{"rule_id": r} for r in rule_ids]}


def test_compute_stats_counts():
    reports = [
        report("analyzed"),                                                  # only informational findings
        report("analyzed", {"assets": 2, "keywords": 1}),
        report("analyzed", {"dmca": 1}, rule_ids=["DMCA-PARENT"]),
        report("unavailable", {"dmca": 1}, rule_ids=["DMCA-REPO"]),
        report("unavailable"),
        report("error"),
    ]
    s = compute_stats(reports)
    assert s["total"] == 6
    assert (s["analyzed"], s["unavailable"], s["error"]) == (3, 2, 1)
    assert (s["no_findings"], s["with_findings"]) == (1, 2)
    assert s["by_category"] == {"license": 0, "dmca": 1, "assets": 1, "circumvention": 0, "vendor": 0, "keywords": 1}
    assert s["dmca_mentioned"] == 2
    assert s["unavailable_with_dmca"] == 1


def test_compute_stats_empty():
    s = compute_stats([])
    assert s["total"] == 0 and s["analyzed"] == 0 and s["with_findings"] == 0
    assert set(s["by_category"]) == set(CATEGORY_KEYS)


def test_owner_mention_alone_is_not_counted_as_dmca_mention():
    s = compute_stats([report("analyzed", {"dmca": 1}, rule_ids=["DMCA-OWNER"])])
    assert s["dmca_mentioned"] == 0
