units = int(input("Please enter the amount of units to be consumed"))
if units < 50:
    amount = units*2.60
    print ("The amount of the bill is", amount + 25)
elif units >= 50 and units< 100:
    amount = units*3.25
    print ("The amount the bill is", amount + 35)
elif units >= 100 and units < 200:
    amount = units*4.5
    print ('The amount of the bill is ', amount + 45)
else:
    amount = units*6
    print ("The amount of the bill is", amount + 55,"(ur getting robbed >:)")
