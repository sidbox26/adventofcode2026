


#instructions = "vroryryvooyvvvgovvvvvvyroyvvgvggrggrvyvrgyovygogygorvgyvgoyvgoyovogvoovvoorogvvgooyyvvovooryoovooyvyyorvoovoogooovygvvvgoroooorgrvogggoyoyrvyggorvryvyyrvvyrrrygvorvrryygggygygyvgyvygygogrgooyvgyvgyrrovoogyggggoovoggogvrvvrrgyyorrogvgyvvvvrogovoygogorryyooryyvyvyyoggvrooyrgvorvorvvvogoovvovgyvrvyyggyvovggrvyrorryyorovogyogooorogoorgrvvoyryryyvoryvvryyyrygyvgvyyrovggvvryvvyvgvygyvyggroygogorovrvovgrvroovvgrvrvyoyggvyroorrvorogyvggvgogvvgyvryvvvyvovoooyyoyggvoryvyvvrvygvvvgrvvvygryyyoyrvoorrryygyyvvryvgovgrorvgyyvogrgyogoyovgvgvrrroggvvvgggvyryvgvygvrgvoooooovovrrvygvyyvrvvvvgovgrvrgovovvvvvryyvygrrygygryyrvvovrorvvvovogrovrggvygvvoyrrvvyovyoyvrvrvovroyyggrgoyrvyvgorvvyvvyvooygvyovoygyrvrgvvorrovrvrvyggryrvovgoogogyoyrvyyovgyrrvogygyygovrrvgvorrvroyoyrvyvroyrogrggvovyvovovgggvrgvvvgyoyovrorvgyygygvvvogygvyrggvvryvryyogvgoryyoggvgvovggyorryyoygvvryorogoyvoyvgvovyvvoogrgvyrgovvyogrvoovgygyryggrggvryryyrvygvrrggrgyyryvggovgvyoroorrrorvvvvvvrvyvgygvgyogoovyvvogoovogvvvroroyoggvorvogvyoogvrvvoovrvggrvroyyvygrovorvvvrgovvygvryovgvovyv"
translation = {'r':1,'o':2,'y':3,'g':4,'b':5,'v':6};


#part 2
""" frequency = {};
for i in range(len(instructions)):
    if instructions[i] in frequency.keys():
        frequency[instructions[i]] += 1;
    else:
        frequency[instructions[i]] = 1;
 """
#{'v': 281, 'r': 167, 'o': 208, 'y': 192, 'g': 193}

instructions = ('r'*167) + ('v'*281) + ('g'*193) + ('y'*192) + ('o'*208);


print(instructions);
#part 1
distance = 0;
lastColour = 'r';
for i in range(len(instructions)):
    colour = instructions[i];
    distanceToAdd = ((translation[colour]-translation[lastColour]) % 6);
    distance += distanceToAdd if distanceToAdd != 0 else 6;
    lastColour = colour;

print(distance);

