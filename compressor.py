from machine import Pin

class Compressor:
    def __init__(self, pin: int, status: int = 0):
        self.pin = Pin(pin, Pin.OUT)
        self.status = status
        self.time_running = 0

    def turn_on(self):
        self.pin.value(0)
        return self.status
        # print("Compressor turned ON.")

    def turn_off(self):
        self.pin.value(1)  
        return self.status
        # print("Compressor turned OFF.")
        
   