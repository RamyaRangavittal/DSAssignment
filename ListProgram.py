prime_numbers=[2,3,5,7,11,13,17,19,23,29]
#middle five
middle_five= prime_numbers[2:7]
print("Middle five numbers :", middle_five)
#Get every 2nd prime
every_second=prime_numbers[::2]
print("every second prime :", every_second)
#print last 3 numbers
last_three= prime_numbers[-3:]
print("Last 3 primes", last_three)
#Reverse the list
reversed_list=prime_numbers[::-1]
print("Reversed list :", reversed_list)
#desending order
descending_order= sorted(prime_numbers,reverse=True)
print("Descending order :", descending_order)
