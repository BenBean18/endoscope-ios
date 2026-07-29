#!/usr/bin/env python3

import time
from fractions import Fraction
from datetime import datetime

import av

INPUT_URL = "http://IP:11420"

# One hour in microseconds
SEGMENT_DURATION_US = 60 * 60 * 1_000_000

# High-resolution time base (microseconds)
TIME_BASE = Fraction(1, 1_000_000)


def create_output(video_stream):
    filename = datetime.now().strftime("%Y-%m-%d_%H-%M-%S.mp4")

    container = av.open(filename, mode="w")

    stream = container.add_stream("libx265")

    stream.width = video_stream.codec_context.width
    stream.height = video_stream.codec_context.height
    stream.pix_fmt = "yuv420p"

    stream.time_base = TIME_BASE
    stream.codec_context.time_base = TIME_BASE

    stream.options = {
        "preset": "medium",
        "crf": "23",
    }

    return container, stream


def close_output(container, stream):
    # Flush encoder
    for packet in stream.encode():
        container.mux(packet)

    container.close()


def main():
    input_container = av.open(INPUT_URL)

    video_stream = next(
        s for s in input_container.streams if s.type == "video"
    )

    output_container, out_stream = create_output(video_stream)

    segment_start = None

    try:
        for packet in input_container.demux(video_stream):
            for frame in packet.decode():

                now = time.monotonic_ns()

                if segment_start is None:
                    segment_start = now

                elapsed_us = (now - segment_start) // 1000

                # Rotate file every hour
                if elapsed_us >= SEGMENT_DURATION_US:
                    close_output(output_container, out_stream)

                    output_container, out_stream = create_output(video_stream)

                    segment_start = now
                    elapsed_us = 0

                frame = frame.reformat(
                    width=out_stream.width,
                    height=out_stream.height,
                    format="yuv420p",
                )

                frame.time_base = TIME_BASE
                frame.pts = int(elapsed_us)

                for out_packet in out_stream.encode(frame):
                    output_container.mux(out_packet)

    finally:
        close_output(output_container, out_stream)
        input_container.close()


if __name__ == "__main__":
    main()