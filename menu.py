from machine import Pin, ADC
from display import Display
from utime import ticks_ms, sleep


class Menu:
    def __init__(self,
                 settings: dict,
                 display: Display
                 ):
        self.settings = settings
        self.display = display
        self.menu_options = ["f-1", "f-2", "f-3", "f-4", "f-5", "f-6", "f-7", "f-8", "f-9", "f-10" ]
        self.current_option_index = 0
        self.current_option = self.menu_options[self.current_option_index]
        self.show_menu = False
        
        self.mode_button  = Pin(6, Pin.IN, Pin.PULL_UP)  
        self.minus_button = Pin(7, Pin.IN, Pin.PULL_UP)  
        self.plus_button  = Pin(8, Pin.IN, Pin.PULL_UP)  
        self.set_button   = Pin(9, Pin.IN, Pin.PULL_UP) 
        

    def navigate_menu(self):
        list_of_settings = list(self.settings.values())
        
        if self.set_button.value() == 0:
            print("Set button pressed")
            print(f"{self.current_option}");
            self.show_menu = not self.show_menu
            sleep(0.2)
        
        self.display.show("    ")
        self.display.show(f"{self.menu_options[self.current_option_index]}")                 

            
        if self.plus_button.value() == 0 and self.current_option_index < len(self.menu_options) - 1:
            print("Plus button pressed")
            self.current_option_index += 1
            self.display.show("    ")
            sleep(0.2)
            self.display.show(f"{self.menu_options[self.current_option_index]}")                 

            sleep(0.2)
                
        if self.minus_button.value() == 0:
            print("Minus button pressed")
                
            if self.current_option_index > 0:
                self.current_option_index -= 1
            
            self.display.show("    ")
            sleep(0.2)
            self.display.show(f"{self.menu_options[self.current_option_index]}")                 
            
            sleep(0.2)
