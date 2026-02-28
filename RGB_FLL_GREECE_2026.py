from pybricks.hubs import InventorHub
from pybricks.parameters import Button, Color, Direction, Port, Stop
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.robotics import DriveBase
from pybricks.tools import StopWatch, multitask, run_task, wait



# Set up all devices.
inventor_hub = InventorHub()
watch = StopWatch()
E = Motor(Port.E, Direction.CLOCKWISE)
F = Motor(Port.F, Direction.COUNTERCLOCKWISE)
Right = Motor(Port.A, Direction.CLOCKWISE)
Left = Motor(Port.B, Direction.COUNTERCLOCKWISE)
Fourfouri_Ultimate = DriveBase(Left, Right, 62.4, 134)
Fourfouri_Ultimate.heading_control.pid(15117, 7558, 1889, 8, 15)
Color_Sensor = ColorSensor(Port.C) # Without a U, nick and seb!!!!


# Set up custom colors.
colors = [
    Color(5, 95.5, 78.8), # Red 1
    Color(48, 77.3, 94.9), # Yellow 2
    Color(0, 0, 100), # White 3
    Color(88, 42, 18), # Brown 4
    Color.GRAY, # bone 5
    Color.GREEN, # (20, 50, 99), #Orange 5
    Color(213, 100, 74.9), # Blue 6
    Color(213, 100, 74.9), # Blue 5
    Color(318, 61, 57.3), # Magenta 5
    Color.BLACK # Black (Background)
    #Color(213, 100, 74.9), # Blue 5
    #Color(88, 42, 18), # Brown extra
]



"""Menu Functions"""
async def Launch_Selection():
    if Launch == 1:
        await Launch_1()
    elif Launch == 2:
        await Launch_2()
    elif Launch == 3:
        await Launch_3()
    elif Launch == 4:
        await Launch_4()
    elif Launch == 5:
        await Launch_5()
    elif Launch == 6:
        await Launch_6()
    elif Launch == 7:
        await Launch_7()



async def Stop_Launch():
    while abs(inventor_hub.imu.tilt()[1]) <= 10 and abs(inventor_hub.imu.tilt()[0]) <= 10:   #Button.CENTER in inventor_hub.buttons.pressed():
        await wait(0)



"""Launch Functions"""
async def Launch_1():
    await wait(1)
    Fourfouri_Ultimate.heading_control.pid(19100, 8000, 1500, 8, 15)
    Fourfouri_Ultimate.use_gyro(True)
    Fourfouri_Ultimate.settings(straight_acceleration=800, straight_speed=1000, turn_acceleration=200, turn_rate=200)   
    await multitask(Fourfouri_Ultimate.straight(327), E.run_angle(850, 145))
    await Fourfouri_Ultimate.turn(-92)
    await Fourfouri_Ultimate.straight(195) # pros thn zygaria
    await Fourfouri_Ultimate.turn(-46)
    await multitask(Fourfouri_Ultimate.straight(98), E.run_angle(650, -161))
    await Fourfouri_Ultimate.turn(48)
    await Fourfouri_Ultimate.straight(150) #efthia gia stripsi meta pros daxtilidi
    await multitask(E.run_angle(650, 900)) # mpainei sto daxtilidi
    await multitask(E.run_angle(650, -933)) # bgainei apo to daxtilidi 
    await Fourfouri_Ultimate.turn(-20)
    await Fourfouri_Ultimate.straight(56)
    await Fourfouri_Ultimate.turn(20)
    await Fourfouri_Ultimate.straight(248) # eftia feugei apo to daxtilidi 
    await Fourfouri_Ultimate.turn(-92) # strofh pros ton gerano
    await Fourfouri_Ultimate.straight(115)
    await Fourfouri_Ultimate.turn(-12)
    await F.run_angle(850, 1200)# sikonei ton gerano
    await Fourfouri_Ultimate.turn(12)
    await Fourfouri_Ultimate.straight(-248)
    await Fourfouri_Ultimate.turn(73)
    await Fourfouri_Ultimate.straight(910)# paei pros termatismo
   
   # await Fourfouri_Ultimate.straight(850, Stop.COAST)


async def Launch_2():
    #Fourfouri_Ultimate.heading_control.pid(37300, 8758, 1489, 8, 15)
    Fourfouri_Ultimate.heading_control.pid(19100, 8000, 1500, 8, 15)
    await wait(1)
    Fourfouri_Ultimate.use_gyro(True)
    Fourfouri_Ultimate.settings(straight_acceleration=900, straight_speed=1000, turn_acceleration=200, turn_rate=200)
    await multitask(Fourfouri_Ultimate.straight(710), F.run_angle(1000, 280))
    await Fourfouri_Ultimate.straight(-360)
    await multitask(Fourfouri_Ultimate.straight(230), F.run_angle(500, 300))
    await F.run_angle(1000, -540)
    await F.run_angle(1000, 875) # sikonei thn vourtsa
    await Fourfouri_Ultimate.straight(-50)
    await Fourfouri_Ultimate.turn(50)
    await Fourfouri_Ultimate.straight(124)
    await Fourfouri_Ultimate.turn(-95)
    Fourfouri_Ultimate.settings(straight_acceleration=400, straight_speed=320, turn_acceleration=200, turn_rate=200)
    await Fourfouri_Ultimate.straight(270) # mpainei sto mission 2
    await E.run_angle(1000, 700)
    Fourfouri_Ultimate.settings(straight_acceleration=800, straight_speed=1000, turn_acceleration=200, turn_rate=200)
    await Fourfouri_Ultimate.straight(-150)
    await Fourfouri_Ultimate.turn(55)
    await Fourfouri_Ultimate.straight(-680)
    #await F.run_angle(500, 95)
    
    #Fourfouri_Ultimate.settings(straight_acceleration=1000, straight_speed=1000)
    #await Fourfouri_Ultimate.straight(-500, Stop.COAST)
    



async def Launch_3():
    Fourfouri_Ultimate.heading_control.pid(27000, 8178, 1989, 8, 15)
    await wait(1)
    Fourfouri_Ultimate.use_gyro(True)
    Fourfouri_Ultimate.settings(straight_acceleration=600, straight_speed=1000, turn_rate=600, turn_acceleration=500)
    await multitask(Fourfouri_Ultimate.straight(770), F.run_angle(900, 1200))
    await multitask(Fourfouri_Ultimate.turn(45), E.run_angle(1000, 2)) # anevasma gia na perasei ton toixo 
    await Fourfouri_Ultimate.straight(245)
    await Fourfouri_Ultimate.turn(44)
    await multitask(E.run_angle(950, -100), F.run_angle(950, -1300)) 
    await Fourfouri_Ultimate.straight(72)
    await E.run_angle(80, 200)
    await E.run_angle(20, 20)
    await E.run_angle(100, 90)
    await E.run_angle(100, -210) 
    await Fourfouri_Ultimate.straight(48)
    await F.run_angle(200, 360) # sikonei to evrima
    Fourfouri_Ultimate.settings(straight_acceleration=250, straight_speed=250)
    await Fourfouri_Ultimate.straight(-138)
    Fourfouri_Ultimate.settings(straight_acceleration=600, straight_speed=500, turn_rate=100, turn_acceleration=200)
    await F.run_angle(600, 995)
    await Fourfouri_Ultimate.turn(-10)
    await multitask(Fourfouri_Ultimate.straight(170), Fourfouri_Ultimate.turn(-55))
    await Fourfouri_Ultimate.straight(-248)
    await E.run_angle(1000, 200)
    await Fourfouri_Ultimate.straight(-760)

    # await Fourfouri_Ultimate.turn(90, Stop.HOLD)
    # Fourfouri_Ultimate.settings(straight_acceleration=800)
    # Fourfouri_Ultimate.settings(straight_acceleration=600)
    # await Fourfouri_Ultimate.straight(450, Stop.NONE)
    # await Fourfouri_Ultimate.curve(450, 55, Stop.COAST)


async def Launch_4():
    Fourfouri_Ultimate.heading_control.pid(42117, 9558, 1889, 8, 15)
    await wait(1)
    Fourfouri_Ultimate.use_gyro(True)
    Fourfouri_Ultimate.settings(straight_acceleration=800, straight_speed=850, turn_rate=750, turn_acceleration=700)
    await multitask (Fourfouri_Ultimate.straight(540), F.run_angle(1000, -300)) # paei pros to karavi
    await multitask (F.run_angle(1000, -250), E.run_angle(1000, -170))
    await Fourfouri_Ultimate.straight(-70) # katevazei to pani
    await E.run_angle(1000, 170)
    await Fourfouri_Ultimate.turn(-20)
    await Fourfouri_Ultimate.straight(190) # sikonei to karavi 
    await E.run_angle(1000, 80)
    await multitask(Fourfouri_Ultimate.straight(-110), F.run_angle(500, 370))
    await Fourfouri_Ultimate.turn(25)
    await Fourfouri_Ultimate.straight(40)
    await multitask (E.run_angle(1000, -200), F.run_angle(1000, 200)) # afinei thn simaia
    await multitask(Fourfouri_Ultimate.straight(-250), E.run_angle(500, 200)) 
    await Fourfouri_Ultimate.turn(-27)
    await multitask (Fourfouri_Ultimate.straight(583), F.run_angle(1000, -150)) #efthia pros dinosavro
    await Fourfouri_Ultimate.turn(-108)
    await F.run_angle(1000, 164)
    await Fourfouri_Ultimate.straight(70)
    await multitask (E.run_angle(1000, -120), F.run_angle(750, -335)) # sikonei ton dinosavro
    await multitask (E.run_angle(1000, 115), Fourfouri_Ultimate.straight(-104))
    await Fourfouri_Ultimate.turn(53)
    await E.run_angle(1000, 30)
    await Fourfouri_Ultimate.straight(484)
    await Fourfouri_Ultimate.turn(90)
    await multitask(Fourfouri_Ultimate.straight(484), F.run_angle(500, 235)) # proetimazetai gia na rijei tis petres
    Fourfouri_Ultimate.settings(straight_acceleration=800, straight_speed=850, turn_rate=300, turn_acceleration=250) 
    await Fourfouri_Ultimate.turn(-180)#,(E.run_angle(1000, -115)))# rixnei tis petres
    Fourfouri_Ultimate.settings(straight_acceleration=800, straight_speed=850, turn_rate=750, turn_acceleration=700)
    await Fourfouri_Ultimate.straight(285)#, (E.run_angle(1000, 120))) # pigainei pros thn rampa
    await Fourfouri_Ultimate.turn(28) #-24
    await Fourfouri_Ultimate.straight(-210) # sikonei tin rampa
    await Fourfouri_Ultimate.straight(74) # feygei apo tin rampa
    await Fourfouri_Ultimate.turn(-33) #-29
    await Fourfouri_Ultimate.straight(-575) # sproxnei tis petres piso
    await Fourfouri_Ultimate.straight(280)
    await Fourfouri_Ultimate.turn(-115)
    await Fourfouri_Ultimate.straight(700)
    
    
    
    # await Fourfouri_Ultimate.turn(160)
    
    
    
    
    #await Fourfouri_Ultimate.turn(-50)
    #await Fourfouri_Ultimate.straight(210)
    #await Fourfouri_Ultimate.straight(-20)
    #await multitask(F.run_angle(-1000, 2100), E.run_angle(500, 100))
    
    #await Fourfouri_Ultimate.straight(20)
    #await Fourfouri_Ultimate.straight(-180)
    #await Fourfouri_Ultimate.turn(45)
    #await Fourfouri_Ultimate.straight(-570, Stop.COAST)




async def Launch_5():
    Fourfouri_Ultimate.heading_control.pid(42117, 9558, 1889, 8, 15)
    await wait(1)
    Fourfouri_Ultimate.use_gyro(True)
    Fourfouri_Ultimate.settings(straight_acceleration=1000, straight_speed=1000, turn_rate=850, turn_acceleration=700)   
    await Fourfouri_Ultimate.straight(150)
    await Fourfouri_Ultimate.turn(-18)
    await Fourfouri_Ultimate.straight(65)
    await Fourfouri_Ultimate.turn(18)
    await Fourfouri_Ultimate.straight(172)
    await E.run_angle(1000, 335, Stop.HOLD) # bgazei petra 1
    await E.run_angle(1000, -335)
    await E.run_angle(1000, 335, Stop.HOLD) # bgazei petra 2
    await E.run_angle(1000, -335)
    await Fourfouri_Ultimate.straight(145)
    await Fourfouri_Ultimate.turn(-25) 
    await Fourfouri_Ultimate.straight(162)
    await Fourfouri_Ultimate.turn(-28) # sikonei orofi
    await Fourfouri_Ultimate.straight(-40)
    await Fourfouri_Ultimate.turn(-30)
    await Fourfouri_Ultimate.straight(590) # feygei apo orofh 
    await Fourfouri_Ultimate.turn(-66)
    await Fourfouri_Ultimate.straight(-105)
    await F.run_angle(850, 160)
    await Fourfouri_Ultimate.straight(70)  # afinei simaia
    await F.run_angle(850, -140)
    await Fourfouri_Ultimate.turn(46)
    await Fourfouri_Ultimate.straight(435)
    await Fourfouri_Ultimate.turn(-72)
    await Fourfouri_Ultimate.straight(95) # afhnei ta pragmata
    await F.run_angle(1000, 160)
    await Fourfouri_Ultimate.straight(-87)
   # await wait(3700)
   # await Fourfouri_Ultimate.straight(0,Stop.HOLD)
   # await Fourfouri_Ultimate.straight(-20)
   # await E.run_angle(-800, 630)
   # await F.run_angle(-850, 350)
   # Fourfouri_Ultimate.settings(straight_speed=1000, straight_acceleration=1000)
 
   
   # await Fourfouri_Ultimate.straight(2000, Stop.COAST)


async def Launch_6():
    Fourfouri_Ultimate.heading_control.pid(37000, 9500, 2300, 8, 15)
    await wait(1)
    Fourfouri_Ultimate.use_gyro(True)
    Fourfouri_Ultimate.settings(straight_acceleration=1000, straight_speed=1000, turn_rate=600, turn_acceleration=500)
    await multitask(Fourfouri_Ultimate.turn(35), F.run_angle(-1000, 150))
    await multitask(Fourfouri_Ultimate.turn(-35), E.run_angle(-1000, 150))
    await multitask(Fourfouri_Ultimate.turn(35), F.run_angle(-1000, 150))

async def Launch_7():
    Fourfouri_Ultimate.heading_control.pid(15117, 7558, 1889, 8, 15)
    await wait(1)
    Fourfouri_Ultimate.use_gyro(True)
    Fourfouri_Ultimate.settings(straight_acceleration=800, straight_speed=1000, turn_rate=850)
    await Fourfouri_Ultimate.straight(750)
    await multitask(Fourfouri_Ultimate.turn(45), E.run_angle(-1000, 150))
    await Fourfouri_Ultimate.straight(170)
    await F.run_angle(-1000, 800)
    await wait(700)
    await multitask(Fourfouri_Ultimate.straight(-180), F.run_angle(1000, 800))
    await Fourfouri_Ultimate.turn(-135)
    await Fourfouri_Ultimate.straight(240)
    await E.run_angle(1000, 900)
    await Fourfouri_Ultimate.straight(300)
    await Fourfouri_Ultimate.turn(90)
    await Fourfouri_Ultimate.straight(100)
    await F.run_angle(-1000, 1000)
    await wait(1500)
    await Fourfouri_Ultimate.straight(-175, Stop.COAST)

    
    
async def Launch_8():
    Fourfouri_Ultimate.heading_control.pid(42117, 9558, 1889, 8, 15)
    await wait(3                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  )
    Fourfouri_Ultimate.use_gyro(True)
    Fourfouri_Ultimate.settings(straight_acceleration=1000, straight_speed=1000, turn_rate=850, turn_acceleration=700)
    await multitask(Fourfouri_Ultimate.turn(100), F.run_angle(300, 150), E.run_angle(300, -150))
    await multitask(Fourfouri_Ultimate.turn(-100), E.run_angle(300, 150), F.run_angle(300, -150))
    await multitask(Fourfouri_Ultimate.turn(100), F.run_angle(300, 150), E.run_angle(300, -150))
    await multitask(Fourfouri_Ultimate.turn(-100), E.run_angle(300, 150), F.run_angle(300, -150))
    await multitask(Fourfouri_Ultimate.turn(100), F.run_angle(300, 150), E.run_angle(300, -150))
    await multitask(Fourfouri_Ultimate.turn(-100), E.run_angle(300, 150), F.run_angle(300, -150))
    #await multitask(Fourfouri_Ultimate.turn(35), F.run_angle(300, 150))
    #await multitask(Fourfouri_Ultimate.turn(-35), E.run_angle(-1000, 150))
    #await multitask(Fourfouri_Ultimate.turn(35), F.run_angle(-1000, 150))
    #await multitask(Fourfouri_Ultimate.turn(-35), E.run_angle(-1000, 150))
    #await multitask(Fourfouri_Ultimate.turn(35), F.run_angle(-1000, 150))
    #await multitask(Fourfouri_Ultimate.turn(-35), E.run_angle(-1000, 150))
    #await multitask(Fourfouri_Ultimate.turn(35), F.run_angle(-1000, 150))






async def main():
    global Launch
    # Prints battery percentage 
    while round(((inventor_hub.battery.voltage() - 6000) * 100) / 2300) < 89:
        await wait(0)
        for count in range(2):
            await wait(0)
            inventor_hub.light.on(Color.VIOLET)
            await wait(200)
            inventor_hub.light.off()
            await wait(200)
        await wait(800)

#Shows battery percentage
    #Battery = round(((inventor_hub.battery.voltage() - 6000) * 100) / 2300)
    #if Battery < 100:
        #inventor_hub.light.on(Color.RED)
        #inventor_hub.display.number(Battery)
    #else:
        #inventor_hub.light.on(Color.GREEN)
        #inventor_hub.display.number(Battery-100)
    #await wait(3000)


    # Wait Untill Gyro Is Ready
    while not inventor_hub.imu.ready():
        await wait(0)
        for count in range(2):
            await wait(0)
            inventor_hub.light.on(Color.ORANGE)
            await wait(200)
            inventor_hub.light.off()
            await wait(200)
        await wait(800)


    # Random settings
    Fourfouri_Ultimate.use_gyro(True)
    inventor_hub.system.set_stop_button(Button.BLUETOOTH)
    inventor_hub.light.on(Color.GREEN)
    last_color = Color.NONE
    Launch = 0
    Color_Sensor.detectable_colors(colors)


    # Running Loop
    while True:

        # Color detection
        color = await Color_Sensor.color()
        if color != last_color:
            if color == Color.BLACK:
              Launch = 0
              inventor_hub.light.on(Color.BLACK)
              inventor_hub.display.char(str(Launch))
            
            else:
              for i in range(8):
                  if color == colors[i]:
                      Launch = i+1
                      inventor_hub.light.on(colors[i])
                      inventor_hub.display.char(str(Launch))
        
          
        # Waits for button to be pressed
        if Button.CENTER in inventor_hub.buttons.pressed():

            # Runs Current Lanch
            await wait(500)
            await multitask(
                Launch_Selection(),
                Stop_Launch(),
                race=True,
            )

            Right.run(0)
            Left.run(0)
            Fourfouri_Ultimate.straight(0, Stop.COAST)
            E.run(0)
            F.run(0)

            await wait(500)
        else:
            # Command Error
            if any(inventor_hub.buttons.pressed()):
                print('Wrong button you idiot')

        await wait(0)
        


run_task(main())