import math , random , time

def calculateMouseSpeed(first, second, duration):
    x1, y1 = first
    x2, y2 = second
    
    distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    speed = distance / duration
    
    return speed

def main():
    start = time.time()
    
    first = (random.randint(0, 1280) , random.randint(0,800))
    second = (random.randint(0, 1280) , random.randint(0,800))
    time.sleep(1)
    
    end = time.time()
    
    duration = end - start
    
    speed = calculateMouseSpeed(first , second, duration)
    
    print("First Condinate: ", first)
    print("Second Condinate: ", second)
    print("Start Time: ", start)
    print("End Time: ", end)
    print("Duration: ", duration , " second")
    print("Mouse Speed: ", speed , "pixels/second")


main()