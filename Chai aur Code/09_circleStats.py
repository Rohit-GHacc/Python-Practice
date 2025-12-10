import math

def circle_stats(radius):
    return 2 * math.pi * radius , math.pi * radius * radius
 
circleStats = circle_stats(3)
print('Circumference and Area of circle are: ',round(circleStats[0],2),math.floor(circleStats[1]*100)/100)