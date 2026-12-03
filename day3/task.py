import os
import math


filename = "day3/input.txt"
#filename = "day3/testInput.txt"
field = []    #field as matrix yx
matches = []

with open(filename) as file:
    for line in file:
        field.append(list(line.rstrip()))


#part 1
""" for y in range(len(field)): #first row iteration
    for x in range(len(field[y])): #first column iteration
        if(field[y][x] == '#'):
            sqareCandiateTL = [y,x];
            sqareCandiateBR = [0,x];
            while '#' in field[y][sqareCandiateBR[1]+1:]:#same line search
                sqareCandiateBR[1] = field[y][sqareCandiateBR[1]+1:].index('#')+sqareCandiateBR[1]+1
                sqareSideLength = sqareCandiateBR[1]-sqareCandiateTL[1]
                if(y+sqareSideLength >= len(field)):
                    continue
                if(field[y+sqareSideLength][sqareCandiateTL[1]] == '#' and field[y+sqareSideLength][sqareCandiateBR[1]] == '#'):
                        sqareCandiateBR[0]=y+sqareSideLength
                        matches.append([sqareCandiateTL.copy(),sqareCandiateBR.copy()])
                 """
                

#part2


def translateForMath(pos):
    pos[0] += 1
    pos[1] += 1
    return pos
def translateForList(pos):
    pos[0] -= 1
    pos[1] -= 1
    return pos

#math.dist
#radian 1.5708 = 90° clockwise
#radian 4.71239 = 270° couterClockwise

#pos1 0=y 1=x
def rotatedPos(pos1,distance,direction=None):
    match direction:
        case None:
            angles=[1.5708,4.71239];
        case 'CW':
            angles=[1.5708];
        case 'CCW':
            angles=[1.5708];
    
    resultsPos=[];
    for angle in angles:
        pos3 = [None,None]
        pos3[0] = round(pos1[0]+(distance*math.sin(angle)))
        pos3[1] = round(pos1[1]+(distance*math.cos(angle)))
        resultsPos.append(pos3.copy())
    return resultsPos


pos1 = [0,2]
pos2 = [0,4]

pos1 = translateForMath(pos1)
pos2 = translateForMath(pos2)

print(translateForList(rotatedPos(pos1,math.dist(pos1,pos2),'CW')))
exit()


for y in range(len(field)): #first row iteration
    for x in range(len(field[y])): #first column iteration
        if(field[y][x] == '#'):
            sqareCandiateTL = [y,x];
            sqareCandiateBR = [0,x];
            while '#' in field[y][sqareCandiateBR[1]+1:]:#looking for normal rectangles
                sqareCandiateBR[1] = field[y][sqareCandiateBR[1]+1:].index('#')+sqareCandiateBR[1]+1
                sqareSideLength = sqareCandiateBR[1]-sqareCandiateTL[1]
                if(y+sqareSideLength >= len(field)):
                    continue
                if(field[y+sqareSideLength][sqareCandiateTL[1]] == '#' and field[y+sqareSideLength][sqareCandiateBR[1]] == '#'):
                        sqareCandiateBR[0]=y+sqareSideLength
                        matches.append([sqareCandiateTL.copy(),sqareCandiateBR.copy()])
        math.dist(sqareCandiateTL,sqareCandiateBR);


                

print(len(matches))
            
        
