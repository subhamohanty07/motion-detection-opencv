import cv2
import numpy as np
import datetime
import os

output_folder = "detected_frames"

if not os.path.exists(output_folder):
    os.makedirs(output_folder)

cap = cv2.VideoCapture("../data/video_cctv.mp4")

if not cap.isOpened():
    print("Error opening video file")
    exit()

fps = int(cap.get(cv2.CAP_PROP_FPS))
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

print("FPS:", fps)
print("Width:", width)
print("Height:", height)

fourcc = cv2.VideoWriter_fourcc(*'mp4v')

original_out = cv2.VideoWriter(
    "../output/original_video.mp4",
    fourcc,
    fps,
    (800, 500)
)

diff_out = cv2.VideoWriter(
    "../output/difference_video.mp4",
    fourcc,
    fps,
    (800, 500)
)

thresh_out = cv2.VideoWriter(
    "../output/threshold_video.mp4",
    fourcc,
    fps,
    (800, 500)
)

dilated_out = cv2.VideoWriter(
    "../output/dilated_video.mp4",
    fourcc,
    fps,
    (800, 500)
)

ret, frame1 = cap.read()

if not ret:
    print("Cannot read video")
    exit()

frame1 = cv2.resize(frame1, (800, 500))

gray1 = cv2.cvtColor(frame1, cv2.COLOR_BGR2GRAY)

gray1 = cv2.GaussianBlur(gray1, (21, 21), 0)

while True:

    ret, frame2 = cap.read()

    if not ret:
        print("Video ended")
        break

    frame2 = cv2.resize(frame2, (800, 500))

    gray2 = cv2.cvtColor(frame2, cv2.COLOR_BGR2GRAY)

    gray2 = cv2.GaussianBlur(gray2, (21, 21), 0)

    diff = cv2.absdiff(gray1, gray2)

    _, thresh = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)

    dilated = cv2.dilate(thresh, None, iterations=2)

    contours, _ = cv2.findContours(
        dilated,
        cv2.RETR_TREE,
        cv2.CHAIN_APPROX_SIMPLE
    )

    motion_detected = False

    for contour in contours:

        if cv2.contourArea(contour) < 1000:
            continue

        motion_detected = True

        x, y, w, h = cv2.boundingRect(contour)

        cv2.rectangle(
            frame2,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame2,
            "MOTION DETECTED",
            (10, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            3
        )

    timestamp = datetime.datetime.now().strftime(
        "%d-%m-%Y %H:%M:%S"
    )

    cv2.putText(
        frame2,
        timestamp,
        (10, 490),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    if motion_detected:

        image_name = f"{output_folder}/motion_{datetime.datetime.now().strftime('%H%M%S')}.jpg"

        cv2.imwrite(image_name, frame2)

    diff_bgr = cv2.cvtColor(diff, cv2.COLOR_GRAY2BGR)

    thresh_bgr = cv2.cvtColor(thresh, cv2.COLOR_GRAY2BGR)

    dilated_bgr = cv2.cvtColor(dilated, cv2.COLOR_GRAY2BGR)

    original_out.write(frame2)

    diff_out.write(diff_bgr)

    thresh_out.write(thresh_bgr)

    dilated_out.write(dilated_bgr)

    cv2.imshow("Original Video", frame2)
    cv2.imshow("Difference", diff)
    cv2.imshow("Threshold", thresh)
    cv2.imshow("Dilated", dilated)

    gray1 = gray2

    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

cap.release()
original_out.release()

diff_out.release()

thresh_out.release()

dilated_out.release()

cv2.destroyAllWindows()

print("Processing Completed")