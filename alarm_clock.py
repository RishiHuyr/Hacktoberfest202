import time
import winsound  # Windows only, cross-platform users can use playsound

def alarm(set_time):
    while True:
        now = time.strftime("%H:%M:%S")
        if now == set_time:
            print("Wake up! ⏰")
            try:
                winsound.Beep(1000, 2000)  # beep sound
            except:
                print("Beep!")
            break
        time.sleep(1)

if __name__ == "__main__":
    t = input("Set alarm (HH:MM:SS): ")
    alarm(t)
