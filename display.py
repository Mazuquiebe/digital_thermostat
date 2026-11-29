from tm1637 import TM1637
from machine import Pin


class Display(TM1637):
    def __init__(self, clk_pin: int = 0, dio_pin: int = 1):
        super().__init__(clk=Pin(clk_pin, Pin.OUT), dio=Pin(dio_pin, Pin.OUT))
        
        
    
    # def scroll(self, text: str, delay: float = 0.5):
    #     for i in (text):
    #             text_length = len(text)
    #             index = text.index(i)
                
    #             if text.index(i) >= text_length-1:
    #                 self.show(f"{i}")
    #                 sleep(delay) 
    #                 self.show("    ")
                     
    #             else:
    #                 self.show(text[index:text_length])
    #                 sleep(delay)  
    #                 self.show("    ")
    #             self.show("    ")
        
    
    
    
    
    # def show(self, text: str):
    #     if len(text) > 4:
    #         self.scroll(text)
    #     else:
    #         self.show(message)