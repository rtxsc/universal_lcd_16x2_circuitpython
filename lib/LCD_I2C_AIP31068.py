# lcd_i2c.py
import board
import busio
import time

COLUMNS = 16
ROWS = 2

# Instruction set
CLEARDISPLAY         = 0x01

ENTRYMODESET         = 0x04
ENTRYLEFT            = 0x02
ENTRYRIGHT           = 0x00
ENTRYSHIFTINCREMENT  = 0x01
ENTRYSHIFTDECREMENT  = 0x00

DISPLAYCONTROL       = 0x08
DISPLAYON            = 0x04
DISPLAYOFF           = 0x00
CURSORON             = 0x02
CURSOROFF            = 0x00
BLINKON              = 0x01
BLINKOFF             = 0x00

FUNCTIONSET          = 0x20
_5x10DOTS            = 0x04
_5x8DOTS             = 0x00
_1LINE               = 0x00
_2LINE               = 0x08
_8BITMODE            = 0x10
_4BITMODE            = 0x00


class I2CLCD:
    def __init__(self, i2c, address=0x3E, cols=COLUMNS, rows=ROWS):
        self.i2c = i2c
        self.address = address
        self.column = 0
        self.row = 0
        self.cols = cols
        self.rows = rows

        self.command = bytearray(2)
        self.icon = bytearray(2)

        # Wait for LCD to power up
        time.sleep(0.1)

        # Initialize display
        for _ in range(3):
            self._command(FUNCTIONSET | _2LINE)
            time.sleep(0.01)

        self.on()
        self.clear()
        self._command(ENTRYMODESET | ENTRYLEFT | ENTRYSHIFTDECREMENT)
        self.set_cursor(0, 0)

    # Display on/off with optional cursor/blink
    def on(self, cursor=False, blink=False):
        cmd = DISPLAYCONTROL | DISPLAYON
        cmd |= CURSORON if cursor else CURSOROFF
        cmd |= BLINKON if blink else BLINKOFF
        self._command(cmd)

    def off(self):
        self._command(DISPLAYCONTROL | DISPLAYOFF | CURSOROFF | BLINKOFF)

    # Clear display
    def clear(self):
        self._command(CLEARDISPLAY)
        self.set_cursor(0, 0)
        time.sleep(0.002)

    # Set cursor position
    def set_cursor(self, column, row):
        column = column % self.cols
        row = row % self.rows
        addr = column | (0x80 if row == 0 else 0xC0)
        self.row = row
        self.column = column
        self._command(addr)

    # Write string
    def write(self, s):
        for char in s:
            # Send as data byte with bus lock
            while not self.i2c.try_lock():
                pass
            try:
                self.i2c.writeto(self.address, bytes([0x40, ord(char)]))
            finally:
                self.i2c.unlock()

            self.column += 1
            if self.column >= self.cols:
                self.set_cursor(0, self.row + 1)
            time.sleep(0.01)

    # Send command
    def _command(self, value):
        while not self.i2c.try_lock():
            pass
        try:
            self.command[0] = 0x80  # Control byte for command
            self.command[1] = value
            self.i2c.writeto(self.address, self.command)
        finally:
            self.i2c.unlock()
        time.sleep(0.001)
