# morse_converter.py

MORSE_DICT = {
    ".-": "A", "-...": "B", "-.-.": "C", "-..": "D",
    ".": "E", "..-.": "F", "--.": "G", "....": "H",
    "..": "I", ".---": "J", "-.-": "K", ".-..": "L",
    "--": "M", "-.": "N", "---": "O", ".--.": "P",
    "--.-": "Q", ".-.": "R", "...": "S", "-": "T",
    "..-": "U", "...-": "V", ".--": "W", "-..-": "X",
    "-.--": "Y", "--..": "Z"
}

class MorseConverter:
    def __init__(self):
        self.buffer = ""
        self.decoded_text = ""
        self.raw_morse = ""   # 🔥 store full morse stream
        self.emergency = False

    def add_signal(self, signal):
        self.buffer += signal
        self.raw_morse += signal

        # 🔥 Check SOS pattern
        if "...---..." in self.raw_morse:
            self.emergency = True

    def decode_letter(self):
        if self.buffer in MORSE_DICT:
            self.decoded_text += MORSE_DICT[self.buffer]
        self.buffer = ""

    def add_space(self):
        if not self.decoded_text.endswith(" "):
            self.decoded_text += " "

    def reset_emergency(self):
        self.emergency = False
        self.raw_morse = ""