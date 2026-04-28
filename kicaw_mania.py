import cv2
import os
import time

ASCII_CHARS = "@%#*+=-:. "

def frame_to_ascii(frame, width=60):

    height, orig_width = frame.shape[:2]
    aspect_ratio = height / orig_width

    new_height = int(aspect_ratio * width * 0.55)

    resized_frame = cv2.resize(frame, (width, new_height))

    gray_frame = cv2.cvtColor(resized_frame, cv2.COLOR_BGR2GRAY)

    ascii_str = "\n".join(
        "".join(
            ASCII_CHARS[min(pixel // (256 // len(ASCII_CHARS)), len(ASCII_CHARS) - 1)]
            for pixel in row
        )
        for row in gray_frame
    )

    return ascii_str


def play_video(video_path, width=60):
    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("Video tidak di temukan!")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)
    delay = 1 / fps if fps > 0 else 0.03

    os.system('cls' if os.name == 'nt' else 'clear')

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        ascii_art = frame_to_ascii(frame, width)

        print("\033[H", end="")

        print(ascii_art)

        time.sleep(delay)

    cap.release()


if __name__ == "__main__":

    video_path = "kicaw_mania.mp4"

    play_video(video_path, width=60)