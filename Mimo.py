print("( ^ _ ^ ) Hello! I am Mimo!")
battery = 100
while battery >= 0:
        if battery == 0:
            move = input("( T o T ) Out of battery! Type restart or stop: ")
            if move == "restart":
                print("( @ _ @ ) Rebooted! Battery at 100!")
                battery = 100
            elif move == "stop":
                print("( - _ -) Shutting down...")
                battery = -1
            else:
                print("Battery is 0! Only restart or stop works!")
        else:
            move = input("Enter forward, spin, restart, or stop: ")
            if move == "forward":
                print("( ^ U ^ ) Vroom!")
                battery = battery - 20
            elif move == "spin":
                print("( Q W Q ) Whee!")
                battery = battery - 20
            elif move == "restart":
                print("( @ _ @ ) Rebooting! Battery at 100!")
                battery = 100
            elif move == "stop":
                print("( - _ - ) Shutting down...")
                battery = -1
            else:
                print("( T U T ) I don't know that command!")
            if battery >= 0:
                print("Battery:", battery)
