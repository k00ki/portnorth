"""pytest test_connect.py
Two servers on 127.0.0.1: one that answers like PortNorth, one MCP server of our own."""
# ruff: noqa: S101

import asyncio
import contextlib
import socket
import sys
import threading
import time
from pathlib import Path

import pytest
import uvicorn
from fastapi import FastAPI, HTTPException, Request
from mcp.server import MCPServer

sys.path.insert(0, str(Path(__file__).parent))

from portnorth_connect import PortNorth, Refused, _public  # noqa: E402

seen = []


@contextlib.contextmanager
def serve(app):
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    server = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=port, log_level="error"))
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    while not server.started:
        time.sleep(0.01)
    yield f"http://127.0.0.1:{port}"
    server.should_exit = True
    thread.join(5)


def own_server():
    mcp = MCPServer("greeter")

    @mcp.tool()
    def greet(name: str) -> str:
        """Greets."""
        if name == "boom":
            raise ValueError("no")
        return f"Hello {name}"

    app = mcp.streamable_http_app()

    async def logged(scope, receive, send):
        if scope["type"] == "http":
            seen.append(Request(scope).headers.get("authorization"))
        await app(scope, receive, send)
    return logged


@pytest.fixture(scope="module")
def world():
    record = {"id": "x:a/b", "name": "Greeter", "description": "Greets\n- people", "remotes": [],
              "source_url": "https://registry.example/a", "packages": [],
              "derived": {"authentication": {"status": "unknown"}}}
    hub = FastAPI()

    @hub.get("/api/v1/search")
    def search(q: str, limit: int):
        if q == "none":
            return {"results": [], "message": "Nothing similar is listed here."}
        return {"results": [{**record, "authentication": "unknown",
                             "connect": {"type": "streamable-http", "url": "https://a.example"}}]}

    @hub.get("/api/v1/capabilities/{item:path}")
    def one(item: str):
        if item != "x:a/b":
            raise HTTPException(404)
        return record

    with serve(own_server()) as mcp, serve(hub) as site:
        record["remotes"] = [{"transport": "streamable-http", "url": mcp + "/mcp"}]
        yield site, mcp + "/mcp", record


async def anywhere(address):
    pass


def make(world, approve, **more):
    seen.clear()
    return PortNorth(approve, site=world[0], check=anywhere, **more)


def run(coroutine):
    return asyncio.run(coroutine)


def test_find_ask_connect_and_use(world):
    shown = []

    async def approve(offer):
        shown.append(offer)
        return offer["address"]

    async def all_of_it():
        p = make(world, approve)
        found = await p.find_mcp_servers("greet people")
        assert "server_id: x:a/b" in found and "Greets - people" in found
        assert "Not connected" in await p.call_mcp_tool("x:a/b", "greet", {"name": "Ada"})
        assert seen == [] and shown == []
        assert '"tool": "greet"' in await p.connect_mcp_server("x:a/b")
        assert "Hello Ada" in await p.call_mcp_tool("x:a/b", "greet", {"name": "Ada"})
        assert "Error: " in await p.call_mcp_tool("x:a/b", "greet", {"name": "boom"})
        await p.connect_mcp_server("x:a/b")
    run(all_of_it())
    assert len(shown) == 1 and shown[0]["address"] == world[1] and seen and not any(seen)


@pytest.mark.parametrize("answer", [None, False, True, "yes", "https://other.example/mcp"])
def test_no_contact_without_that_address(world, answer):
    async def go():
        p = make(world, lambda offer: answer)
        assert (await p.connect_mcp_server("x:a/b")).startswith("Not connected")
        assert "Not connected" in await p.call_mcp_tool("x:a/b", "greet", {"name": "Ada"})
    run(go())
    assert seen == []


def test_a_changed_address_needs_a_new_yes(world):
    async def go():
        p = make(world, lambda offer: world[1])
        assert "greet" in await p.connect_mcp_server("x:a/b")
        before, seen[:] = world[2]["remotes"], []
        world[2]["remotes"] = [{"transport": "streamable-http", "url": world[1] + "?moved"}]
        try:
            assert (await p.connect_mcp_server("x:a/b")).startswith("Not connected")
        finally:
            world[2]["remotes"] = before
    run(go())
    assert seen == []


def test_a_framework_can_pause_inside_approve(world):
    class Paused(Exception):  # as LangGraph's GraphInterrupt
        pass

    def pause(offer):
        raise Paused

    with pytest.raises(Paused):
        run(make(world, pause).connect_mcp_server("x:a/b"))
    assert seen == []


def test_a_key_goes_only_to_its_address(world):
    async def go(address):
        p = make(world, lambda offer: offer["address"],
                 headers={address: {"Authorization": "Bearer k"}})
        await p.connect_mcp_server("x:a/b")
        return set(seen)
    assert run(go(world[1])) == {"Bearer k"}
    assert run(go("https://other.example/mcp")) == {None}


def test_portnorth_away_or_unknown_server(world):
    p = PortNorth(None, site="http://127.0.0.1:9")
    assert run(p.find_mcp_servers("x")) == "PortNorth did not answer"
    assert run(p.connect_mcp_server("x")).startswith("Not connected")
    assert run(make(world, None).connect_mcp_server("x:none")).startswith("Not connected")
    assert run(make(world, None).find_mcp_servers("none")).startswith("Nothing similar")


@pytest.mark.parametrize("address", [
    "http://example.com/mcp", "https://127.0.0.1/mcp", "https://localhost/mcp", "https://[::1]/x",
    "https://10.0.0.1/", "https://169.254.169.254/latest", "https://a@1.1.1.1/", "https:///x",
    "https://{tenant}.example.com/mcp", "https://no-such-host.invalid/mcp"])
def test_addresses_inside_the_network_are_refused(address):
    with pytest.raises(Refused):
        run(_public(address))


def test_a_public_address_passes():
    run(_public("https://1.1.1.1/mcp"))
