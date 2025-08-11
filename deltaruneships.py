characters = ["Kris", "Ralsei", "Susie", "Berdly", "Dess", "Asriel", "Temmie", "Knight", "Catti", "Jockington", "Noelle", "Lancer", "Starwalker", "Tenna", "Rouxls", "Seam", "Spamton", "Swatch", "Jigsawry", "Clover", "Manager", "Werewire", "Poppup", "Ambyulance", "Virovirokun", "Tasque", "Swatchling", "Rudinn", "Hathy", "Ponman", "Round", "Rabbick", "Bloxer", "Jevil", "King", "Sweet", "Capn", "KK", "Pippins", "Gerson", "Lanino", "Elnina", "Mike", "Queen", "Shadowguy", "Shuttah", "Zapper", "Watercooler", "Ribbick", "Guei", "Balthizard", "Mizzle", "Bibliox", "Jackensien", "Wingblade", "Organik", "Wicabell", "Toriel", "Asgore", "Catty", "Bratty", "Frogritt", "Undyne", "Alphys", "Napstablook", "Rudoplh", "Carol", "Sans", "Onion", "Shyren", "Malius", "Nubert", "Hacker", "Fommt", "Trashy", "Ramb", "Wafer", "Cuptain"]
#Default list lenght is 77
listlen = len(characters)- 1
#print(len(characters))

ch1 = 0
ch2 = 0

def shipname(n1, n2):
    cn1 = ""
    cn2 = ""

    if len(n1) >= 5 and len(n1) <= 6:
        cn1 = n1[:3]
    elif len(n1) >= 7:
        cn1 = n1[:4]
        
    if len(n2) >= 5 and len(n2) <= 6:
        cn2 = n2[-(len(n2)-1):]
    elif len(n2) >= 7:
        cn2 = n2[-(len(n2)-2):]
    
    if len(n1) <= 4:
        cn1 = n1
    if len(n2) <= 4:
        cn2 = n2.lower()

    if n1 == "Kris":
        vowels = ["a", "A", "e", "E", "i", "I", "o", "O", "u", "U"]
        for j in vowels:
            if cn2[0] == j:
                cn1 = "Kr"
                break
            elif j == "U" and cn2[0] != "U":
                cn1 = "Kri" 
    
    final = str(cn1+cn2)

    #special cases
    if n1 == "Kris" and n2 == "Susie":
        final = "Krusie"
    if n1 == "Kris" and n2 == "Berdly":
        final = "Kerdly"
    if n1 == "Ralsei" and n2 == "Susie":
        final = "Sussei"
    if n1 == "Susie" and n2 == "Noelle":
        final = "Suselle"
    if n1 == "Kris" and n2 == "Noelle":
        final = "Kriselle"
    if n1 == "Noelle" and n2 == "Berdly":
        final = "Nerdly"
    if n1 == "Dess" and n2 == "Asriel":
        final = "Dessriel"
    if n1 == "Spamton" and n2 == "Tenna":
        final = "Spamtenna"
    if n1 == "Tenna" and n2 == "Spamton":
        final = "Tennaton"
    
    return final

def console():
    global characters, listlen
    print("Deltarune Ship List Generator!")
    print('Write "add" to add a character, otherwise just press ENTER to generate the list')
    consoleinput = input(">>>/")
    
    if consoleinput == "add" or consoleinput == "Add" or consoleinput == "ADD":
        newname = input("Enter the name >>>/")
        characters.append(newname)
        listlen = len(characters)- 1
        print("Character added to the list.")
        print("Current lenght of the list:", len(characters))
        print("------------------")
        console()
        
    elif consoleinput == "lenght":
        print("Current lenght of the list:", len(characters))
        print("-----------------")
        console()
        
    elif consoleinput == "list":
        for k in characters:
            print(k)
        print("-------End of list--")
        console()

    elif consoleinput == "combinations":
        print("Combinations generated:", listlen**2)
        print("------------------")
        console()
        
    elif consoleinput != "":
        print("Command not found.")
        print("-----------------")
        console()
        
    

    
        
console()  
for i in range(listlen**2):
    print(characters[ch1], "+", characters[ch2], "=", shipname(characters[ch1], characters[ch2]), sep=" ")
    #print(ch1, ch2)
    if ch2 == listlen:
        ch2 = 0
        ch1 += 1
    else:
        ch2 += 1

    if ch1 == listlen:
        break

print("-------End of list-")
print("Combinations generated:", listlen**2)


