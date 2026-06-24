import math;

def volume (r, h):
    V = math.pi * (r ** 2) * h
    print("Volume of cylinder =", V)

r = float(input("Enter radius: "))
h = float(input("Enter height: "))

volume(r,h)