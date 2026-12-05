import asyncio

import asyncpg

from app.config import get_settings


async def main() -> None:
    c = await asyncpg.connect(get_settings().database_url)
    print("queue  ", [tuple(r) for r in await c.fetch(
        "select tier,status,count(*) from scan_queue group by 1,2 order by 1,2")])
    print("results", await c.fetchval("select count(*) from scan_results"),
          await c.fetchval("select max(scanned_at) from scan_results"))
    print("ledger ", await c.fetchval("select count(*) from scan_ledger"),
          "scanned:", await c.fetchval("select count(*) from scan_ledger where last_scanned is not null"))
    print("errors ", [tuple(r) for r in await c.fetch(
        "select left(last_error,120), count(*) from scan_queue where status='error' "
        "group by 1 order by 2 desc limit 5")])
    print("db     ", await c.fetchval("select current_database()"),
          await c.fetchval("select inet_server_addr()::text"))


asyncio.run(main())
