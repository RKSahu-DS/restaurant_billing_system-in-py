# Name(Intro)
HOTEL= "Welcome to The Rajeev Restaurant" 
print(HOTEL.center(70,"."))

# Menu Data
data= {"Items":["Samosa", "Dosa", "Idli", "Sambhar-Vada","Pizza", "Sandwich"], "Price":[30, 50, 20, 30, 120, 90]}
Dish= "Menu"
print(Dish.center(70,"."))
print()


# Header of Menu 
print("{:>10} {:>23} {:>17}".format("S.No.","Items", "Price"))
print("-" * 70)

# Loop for printing the menu 
for i in range (len(data["Items"])):
    print("{:^15} {:^30} {:^6}".format(i+1,data["Items"][i], data["Price"][i]))
print()

item=[]
price=[]
qtt=[]
total=[]

# Infinite loop for taking order
while True:
    try:
        Order= int(input("Enter the serial no. of your Choice: "))
        if Order < 1 or Order > len(data["Items"]):
            print("Invalid serial number")
            continue

        qty= int(input("Enter the Quantity: "))
        if qty <= 0:
            print("Quantity must be greater than 0")
            continue
        
        if data["Items"][Order-1] in item: #Check-- kya ye item pehle se order hua hai?
            index=item.index(data["Items"][Order-1]) #AAgar ha to uss item ka index nikaalna

            qtt[index]= qty + qtt[index] #Quantity add karna
            total[index] = qtt[index]*price[index] #Total update karna 

        else: #ELSE case (item pehli baar order hua)
            item.append(data["Items"][Order-1])
            price.append(data["Price"][Order-1])
            qtt.append(qty)
            total.append(qty*data["Price"][Order-1])
        
        #ASKING USER DO YOU WANT TO PURCHASE MORE
        ask=input("Do you want to order more (Y/N):- ").lower()
        
        if ask == "y" or ask=="yes":

            # display again the menu and continue the order loop
            print("{:>10} {:>23} {:>17}".format("S.No.","Items", "Price"))
            print("-" * 70)

            # Loop for printing the menu 
            for i in range (len(data["Items"])):
                print("{:^15} {:^30} {:^6}".format(i+1,data["Items"][i], data["Price"][i]))
            print() 
            continue

        else: #Bill Generation part
            print()
            print("Thank you for your visit. Please come again!".center(70,"."))
            print("Your order summary is shown below.".center(70,"."))
            print()
            print("{:^5} {:^25} {:^10} {:^10} {:^12}".format("S.No.", "Items", "Quantity", "Price", "Total Amount"))
            for j in range(len(item)):
                print("{:^5} {:^25} {:^10} {:^10} {:^12}".format(j+1, item[j], qtt[j], price[j], total[j]))
            print("Total Amount Payable:", sum(total))
            break
        

    except ValueError:
        print("Please Enter the correct Value")

