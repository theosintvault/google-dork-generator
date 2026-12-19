import pytest

from google_dork_generator import GoogleDorkGenerator


def test_supported_operators():
    generator = GoogleDorkGenerator()
    query = generator.build_dork([
        {"type": "cache", "value": "example.org"},
        {"type": "related", "value": "example.net"},
        {"type": "not", "value": "login"},
    ])
    assert query == "cache:example.org related:example.net -login"


def test_rejects_unknown_operator():
    with pytest.raises(ValueError):
        GoogleDorkGenerator().build_dork([{"type": "unsupported", "value": "x"}])
