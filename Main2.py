#create function
def display_weather(season):
    if season=="1":

        print(" --------------Facts about Autumn--------------")

        print("Seasonal Transition: Autumn, also known as fall, marks the transition from summer to winter, characterized by cooler temperatures and shorter days.")

        print("Changing Foliage: One of the most notable features of autumn is the vibrant color change in leaves, which turn shades of red, orange, and yellow before falling.")

        print("Harvest Time: Autumn is traditionally associated with harvest festivals, as many crops are gathered during this season.")

        print("Wildlife Preparation: Animals prepare for winter during autumn, often by gathering food or changing their behavior.")

        print("Cultural Celebrations: Various cultural events and holidays, such as Halloween and Thanksgiving, are celebrated during autumn, reflecting the season's themes of harvest and gratitude")
    elif season=="2":
        print("----------------Spring Season------------------------")

        print("Spring is known as the season of renewal: It marks the end of winter dormancy, bringing colorful blooms and awakening wildlife")

        print("The word spring comes from Old English: It means to leap or to jump up, reflecting the vibrant energy of the season.")

        print("The vernal equinox: This event occurs around March 20th or 21st in the Northern Hemisphere, marking the first day of spring. ")
    else:
        print("Invalid choice, choose 1 for autumn and 2 for spring")

#main program
print("Welcome to the weather info station")
print("The progeam displays info about autumn and spring")
while True:
    #menu
    print("Choose a season:")
    print("1. Autumn")
    print("2. Spring")
    print("3. Exit")
    choice=input("Enter your choice:")
    if choice=="3":
        #stop running
        break
    else:
        display_weather(choice)

    
