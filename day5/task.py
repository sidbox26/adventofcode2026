import math

""" 
filename = "day5/input.txt"
filename = "day5/testInput.txt"

with open(filename) as file:
    for line in file:
        instructions = line.rstrip().split(' ')

print(instructions) """

#[oct] [bksp] [0->2] [*7] [9] [/2] [8] [1->9] [*5]
#instructions = ['oct', 'bksp', '0->2', '*7', '9', '/2', '8', '1->9', '*5']

#[9] [*9] [/2] [1->9] [oct] [bksp]
instructions = ['9', '*9', '/2', '1->9', 'oct', 'bksp']


def applyInstruction(localvalue, instruction):
    match instruction:
        case '9':
            if(localvalue == 0):
                localvalue = 9
            else:
                localvalue = str(localvalue)+'9'
        case '*9':
            localvalue *= 9
        case '/2':
            localvalue = math.floor(localvalue/2)
        case '1->9':
            localvalue = str(localvalue).replace('1','9')
        case 'oct':
            localvalue = oct(localvalue)[2:]
        case 'bksp':
            localvalue = str(localvalue)[:-1] if len(str(localvalue)) > 1 else 0
    return int(localvalue)


value = 0
for instruction1 in instructions:
    tempValue1 = applyInstruction(0,instruction1)
    for instruction2 in instructions:
        tempValue2 = applyInstruction(tempValue1,instruction2)
        for instruction3 in instructions:
            tempValue3 = applyInstruction(tempValue2,instruction3)
            value += tempValue3

print(value)



