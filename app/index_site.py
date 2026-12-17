import asyncio

from app.services.indexer import rebuild_site_index


async def main() -> None:
    count = await rebuild_site_index()
    print(f"Indexed {count} content chunks")


if __name__ == "__main__":
    asyncio.run(main())