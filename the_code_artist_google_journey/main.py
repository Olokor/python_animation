"""Entry point. Render any chapter through this file so project imports resolve:

    manim -qh main.py DNSResolution

or build everything with:  python build.py

Manim only lists Scene classes *defined* in the file it's given, so each chapter
is re-declared here as a thin subclass of its implementation in scenes/.
"""

from scenes import (
    browser, conclusion, dns, http_request, networking, opening, rendering, response, security, servers,
)


class OpeningHook(opening.OpeningHook):
    pass


class BrowserNavigation(browser.BrowserNavigation):
    pass


class DNSResolution(dns.DNSResolution):
    pass


class InternetRouting(networking.InternetRouting):
    pass


class SecureConnection(security.SecureConnection):
    pass


class HTTPRequest(http_request.HTTPRequest):
    pass


class ServerInfrastructure(servers.ServerInfrastructure):
    pass


class HTTPResponse(response.HTTPResponse):
    pass


class BrowserRendering(rendering.BrowserRendering):
    pass


class FinalRecap(conclusion.FinalRecap):
    pass


SCENE_ORDER = [
    OpeningHook, BrowserNavigation, DNSResolution, InternetRouting, SecureConnection,
    HTTPRequest, ServerInfrastructure, HTTPResponse, BrowserRendering, FinalRecap,
]
