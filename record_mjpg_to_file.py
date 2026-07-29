#!/usr/bin/env python3

import time
from fractions import Fraction
from datetime import datetime

import av

INPUT_URL = "http://IP:11420"
OUTPUT_FILE = datetime.now().strftime("%Y-%m-%d_%H-%M-%S.mp4")

# High-resolution time base (microseconds)
TIME_BASE = Fraction(1, 1_000_000)


def main():
    # Open MJPEG stream
    input_container = av.open(INPUT_URL)

    video_stream = next(s for s in input_container.streams if s.type == "video")

    # Output container
    output_container = av.open(OUTPUT_FILE, mode="w")

    out_stream = output_container.add_stream("libx265")

    # Copy source properties
    out_stream.width = video_stream.codec_context.width
    out_stream.height = video_stream.codec_context.height
    out_stream.pix_fmt = "yuv420p"

    # Variable frame rate
    out_stream.time_base = TIME_BASE
    out_stream.codec_context.time_base = TIME_BASE

    # Encoder tuning
    out_stream.options = {
        "preset": "medium",
        "crf": "23",
    }

    start_time = None

    try:
        for packet in input_container.demux(video_stream):
            for frame in packet.decode():

                # Timestamp when the frame finished arriving/decoding.
                now = time.monotonic_ns()

                if start_time is None:
                    start_time = now

                elapsed_us = (now - start_time) // 1000

                # Convert to encoder pixel format.
                frame = frame.reformat(
                    width=out_stream.width,
                    height=out_stream.height,
                    format="yuv420p",
                )

                frame.time_base = TIME_BASE
                frame.pts = int(elapsed_us)

                for packet in out_stream.encode(frame):
                    output_container.mux(packet)

    finally:
        # Flush encoder
        for packet in out_stream.encode():
            output_container.mux(packet)

        output_container.close()
        input_container.close()


if __name__ == "__main__":
    main()