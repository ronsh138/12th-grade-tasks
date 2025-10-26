import asyncio
import json
import os
from os.path import isfile
import base64
BUFF_SIZE = 1024


async def tcp_client():
    reader, writer = await asyncio.open_connection('127.0.0.1', 50005)
    file_name = input("file to send: ")

    if not isfile(file_name):
        print("write an actual file name")
        return

    with open(file_name, 'rb') as file:
        binary_content = file.read()
        base64_bytes = base64.b64encode(binary_content)
        data = base64_bytes.decode('utf-8')

    size = os.path.getsize(file_name)
    t = {"file_name": file_name, "size": size}
    t = json.dumps(t)
    writer.write(t.encode())
    await writer.drain()

    data_to_send = list(data[i:i + BUFF_SIZE - 13] for i in range(0, len(data), BUFF_SIZE - 13))

    for chunk in data_to_send:
        data = {"data": chunk}
        data = json.dumps(data).encode("utf-8")
        writer.write(data)
        await writer.drain()

    data = await reader.read(BUFF_SIZE)
    print(f"Received: {data.decode()}")

    writer.close()
    await writer.wait_closed()

asyncio.run(tcp_client())