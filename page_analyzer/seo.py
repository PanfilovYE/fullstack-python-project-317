from bs4 import BeautifulSoup


def extract_seo(html: str) -> dict:
    soup = BeautifulSoup(html, 'html.parser')

    h1_tag = soup.find('h1')
    title_tag = soup.find('title')
    description_tag = soup.find('meta', attrs={'name': 'description'})

    def truncate(value):
        return value[:255] if value else None

    h1 = h1_tag.get_text(strip=True) if h1_tag else None
    title = title_tag.get_text(strip=True) if title_tag else None
    description = (
        description_tag.get('content') if description_tag else None
    )

    return {
        'h1': truncate(h1),
        'title': truncate(title),
        'description': truncate(description),
    }
