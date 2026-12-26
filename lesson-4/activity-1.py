field1=50
field2=75
field3=100
field4=25
field5=125

total= field1+field2+field3+field4+field5
avg=total/5

print("Total harvest:",total,"kg")
print("Average harvest per field:",avg,"kg")

price=30
earning=total*price

print("Total earnings in rupees: ₹",earning)

crop_bag = total//25
leftover = total%25
print("Number of bags needed to store harvests :",crop_bag)
print("Leftover harvests :",leftover)

previous_harvest = 350

print ("Better harvest than last year? :",total>previous_harvest)
print ("Same as last year? :",total==previous_harvest)
print ("Atleast as good?:",total>=previous_harvest)

total += 30
print ("After bonus crop :", total,"kg")

total -= 15
print ("After saving 15 kilo of crops :",total,"kg")

final_bag_amt = total//25
print("Final number of bags needed to store harvests :",final_bag_amt)