
age = 11
country = "India"
distict = "Mysuru"

if age>=18 and country=="India":
    print("Issue the Voter ID")
elif distict == "Bengaluru":
    print("Dont Issue the Voter ID")
    print("You cant apply for Voter ID")

###########

if True:
    print("Yes")
elif False:
    print("No")

####
print("Now 6:35 ++++++++++++")
if True:
    print("Correct")
elif True:
    print("Correct coding")
elif True:
    print("This is also Correct coding")
elif False:
    print("This is also Correct coding only")
else:
    print("Not Correct")

###################################

age = 18
country= "India"
distict = "Mysuru"

if age>=18:
    if country=="India":
        if distict=="Mysuru":
            print("Pass")
        else:
            print("Should be in Mysuru")
    else:
        print("Should be Indian")
else:
    print("Should be above 18")

print(list(range(20,-21,4)))