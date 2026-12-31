"""Local HTTP request boundary; no application state, permissions or endpoint list.

This is browser request isolation, not authentication of a human or local process.
Only exact public static GET/HEAD resources are exempt. Every other current or
future route/method must establish the same local request identity before dispatch.
"""
from urllib.parse import urlsplit


def allows_request(method, target, headers, peer, port, *, public_static=()):
    """Fail closed on absent, ambiguous or untrusted protected-request evidence."""
    try:
        if type(method) is not str or type(target) is not str or not target.startswith('/'):
            return False
        parsed = urlsplit(target)
        if parsed.scheme or parsed.netloc or parsed.fragment:
            return False
        path = parsed.path
        resource = '/index.html' if path == '/' else path
        api = path == '/api' or path.startswith('/api/')
        if method in ('GET', 'HEAD') and not api and resource in public_static:
            return True
        if peer not in ('127.0.0.1', '::1') or type(port) is not int or not 1 <= port <= 65535:
            return False
        hosts = headers.get_all('Host', [])
        origins = headers.get_all('Origin', [])
        sites = headers.get_all('Sec-Fetch-Site', [])
        if (len(hosts) != 1 or hosts[0] not in (f'127.0.0.1:{port}', f'localhost:{port}')
                or len(origins) > 1 or len(sites) > 1):
            return False
        if sites and sites[0] not in ('same-origin', 'none'):
            return False
        expected_origin = f'http://{hosts[0]}'
        if origins:
            return origins[0] == expected_origin
        return method in ('GET', 'HEAD')
    except (AttributeError, TypeError, ValueError):
        return False
