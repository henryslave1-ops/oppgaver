#oppg 1
#print Hello world! My name is Henry
#print Jeg er 16 år gammel og det er helg om to dager.
#print("Hello world! My name is Henry,")
#print("Jeg er 16 år gammel og det er helg om to dager.")

#oppg 2a
#print svaret av tall med forskjellige regneoperasjoner
#print(2.2*4.5)
#print(3+2466)
#print(123.5*75.3)
#print(72/4)
#print(1-9423233)
#print(2**4)

#oppg 2bcd
#print ikke heltall
#print(17/3)
#print(18//5)
#print(20%3)

#oppg 2e
#print mer avanserte regneoperasjoner med og uten paranteser
#print((2+6-(3*4)/2)*2)
#print(3**3+4**2-9*4)

#oppg 3a
#lag 2 variabler kalt pris_kg pg kg
#pris_kg = 75
#kg = 3
#regn ut totalprisen og lagre den i en variabel totalpris
#totalpris = pris_kg * kg
#print totalprisen
#print(totalpris)

#oppg 3b
#lag 3 variabler kalt navn, alder og hobby
#navn = "Henry"
#alder = 16
#hobby = "dataspill"
#print en lengre setning som bruker variablene
#print("Hei, jeg heter",navn , "og jeg er",alder, "år", "og jeg liker å spille", hobby,".")

#oppg 3c
#lag 2 variabler kalt fornavn og etternavn
#fornavn = "Henry"
#etternavn = "Sæbø"
#print("Mitt fulle navn er", fornavn, etternavn)

#oppg 3d
#lag 6 variabler fra a til f som skal danne til sammen ordet Informasjonsteknologi
#print 3 ganger a + b + c + d + e + f sin 5. bokstav
#a = "In"
#b = "for"
#c = "ma"
#d = "sjons"
#e = "tek"
#f = "nologi"

#print(3*a+b+c+d+e+f[4])

#3e
#lag variabel kalt favorittall med verdi 9
#print Mitt favorittall er "favorittall"
#print Mitt favorittall er str("favorittall")
#favorittall = 9
#print("Mitt favorittall er", favorittall)

#favorittall = 9
#print("Mitt favorittall er " + str(favorittall))

#oppg 4a
#lag variabel kalt alder og år
#lag input som spør når du er født og hvilket år det er nå
#print ut alderen din ved å trekke fra år - alder med int() på variablene som er nummer
#alder = input("Når er du født? ")
#år = input("Hvilket år er det nå? ")
#print("Du er", int(år) - int(alder), "år gammel.")

#oppg 4b
#lag variabel kalt vekt
#bruk input, spør om vekt i kg og print ut vekten på månen ved å dele vekten på 6
#vekt = input("Hvor mye veier du i kg? ")
#print("Du veier", int(vekt) / 6, "kg på månen.")

#oppg 4c
#lag variabel kalt sidelengde
#print areaøet er sidelengde * sidelengde og omkretsen er sidelengde * 4
#sidelengde = input("Hva er lengden på en side i en firkant i cm? ")
#print("Arealet av firkanten er", int(sidelengde) * int(sidelengde), "i andre og omkretsene er", int(sidelengde) * 4, "cm.")

#oppg 5a
#lag variabler kalt navn og adjektiv
#variablene er input som spør om navn og et adjektiv som representerer deg selv
#print ut vikingnavnet ditt som er navn + adjektiv + son
#fornavn = input("Hva er ditt fornavn? ")
#adjektiv = input("Skriv et adjektiv som representerer deg selv ")
#print("Ditt vikingnavn er", fornavn + " " + adjektiv + "son")

#oppg 5b
#lag variabler alt kalt fornavn, dyr og kroppsdel
#variablene er input som spør om fornavn, et tilfeldig dyr og en tilfeldig kroppsdel
#print ut vikingnavnet ditt som er fornavn + dyr + kroppsdel
#fornavn = input("Hva er ditt fornavn? ")
#dyr = input("Nevn et tilfeldig dyr ")
#kroppsdel = input("Nevn en tilfeldig kroppsdel ")
#print("Ditt vikingnavn er", fornavn + " " + dyr + kroppsdel)

#oppg 6a
#variabel som er input som spør om et tall som skal multipliseres med 10
#print ut inputen med 10
#tall = input("Skriv et tall som skal multipliseres med 10: ")
#print("Svaret er", int(tall) * 10)

#oppg 6b
#2 variabler som er input, spør om tall som skal multipliseres.
#print svaret er inputen ganget hverandre
tall1 = input("Skriv et tall som skal multipliseres med et annet tall: ")
tall2 = input("Skriv et annet tall: ")
print("Svaret er", int(tall1) * int(tall2))

#oppg 6c
#3 variabler som er input, spør om 3 tall som skal multipliseres med hverandre
#print svaret er de 3 inputene ganget hverandre
tall1 = input("Skriv et tall som skal multipiseres met to andre tall: ")
tall2 = input("Skriv det andre tallet: ")
tall3 = input("Skriv det tredje tallet: ")
print("Svaret er", int(tall1) * int(tall2) * int(tall3))

#oppg 6de
#print skriv et tall for å finne omkretsen og arealet av en sirkel.
#variabel som er input som spør om et tall som skal multipliseres med 2 og deretter 3.14
#variabel som setter tall1 til verdi kalt tall1cm(siden python liker ikke variabler uten verdier)
#variabel som er input som spør om et tall som skal multipliseres med seg selv og 3.14
#print svaret er inputen ganget med 2 og 3.14 for omkretsen og inputen ganget med seg selv og 3.14 for arealet
print("Dette er en sirkelkalkukulator.")
tall1 = input("Skriv et tall(radius) som skal multipliseres med 2 og deretter 3.14 for å finne omktretsen: ")
tall1cm = int(tall1)
tall2 = input("Skriv et tall(radius) som skal multipliseres med seg selv og 3.14 for å finne arealet: ")
print("Svaret er", int(tall1cm) * 2 * 3.14, "er omkretsen av en sirkel i cm og ", int(tall2) * int(tall2) * 3.14, "er arealet av en sirkel i cm i andre.")

#oppg 6f
#variabel som er input som spør om legde i cm
#variabel som setter lengde til verdi kalt lengdecm(siden python liker ikke variabler uten verdier)
#variabel som er input som spør om bredde i cm
lengde = input("Skriv lengden på en kvadrat i cm: ")
lengdecm = int(lengde)
bredde = input("Skriv bredden på en kvadrat i cm: ")
print("Arealet av kvadraten er", int(lengdecm) * int(bredde), "cm i andre og omkretsen er", 2 * (int(lengdecm)) + 2 * (int(bredde)), "cm.")