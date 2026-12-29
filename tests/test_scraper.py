from scraper import parse_page

HTML = """
<article class="product_pod">
  <p class="star-rating Three"></p>
  <h3><a href="a.html" title="Sample">Sample</a></h3>
  <p class="price_color">£51.77</p>
  <p class="availability">In stock</p>
</article>
"""


def test_parse_page():
    assert parse_page(HTML, "https://example.com/") == [{
        "title": "Sample",
        "price_gbp": 51.77,
        "rating": "Three",
        "in_stock": True,
        "url": "https://example.com/a.html",
    }]
