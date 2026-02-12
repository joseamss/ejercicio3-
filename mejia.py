for y in range(15, -15, -1):
    for x in range(-30, 30):
        formula = ((x*0.05)**2 + (y*0.1)**2 - 1)**3 - (x*0.05)**2 * (y*0.1)**3
        
        if formula <= 0:
            # Posición aproximada para colocar la letra D en el centro
            if -2 < x < 2 and -1 < y < 3:
                print("D", end="")
            else:
                print("❤️", end="")
        else:
            print(" ", end="")
    print()
