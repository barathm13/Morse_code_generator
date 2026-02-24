# blink_detector.py

from scipy.spatial import distance as dist
import time
from eye_config import *

class BlinkDetector:
    def __init__(self):
        self.blink_start = None
        self.blink_active = False
        self.open_start = time.time()

    def calculate_EAR(self, eye_points):
        A = dist.euclidean(eye_points[1], eye_points[5])
        B = dist.euclidean(eye_points[2], eye_points[4])
        C = dist.euclidean(eye_points[0], eye_points[3])
        return (A + B) / (2.0 * C)

    def detect(self, ear):
        current_time = time.time()

        if ear < BLINK_THRESHOLD:
            if not self.blink_active:
                self.blink_start = current_time
                self.blink_active = True
        else:
            if self.blink_active:
                duration = current_time - self.blink_start
                self.blink_active = False
                self.open_start = current_time

                if duration < DOT_THRESHOLD:
                    return "."
                else:
                    return "-"
            else:
                open_duration = current_time - self.open_start

                if open_duration > WORD_PAUSE:
                    return "SPACE"
                elif open_duration > LETTER_PAUSE:
                    return "LETTER"

        return None