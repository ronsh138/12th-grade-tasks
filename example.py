import asyncio
import json
import os
import base64

BUFF_SIZE = 1024
PORT = 50005
IP = '127.0.0.1'

async def handle_client(reader, writer):
    try:

        data = await reader.read(BUFF_SIZE)  # Read up to 100 bytes
        message = data.decode()
        message = json.loads(message)
        addr = writer.get_extra_info('peername')

        print(f"Received {message} from {addr}")

        size = message["size"]
        file_name = message["file_name"]

        path = os.getcwd()
        path = path + "/Uploads"

        if not os.path.exists(path):
            os.makedirs(path)

        print("hello")

        data = ""
        t_data = ""
        recv_count = 0
        while recv_count < size:
            t_data = await reader.read(BUFF_SIZE)
            print("got it")
            t_data = t_data.decode("utf-8")
            t_data = json.loads(t_data)
            data += t_data["data"]
            recv_count += BUFF_SIZE - 13


        with open(path+f'/{file_name}', 'bw') as file:
            b64_bytes_to_decode = data.encode('utf-8')
            data = base64.b64decode(b64_bytes_to_decode)
            file.write(data)


        response = f"Hello, {message}!"
        writer.write(response.encode())
        await writer.drain()  # Ensure data is sent
    finally:
        writer.close()
        await writer.wait_closed()
        return


async def main():
    server = await asyncio.start_server(handle_client, IP, PORT)
    print(f"Server listening on {IP}:{PORT}")

    async with server:
        await server.serve_forever()


asyncio.run(main())