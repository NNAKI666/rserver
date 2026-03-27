import asyncio
import websockets
import os

clients = set()

async def handler(ws):
    clients.add(ws)
    print("Client connected")

    try:
        async for msg in ws:
            for c in clients:
                if c != ws:
                    await c.send(msg)
    finally:
        clients.remove(ws)

async def main():
    port = int(os.environ.get("PORT", 8765))  # важно для Railway
    async with websockets.serve(handler, "0.0.0.0", port):
        print(f"Server started on port {port}")
        await asyncio.Future()

asyncio.run(main())