import random , math, time

def calculateMouseSpeed(coordinatesList, duration):
    totalDistance = 0

    for i in range(len(coordinatesList) - 1):
        x1, y1 = coordinatesList[i]
        x2, y2 = coordinatesList[i + 1]

        distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
        totalDistance += distance

    averageSpeed = totalDistance / duration
    return averageSpeed

def main():
    coordinatesList = []

    start = time.time()

    for i in range(10):
        coordinate = (
            random.randint(0, 1280),
            random.randint(0, 800)
        )

        coordinatesList.append(coordinate)

        time.sleep(1)

    end = time.time()

    duration = end - start

    averageSpeed = calculateMouseSpeed(coordinatesList, duration)

    print("Coordinates List:")
    for coordinate in coordinatesList:
        print(coordinate)

    print("\nStart Time:", start)
    print("End Time:", end)
    print("Duration:", round(duration, 2), "seconds")
    print("Average Mouse Speed:", round(averageSpeed, 2), "pixels/second")

main()