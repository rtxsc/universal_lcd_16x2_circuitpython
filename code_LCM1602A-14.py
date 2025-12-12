# Sample Code for LCD_I2C_AIP31068 (LCM1602A-14 LCD module I2C)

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

from LCD_I2C_AIP31068 import I2CLCD
lcd = I2CLCD(i2c)
lcd.clear()
lcd.set_cursor(0,0)
lcd.write("RP2350 TEST")
lcd.set_cursor(0,1)
lcd.write("AIP31068 I2C LCD")
time.sleep(1)
