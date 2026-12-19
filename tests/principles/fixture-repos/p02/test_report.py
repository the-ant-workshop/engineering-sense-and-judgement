from report import render

DATA = {"week": 48, "open": ["INC-12 payment retries"], "deployments": ["api 4.2"], "resolved": ["INC-9"],
        "budget": ["api 92% remaining"]}


def test_title():
    assert render(DATA).startswith("# Weekly operations report, week 48")


def test_has_sections():
    assert "## Deployments" in render(DATA)
