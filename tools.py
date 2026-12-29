import requests
from bs4 import BeautifulSoup
from crewai.tools import tool


@tool("Lightweight Website Auditor")
def audit_website(url: str) -> str:
    """Fetches a URL and extracts key technical SEO, HTML, and content signals."""
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        res = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(res.text, "html.parser")

        title = soup.title.string.strip() if soup.title and soup.title.string else "MISSING"
        meta_desc = soup.find("meta", attrs={"name": "description"})
        desc = meta_desc["content"].strip() if meta_desc and meta_desc.get("content") else "MISSING"
        h1s = [h.get_text(strip=True) for h in soup.find_all("h1")]
        images_no_alt = len([img for img in soup.find_all("img") if not img.get("alt")])
        canonical = soup.find("link", attrs={"rel": "canonical"})
        canonical_url = canonical["href"] if canonical and canonical.get("href") else "MISSING"

        # Trim body text to ~2,500 chars to save tokens
        body_text = " ".join(soup.get_text(separator=" ").split())[:2500]

        return f"""
        URL: {url}
        HTTP Status: {res.status_code}
        Title Tag: {title}
        Meta Description: {desc}
        Canonical Tag: {canonical_url}
        H1 Tags: {h1s}
        Images Missing Alt Text: {images_no_alt}
        Page Text Preview: {body_text}
        """
    except Exception as e:
        return f"Error auditing {url}: {str(e)}"
