import os;

filename = "day1/input.txt";
frequency = {};

with open(filename) as file:
    for line in file:
        number = line.rstrip();
        if number in frequency.keys():
            frequency[number] += 1;
        else:
            frequency[number] = 1;


inverse = [(value, key) for key, value in frequency.items()]
largrestCurrentNum = int(min(inverse)[1]);
print(largrestCurrentNum);
del frequency[str(largrestCurrentNum)];
inverse = [(value, key) for key, value in frequency.items()]
largrestCurrentNum = int(min(inverse)[1]);
print(largrestCurrentNum);
del frequency[str(largrestCurrentNum)];
inverse = [(value, key) for key, value in frequency.items()]
largrestCurrentNum = int(min(inverse)[1]);
print(largrestCurrentNum);
