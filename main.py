from asyncio import sleep as async_sleep
from time import sleep

from temperatureController import TemperatureController
from compressor import Compressor
from display import Display
from settings import Settings
from menu import Menu


display = Display(clk_pin=0, dio_pin=1)
settings = Settings()
settings.load_settings()

compressor = Compressor(pin=2)
menu = Menu(settings=settings.parameters, display=display)

controller = TemperatureController(
    menu=menu,
    parameters=settings,
    temp_sensor_pin=26,
    defrost_sensor_pin=27,
    compressor=compressor,
    display=display
)


compressor_status: int = controller.compressor.status
target_temp: int = controller.parameters.load_settings()["target_temperature"]
current_temp: float = controller.check_temperature()
temp_histeresis: int = controller.parameters.load_settings()["hysteresis"]
controller.compressor.turn_off()
display.show("    ")
display.show("----")
sleep(1)
initial_msg = f"-- DR ELECTRON - REfRIGERATOR CONTROLLER -- "
controller.display.scroll(initial_msg)


while True: 
    

    if int(current_temp) > target_temp + temp_histeresis:
        compressor_status = 1   
        controller.compressor.turn_on()
    else:
        compressor_status = 0
        controller.compressor.turn_off()
        
    
    if controller.menu.set_button.value() == 0:
        controller.menu.show_menu = True
        sleep(0.2)
        
    if controller.menu.show_menu:
        controller.menu.navigate_menu()
    else:
        controller.display.show(f"{int(current_temp)}*C")

    
