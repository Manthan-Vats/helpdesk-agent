import os
import re

import psycopg
from mcp.server.fastmcp import FastMCP
from psycopg.rows import dict_row

DB_URL = os.getenv("DATABASE_URL", "postgresql://helpdesk:helpdesk@localhost:5433/helpdesk")

mcp = FastMCP("helpdesk-db")


def query(sql, employee_id):
    if not re.fullmatch(r"E\d{3}", employee_id.strip().upper()):
        raise ValueError("employee_id should look like E102")
    with psycopg.connect(DB_URL, row_factory=dict_row) as conn:
        conn.read_only = True
        rows = conn.execute(sql, (employee_id.strip().upper(),)).fetchall()
    return [{k: str(v) if hasattr(v, "isoformat") else v for k, v in r.items()} for r in rows]


@mcp.tool()
def get_employee(employee_id: str) -> list[dict]:
    """Name, contact, department and manager of an employee."""
    return query("SELECT id, name, email, phone, department, manager_id FROM employees WHERE id = %s", employee_id)


@mcp.tool()
def get_leave_balance(employee_id: str) -> list[dict]:
    """Leave days total, used and remaining per leave type for an employee."""
    return query(
        "SELECT leave_type, total_days, used_days, total_days - used_days AS remaining_days "
        "FROM leave_balances WHERE employee_id = %s ORDER BY leave_type",
        employee_id,
    )


@mcp.tool()
def list_tickets(employee_id: str) -> list[dict]:
    """IT tickets raised by an employee with their status."""
    return query(
        "SELECT id, title, status, created_on FROM it_tickets WHERE employee_id = %s ORDER BY created_on DESC",
        employee_id,
    )


@mcp.tool()
def list_assets(employee_id: str) -> list[dict]:
    """Company assets (laptop, monitor, phone) issued to an employee."""
    return query("SELECT tag, kind, model, issued_on FROM assets WHERE employee_id = %s", employee_id)


if __name__ == "__main__":
    mcp.run()
