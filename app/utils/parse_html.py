from bs4 import BeautifulSoup

from .normalize_url import normalize_url


def parse_html(base_url: str, html: str):
    soup = BeautifulSoup(html, "html.parser")

    title = soup.title.string.strip() if soup.title and soup.title.string else ""

    links = []
    for a in soup.find_all("a", href=True):
        links.append(normalize_url(base_url, a["href"]))

    return title, links
