"""A stuck connection to t.me is replaced after a few failures in a row."""

import asyncio

import httpx

from dronevis.config import load_config
from dronevis.ingest import tme_web
from dronevis.ingest.tme_web import RESET_AFTER_FAILURES, TmeWebSource


def _timing_out(request):
    raise httpx.ConnectTimeout("")


def test_client_is_replaced_after_repeated_timeouts(monkeypatch):
    cfg = load_config()
    cfg.sources.request_delay = 0
    made = []

    def new_client(self):
        made.append(1)
        if len(made) == 1:                    # the first client is the stuck one
            return httpx.AsyncClient(transport=httpx.MockTransport(_timing_out))
        return httpx.AsyncClient(transport=httpx.MockTransport(
            lambda r: httpx.Response(200, text="<html></html>")))

    monkeypatch.setattr(TmeWebSource, "_new_client", new_client)

    async def run():
        src = TmeWebSource(cfg)
        for _ in range(RESET_AFTER_FAILURES):
            assert await src._page("kpszsu") == []
        assert len(made) == 2                 # replaced after the last failure
        await src._get(tme_web._BASE.format(channel="kpszsu"))   # the new one works
        assert src._failures == 0
        await src.aclose()

    asyncio.run(run())
