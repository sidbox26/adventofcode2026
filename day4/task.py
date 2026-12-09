
filename = "day4/input.txt"
filename = "day4/testInput.txt"



with open(filename) as file:
    for line in file:
        barcode = line.rstrip()
        potencialPattern = ""
        patternFound=False
        barcodeSize = len(barcode)
        # iterating over all the potencial patterns
        for i in range(barcodeSize+1):
            for j in range(1,barcodeSize+1):
                if(i>=j):
                    continue
                potencialPattern = barcode[i:j]
                potencialPatternSize = len(potencialPattern)
                #potencial patterns that will be tested
                repetitons = barcodeSize // potencialPatternSize
                if((barcodeSize % potencialPatternSize) != 0):
                    repetitons+=1
        
                extendedpotencialPattern = potencialPattern * repetitons
                for k in range((potencialPatternSize*repetitons)-barcodeSize+1):
                    if(extendedpotencialPattern[k:k+barcodeSize] == barcode):
                        print(potencialPattern)
                        patternFound = True

                
                
                    
                    
                



        




