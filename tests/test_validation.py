from fastapi.testclient import TestClient

from page_analyzer import app

client = TestClient(app)


def test_empty_url_shows_one_error():
    response = client.post('/urls', data={'url': ''})
    assert response.status_code == 422
    assert 'URL обязателен' in response.text
    assert 'Некорректный URL' not in response.text


def test_invalid_url_shows_error():
    response = client.post('/urls', data={'url': 'abc'})
    assert response.status_code == 422
    assert 'Некорректный URL' in response.text


def test_too_long_url_shows_error():
    long_url = 'https://example.com/' + 'a' * 300
    response = client.post('/urls', data={'url': long_url})
    assert response.status_code == 422
    assert 'URL длиннее 255 символов' in response.text
