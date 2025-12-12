# Sample Code for PCF8574 (Regular 5V HD77480 16x2 LCD module with I2C backpack)

import time
import board
import busio

i2c = busio.I2C(board.GP5, board.GP4, frequency=400000)
print("\n")
i2c.try_lock()
for i in range(len(i2c.scan())):
    print("dev:{}/{} add:{}".format(i+1,len(i2c.scan()),hex(i2c.scan()[i])))        
i2c.unlock()
for x in range(0,20):
    print("*",end="")
    time.sleep(0.05)
print("\n")

from lcd.lcd import LCD
from lcd.i2c_pcf8574_interface import I2CPCF8574Interface
from lcd.lcd import CursorMode
lcd = LCD(I2CPCF8574Interface(i2c, 0x27), num_rows=2, num_cols=16)
lcd.clear()
lcd.set_cursor_pos(0, 0)
lcd.print("RP2350 TEST")
lcd.set_cursor_pos(1, 0)
lcd.print("PCF8574 I2C")
time.sleep(1)

lcd.clear()
lcd.set_cursor_pos(0, 0)
lcd.print("RP2350 TEST")
lcd.set_cursor_pos(1, 0)
lcd.print("TURN OFF B/L")
time.sleep(1)
lcd.set_backlight(False)
time.sleep(1)

lcd.clear()
lcd.set_cursor_pos(0, 0)
lcd.print("RP2350 TEST")
lcd.set_cursor_pos(1, 0)
lcd.print("TURN ON B/L")
lcd.set_backlight(True)





