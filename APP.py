import csv

file = open("FINAL.csv","w",newline="")
fwriter = csv.writer(file)
fwriter.writerow(["QTY","SKU Code","Product Name"])
n = int(input("Enter Number of Files :- "))
c = 0
products = []
for i in range(1,n+1):
    temp = open(str(i)+".csv","r")
    treader = csv.reader(temp)
    next(treader)
    for j in treader:
        c += 1
        products.append(j)
    temp.close()




#print(len(products))

finalProducts = []
tempList = []
for i in range(0,len(products)):
    if products[i][1] not in tempList:
        qty = int(products[i][0])
        sku = products[i][1]
        prodName = products[i][2]
        for j in range(0,len(products)):
            if i != j:
                if sku == products[j][1]:
                    qty = qty + int(products[j][0])
        finalProducts.append([qty,sku,prodName])
        tempList.append(sku)

print(len(finalProducts))
        
for i in finalProducts:
    fwriter.writerow(i)

file.close()


