#!/usr/bin/env python3

import asyncio
from websockets.asyncio.server import serve

connected_clients = []


async def echo(websocket):
    async for message in websocket:
        if not message.isspace() and not len(message) == 0:
            await websocket.send("U:" + message)
            connected_clients.append(websocket)
        else:
            message = "ERR:EMPTY"
            await websocket.send(message)


async def main():
    server = await serve(echo, "127.0.0.1", 8765)
    await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(main())
