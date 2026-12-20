import subprocess
import sys
def clean_screen():
    for _ in range(100):
        print()

def exit_code():
    clean_screen()
    print("INVALID OPCION")
    sys.exit()
def animator_menu1():
    clean_screen()
    print("TERMINAL ANIMATIONS")
    print("1: RICKROLL")
    print("2: RUNNER")
    print("3: DONUT")
    print("4: PARROT")
    print("5: EARTH")
    print("6: PAGE 2")
    print("Ctrl + c to exit")
    opcion = int(input("Chose an option: "))
    if opcion == 1:
      subprocess.run(["curl", "ascii.live/rick"])

    elif opcion == 2:
        subprocess.run(["curl", "ascii.live/forrest"])

    elif opcion == 3:
        subprocess.run(["curl", "ascii.live/donut"])

    elif opcion == 4:
        subprocess.run(["curl", "ascii.live/parrot"])
    elif opcion == 5:
        subprocess.run(["curl", "ascii.live/earth"])
    elif opcion == 6:
        clean_screen()
        print("TERMINAL ANIMATIONS PAGE 2")
        print("7: NYAN CAT")
        print("8: CLOCK AND DATE")
        print("9: ATOM")
        print("10: RETURN TO PAGE 1")
        print("Ctrl + c to exit")
        opcion2 = int(input("Chose an option: "))
        if opcion2 == 7:
          subprocess.run(["curl", "ascii.live/nyan"])

        elif opcion2 == 8:
            subprocess.run(["curl", "ascii.live/clock"])

        elif opcion2 == 9:
            subprocess.run(["curl", "ascii.live/knot"])
        elif opcion2 == 10:
            animator_menu1()
    
        else:
            exit_code()
    else:
        exit_code()
animator_menu1()
