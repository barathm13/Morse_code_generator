# ui.py
import cv2

def draw_ui(frame, ear, morse_buffer, decoded_text, emergency=False):
    h, w, _ = frame.shape
    panel_width = 350
    status_height = 60

    # -------- Extend Frame Right Side --------
    dashboard = cv2.copyMakeBorder(
        frame,
        status_height, 0,      # top padding for status bar
        0, panel_width,        # right panel
        cv2.BORDER_CONSTANT,
        value=(30, 30, 30)
    )

    new_h, new_w, _ = dashboard.shape

    # -------- TOP STATUS BAR --------
    cv2.rectangle(dashboard,
                  (0, 0),
                  (new_w, status_height),
                  (20, 20, 20),
                  -1)

    status_text = f"EAR: {ear:.2f}   |   Morse: {morse_buffer}"

    cv2.putText(dashboard,
                status_text,
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2)

    # Emergency indicator (subtle)
    if emergency:
        cv2.putText(dashboard,
                    "STATUS: EMERGENCY",
                    (new_w - 300, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 0, 255),
                    2)

    # -------- RIGHT TEXT PANEL --------
    cv2.putText(dashboard,
                "DECODED TEXT",
                (w + 20, status_height + 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 255),
                2)

    y_offset = status_height + 90
    words = decoded_text.split(" ")
    line = ""

    for word in words:
        if len(line + word) < 18:
            line += word + " "
        else:
            cv2.putText(dashboard,
                        line,
                        (w + 20, y_offset),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8,
                        (255, 255, 255),
                        2)
            y_offset += 35
            line = word + " "

    cv2.putText(dashboard,
                line,
                (w + 20, y_offset),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 255),
                2)

    return dashboard