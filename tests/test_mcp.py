import asyncio
import json

import psycopg
import pytest

from helpdesk.agent import mcp_client
from helpdesk.mcp_server import DB_URL

try:
    psycopg.connect(DB_URL, connect_timeout=3).close()
except psycopg.OperationalError:
    pytest.skip("postgres is not running, start it with docker compose up -d", allow_module_level=True)


def raw_call(name, **args):
    async def run():
        tools = {t.name: t for t in await mcp_client().get_tools()}
        return await tools[name].ainvoke(args)

    return asyncio.run(run())


def call(name, **args):
    # adapter returns a list of content blocks, one per row
    return [json.loads(block["text"]) for block in raw_call(name, **args)]


def test_lists_tools():
    tools = asyncio.run(mcp_client().get_tools())
    assert {t.name for t in tools} == {"get_employee", "get_leave_balance", "list_tickets", "list_assets"}


def test_leave_balance_e102():
    rows = call("get_leave_balance", employee_id="E102")
    left = {r["leave_type"]: r["remaining_days"] for r in rows}
    assert left == {"casual": 3, "earned": 15, "sick": 8}


def test_tickets_e102():
    rows = call("list_tickets", employee_id="E102")
    assert [r["status"] for r in rows] == ["open", "closed"]


def test_unknown_employee_returns_nothing():
    assert call("get_leave_balance", employee_id="E999") == []


def test_bad_employee_id_is_rejected():
    out = raw_call("get_leave_balance", employee_id="E102' OR '1'='1")
    assert "employee_id should look like E102" in out[0]["text"]
