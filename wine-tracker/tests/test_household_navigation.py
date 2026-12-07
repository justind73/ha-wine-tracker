"""Parent navigation must escape ingress without changing access or app links."""
from html.parser import HTMLParser

import pytest
import app as wine_app


class Navigation(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.headings = 0

    def handle_starttag(self, tag, attrs):
        if tag == "h1":
            self.headings += 1
        if tag == "a":
            self.links.append(dict(attrs))


@pytest.mark.parametrize("path", ["/", "/timeline", "/stats", "/chat"])
def test_parent_return_and_app_navigation_for_signed_in_family(client, monkeypatch, path):
    monkeypatch.setattr(wine_app, "HA_INGRESS_ONLY", True)
    monkeypatch.setattr(wine_app, "_is_ai_configured", lambda options: True)
    ingress = "/api/hassio_ingress/test-prefix"
    response = client.get(path, headers={"X-Ingress-Path": ingress, "X-Remote-User-Id": "family-user"},
                          environ_overrides={"REMOTE_ADDR": "172.30.32.2"})
    assert response.status_code == 200
    parsed = Navigation()
    parsed.feed(response.get_data(as_text=True))
    assert parsed.headings == 1
    home = [link for link in parsed.links if link.get("class") == "household-home"]
    assert len(home) == 1
    assert home[0]["href"] == "/dashboard-number-9/home"
    assert home[0]["target"] == "_top"
    assert any(link.get("href") == ingress + "/" for link in parsed.links)
    assert any(link.get("href") == ingress + "/timeline" for link in parsed.links)
    assert any(link.get("href") == ingress + "/stats" for link in parsed.links)
    # A link must not accidentally broaden ingress access.
    assert client.get(path, headers={"X-Ingress-Path": ingress}).status_code == 403


def test_standalone_does_not_link_to_a_nonexistent_ha_parent(client):
    response = client.get("/")
    parsed = Navigation()
    parsed.feed(response.get_data(as_text=True))
    assert parsed.headings == 1
    assert not any(link.get("class") == "household-home" for link in parsed.links)


def test_disabled_ai_keeps_chat_redirect(client):
    response = client.get("/chat", headers={"X-Ingress-Path": "/api/hassio_ingress/test-prefix"})
    assert response.status_code == 302
    assert response.headers["Location"] == "/api/hassio_ingress/test-prefix/"
