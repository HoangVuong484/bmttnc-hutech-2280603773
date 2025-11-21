input_str = input("Nhap X, Y: ")
dimensions = [int(x) for x in input_str.split(',')]
rowNumber = dimensions[0]
columnNumber = dimensions[1]
multilist = [[0 for col in range(columnNumber)] for row in range(rowNumber)]
for row in range(rowNumber):
    for col in range(columnNumber):
        multilist[row][col] = row * col
        print(multilist)