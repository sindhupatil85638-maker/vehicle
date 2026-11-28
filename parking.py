import sys
def fee(vehicle,hours):
    if vehicle=="two":return hours*20
    elif vehicle=="four":return hours*50
    elif vehicle=="heavy":return hours*100
    return 0
    if __name__ == "__main__":
        vehicle = sys.argv[1]
        hours = int(sys.argv[2])
        print("vehicle type:",vehicle)
        print("hours:",hours)
        print("total parking fee:",fee(vehicle,hours))
