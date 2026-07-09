import cv2
import os

def extract_frames(video_path, output_folder):

    cap = cv2.VideoCapture(video_path)

    frame_count = 0

    saved = 0

    while True:

        success, frame = cap.read()

        if not success:
            break

        if frame_count % 10 == 0:

            filename = os.path.join(
                output_folder,
                f"frame_{saved}.jpg"
            )

            cv2.imwrite(filename, frame)

            saved += 1

        frame_count += 1

    cap.release()

    print(saved, "Frames Extracted")