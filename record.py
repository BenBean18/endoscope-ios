#!/usr/bin/env python3

import usb.core
import usb.util
import time
import cv2
import numpy as np
import av
from fractions import Fraction
from datetime import datetime

import socket, threading
# --- Configuration ---
HOST = '0.0.0.0'      # Listen on all network interfaces
PORT = 11420           # Target port for streaming
BOUNDARY = 'frame'    # Multipart boundary delimiter

VID = 0x3301
PID = 0x200a

dev = usb.core.find(idVendor=VID, idProduct=PID)

dev.reset()

if dev is None:
    raise RuntimeError("device not found")

for i in [0, 1]:
    try:
        if dev.is_kernel_driver_active(i):
            dev.detach_kernel_driver(i)
    except:
        pass

OUT = 0x01
INS = [0x81, 0x82]

dev.set_interface_altsetting(
    interface=1,
    alternate_setting=1
)

def read_once(timeout=1000):
    for ep in INS:
        try:
            data = bytes(dev.read(ep, 1048576, timeout=timeout))
            if data:
                # print("RX", hex(ep), data.hex())
                return data
        except usb.core.USBTimeoutError:
            pass

    return None


def send(data):
    print("TX", data.hex())
    n = dev.write(OUT, data, timeout=5000)
    print(" wrote", n)


iap_messages = ["ff 55 02 00 ee 10",
                "ff 5a 00 17 c0 dd 00 00 f3 01 7f ff ff 0b b8 05 dc 01 00 0a 00 01 d2",
                "ff 5a 00 10 40 de 00 0a 6f 40 40 00 06 aa 00 d0",
                "ff 5a 00 09 40 de 01 00 7f",
                "ff 5a 00 34 40 df 01 0a 49 40 40 00 2a aa 02 00 24 00 00 d2 bf 86 d8 d5 12 c3 21 cc 59 38 ca e9 45 5e b3 fe bd b8 08 fb 6c 08 d2 aa 0c 51 7c 11 c6 c5 5b 30",
                "ff 5a 00 09 40 df 02 00 7d",
                "ff 5a 00 10 40 e0 02 0a 6b 40 40 00 06 aa 05 cb",
                "ff 5a 00 10 40 e1 02 0a 6a 40 40 00 06 1d 00 5d",
                "ff 5a 00 09 40 e1 03 00 7a",
                "ff 5a 00 10 40 e2 03 0a 68 40 40 00 06 1d 02 5b",
                "ff 5a 00 09 40 e2 04 00 78",
                "ff 5a 00 09 40 e2 05 00 77",
                "ff 5a 00 15 40 e3 05 0a 60 40 40 00 0b ae 01 00 05 00 02 02 bd"]

for i in iap_messages:
    send(bytes.fromhex(i))

    resp = None

    for i in range(10):
        resp = read_once(50)

        if resp:
            break

    if resp is None:
        print(f"No response to {i}")
        break # iAP likely already initialized, continue

    time.sleep(0.01)

OUT = 0x02 # Switch to depstech protocol
INS = [0x82]

# handshake
send(bytes.fromhex("bb aa 05 00 00"))

resp = None

for i in range(20):
    resp = read_once(500)

    if resp:
        break

if resp is None:
    print("No response to 05")
    raise SystemExit

print("Got response to 05:", resp.hex())

# now command 06
send(bytes.fromhex("bb aa 06 00 00"))

# collect anything that comes back
end = time.time() + 10

i = 0

start = time.time()
frames = 0

# 1. Setup output container and video stream
output_filename = datetime.now().strftime("%Y-%m-%d_%H-%M-%S.mp4")
container = av.open(output_filename, mode="w")

# Use H.264 codec for universal compatibility
stream = container.add_stream("libx264")
stream.width = 1280
stream.height = 720
stream.pix_fmt = "yuv420p"

# 2. Crucial: Define the time base (e.g., 1 millisecond precision)
# This dictates how timestamps are scaled inside the container
stream.codec_context.time_base = Fraction(1, 1000)

start = time.time()


server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind((HOST, PORT))
server_socket.listen(5)

frame_avail = False
latest_frame = None

def server_thread():
    while True:
        # Wait for a browser/client connection
        client_socket, client_addr = server_socket.accept()
        print(f"Connection accepted from: {client_addr}")
        
        try:
            # 1. Read incoming request data (browser handshake)
            request = client_socket.recv(1024).decode('utf-8')
            if not request:
                continue

            # 2. Send the essential MJPEG HTTP container headers
            http_header = (
                "HTTP/1.1 200 OK\r\n"
                "Connection: close\r\n"
                "Max-Age: 0\r\n"
                "Expires: 0\r\n"
                "Cache-Control: no-store, no-cache, must-revalidate, pre-check=0, post-check=0, max-age=0\r\n"
                "Pragma: no-cache\r\n"
                f"Content-Type: multipart/x-mixed-replace; boundary={BOUNDARY}\r\n"
                "\r\n"
            )
            client_socket.sendall(http_header.encode('utf-8'))

            # 3. Stream frames continuously to the active client
            while True:
                while not frame_avail:
                    time.sleep(0.001)

                # Downscale or optimize resolution if network bandwidth is limited
                # frame = cv2.resize(frame, (640, 480))

                jpeg_bytes = latest_frame

                # 4. Construct the frame header with length tracking
                frame_header = (
                    f"--{BOUNDARY}\r\n"
                    "Content-Type: image/jpeg\r\n"
                    f"Content-Length: {len(jpeg_bytes)}\r\n"
                    "\r\n"
                )

                # 5. Push headers and payload through the TCP socket pipe
                client_socket.sendall(frame_header.encode('utf-8'))
                client_socket.sendall(jpeg_bytes)
                client_socket.sendall(b"\r\n")

                # Regulate frame rate (~30 FPS) to maintain stability
                time.sleep(0.01)

        except (ConnectionResetError, BrokenPipeError):
            print(f"Client {client_addr} disconnected.")
        finally:
            client_socket.close()

t = threading.Thread(target=server_thread)
t.start()




while True:
    try:
        data = read_once(1000)

        if data:
            print("DATA", len(data))
        
        t = time.time() - start

        # Camera header appears every 0x200 and is 0xB (12) long, aka it appears every 512 bytes and is 12 bytes long.
        current_idx = 0
        for _ in range(len(data) // 500):
            data = data[:current_idx] + data[current_idx+12:]
            current_idx += 500

        if len(data) > 100:
            try:
                a = data.find(b'\xff\xd8')
                b = data.find(b'\xff\xd9')
                if a != -1 and b != -1:
                    jpg = data[a:b+2]
                    i = cv2.imdecode(np.frombuffer(jpg, dtype=np.uint8), cv2.IMREAD_COLOR)
                    # cv2.imshow('img.jpg', i)
                    # if cv2.waitKey(1) == ord('s'):
                    #     print("Hi")
                    #     send(bytes.fromhex("bb aa 0b 03 00 01 08 00")) # switch camera

                    latest_frame = jpg
                    frame_avail = True

                    # Convert the numpy array to a PyAV VideoFrame
                    frame = av.VideoFrame.from_ndarray(i, format="bgr24")

                    # 4. Map the physical time (seconds) to container PTS units
                    # Formula: seconds / time_base
                    pts_units = t / stream.codec_context.time_base
                    frame.pts = int(round(pts_units))

                    # Encode the frame into packets and write to container
                    for packet in stream.encode(frame):
                        container.mux(packet)
                    
                    frames += 1
            except KeyboardInterrupt:
                # 5. Flush any remaining buffered packets in the encoder
                for packet in stream.encode():
                    container.mux(packet)

                # Close the container to finalize file metadata
                container.close()

                exit()
            except Exception as e:
                print(e)
                continue
    except KeyboardInterrupt:
        print(f"EXITING: KeyboardInterrupt")
        # 5. Flush any remaining buffered packets in the encoder
        for packet in stream.encode():
            container.mux(packet)

        # Close the container to finalize file metadata
        container.close()

        exit()
    except Exception as e:
        print(f"EXITING: {e}")
        # 5. Flush any remaining buffered packets in the encoder
        for packet in stream.encode():
            container.mux(packet)

        # Close the container to finalize file metadata
        container.close()

        exit()
    except:
        print(f"EXITING")
        # 5. Flush any remaining buffered packets in the encoder
        for packet in stream.encode():
            container.mux(packet)

        # Close the container to finalize file metadata
        container.close()

        exit()
    
    i += 1