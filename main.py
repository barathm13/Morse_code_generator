import cv2
import mediapipe as mp
import numpy as np

from eye_config import *
from blink_detector import BlinkDetector
from morse_convertor import MorseConverter
from ui import draw_ui

mp_face_mesh = mp.solutions.face_mesh

face_mesh = mp_face_mesh.FaceMesh(
    static_image_mode=False,
    max_num_faces=1,
    refine_landmarks=True
)

def run():
    cap = cv2.VideoCapture(0)

    blink_detector = BlinkDetector()
    morse = MorseConverter()

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = face_mesh.process(rgb)

        ear = 0

        if results.multi_face_landmarks:
            face_landmarks = results.multi_face_landmarks[0]
            h, w, _ = frame.shape

            left_eye = [(int(face_landmarks.landmark[i].x * w),
                         int(face_landmarks.landmark[i].y * h)) for i in LEFT_EYE]

            right_eye = [(int(face_landmarks.landmark[i].x * w),
                          int(face_landmarks.landmark[i].y * h)) for i in RIGHT_EYE]

            ear = (blink_detector.calculate_EAR(left_eye) +
                   blink_detector.calculate_EAR(right_eye)) / 2.0

            result = blink_detector.detect(ear)

            if result == "." or result == "-":
                morse.add_signal(result)

            elif result == "LETTER":
                morse.decode_letter()

            elif result == "SPACE":
                morse.add_space()

        dashboard = draw_ui(frame, ear, morse.buffer, morse.decoded_text, morse.emergency)
        cv2.imshow("Eye Morse Code AI", dashboard)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('q'):
            break
        elif key == ord('c'):
            morse.decoded_text = ""
        elif key == ord('r'):
            morse.buffer = ""

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()