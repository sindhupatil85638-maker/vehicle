import sys
def fee(vehicle,hours):
    if vehicle=="two":return hours*20
    elif vehicle=="four":return hours*50
    elif vehicle=="heavy":return hours*100
    return 0
    if _name=='main_':
        vehicle = sys.argv[1]
        hours = sys.argv[2]
        num = sys.argv[3]
        print("vehicle type:",vehicle)
        print("hours:",hours)
        print("vehicle num:",num)
        print("total parking fee:",fee(vehicle,hours))
