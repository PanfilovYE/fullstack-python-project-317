from page_analyzer.seo import extract_seo


def test_extract_seo_full():
    html = (
        '<html><head><title>Test Title</title>'
        '<meta name="description" content="Test Description">'
        '</head><body><h1>Test H1</h1></body></html>'
    )
    result = extract_seo(html)
    assert result['h1'] == 'Test H1'
    assert result['title'] == 'Test Title'
    assert result['description'] == 'Test Description'


def test_extract_seo_empty():
    html = '<html><body></body></html>'
    result = extract_seo(html)
    assert result['h1'] is None
    assert result['title'] is None
    assert result['description'] is None
