from page_analyzer.app import normalize_url


def test_normalize_lowercases_domain():
    assert normalize_url('https://HEXLET.io') == 'https://hexlet.io'


def test_normalize_lowercases_scheme_and_domain():
    assert normalize_url('HTTPS://HEXLET.IO') == 'https://hexlet.io'


def test_normalize_keeps_path_out():
    assert normalize_url('https://hexlet.io/path?query=1') == 'https://hexlet.io'
