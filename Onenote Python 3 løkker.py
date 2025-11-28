#oppg 1a
"""#variabel kalt tall verdi 1
tall = 1
#når tall er mindre enn eller lik 10
while tall <= 10:
    #print tall pluss en
    print(tall)
    tall += 1"""

#oppg 1b
"""#variabel kalt tall verdi 80
tall = 80
#når tall er mindre enn eller lik 99
while tall <= 99:
    #print tall pluss en
    print(tall)
    tall += 1"""

#oppg 1c
"""#variabel kalt tall verdi 100
tall = 100
#når tall er mindre enn eller lik 250
while tall <= 250:
    #print tall pluss 2 for partall
    print(tall)
    tall += 2"""

#oppg 1d
"""#variabel kalt tall verdi 1
tall = 1
#når tall lik eller mer enn 1 og mindre enn 250
while tall >= 1 and tall < 250:
    #print tall pluss 2 for oddetall
    print(tall)
    tall += 2"""

#oppg 1e
"""#variabel kalt tall verdi 0
tall = 0
#når tall er mindre enn eller lik 1000
while tall <= 1000:
    #print tall pluss 9
    print(tall)
    tall += 9"""

#oppg 1f
"""#variabel kalt tall verdi 1
tall = 1
#variabel kalt antall verdi 0
antall = 0
#når tall er mindre enn eller lik 100
while tall <= 100:
    #hvis tall delelig på 7 med 0 rest
    if tall % 7 == 0:
        #øk antall med 1
        antall += 1
        #print tall er delelig på 7
        print (tall, " er delelig på 7")
    #øk tall med 1
    tall += 1
#print antall delelige
print("Det er ", antall, " mellom 1 og 100 som er delelig på 7")"""

#oppg 1g
"""#variabel kalt tall verdi 0
tall = 0
#variabel kalt antall verdi 0
antall = 0
#når tall er mindre enn eller lik 1000
while tall <= 1000:
    #hvis tall delelig på 6 med 0 rest
    if tall % 6 == 0:
        #øk antall med 1
        antall += 1
        #print tall er delelig på 6
        print (tall, " er delelig på 6")
    #øk tall med 3
    tall += 3
#print antall delelige
print("Der er ", antall, " mellom 0 og 1000 som er delelig på 6")"""

#oppg 1h
"""#variabel kalt tall med input fra bruker om tall
tall = int(input("Skriv inn et tall: "))
#når tall er lik eller mer enn 0
while tall >= 0:
    #print tall
    print(tall)
    #reduser tall med 1
    tall -= 1"""

#oppg 2a
"""#variabel kalt svar med input 
svar = input("Hvilket land kaller flagget Danebrog? A: Danmark B: Sverige C: Finland: ")
#når svar ikke lik A
while svar not in ("A"):
    #variabel svar med input om feilsvar
    svar = input("Feil svar. Hvilket land kaller flagget Danebrog?: ")
#hvis svar lik A
if svar == "A":
    #print riktig svar
    print("Riktig svar.")
#ellers
else:
    #print noe gikk galt
    print("Noe gikk galt.")"""

#oppg 2b
"""#variabel kalt tall med input om tall mellom 50-100
tall = int(input("Skriv inn et tall mellom 50 og 100: "))
#når tall ikke er mellom 50-100
while tall < 50 or tall > 100:
    #variabel tall med input om feilsvar
    tall = int(input("Feil. Skriv inn et tall mellom 50 og 100: "))
#print riktig tall
print("Riktig, du skrev et tall mellom 50 og 100! Det var ", tall)"""

#oppg 2c
"""#print velkommen
print("Velkommen til kalkulatoren!")
#variabel tall1 input som spør om et tall
tall1 = int(input("Skriv inn et tall: "))
#variabel operasjon som er input som spør om en operasjon
operasjon = input("Skriv inn en operasjon (+, -, *, /): ")
#når operasjon ikke er en av de fire
while operasjon not in ("+", "-", "*", "/"):
    #variabel operasjon med input om feilsvar
    operasjon = input("Ugyldig operasjon. Skriv inn en operasjon (+, -, *, /): ")
#variabel tall2 som er input som spør om et annet tall
tall2 = int(input("Skriv inn et annet tall: "))
#hvis operasjon er +
if operasjon == "+":
    #print resultatet med +
    print("Resultatet er:", tall1 + tall2)
elif operasjon == "-":
    #hvis operasjon er - print resultatet med -
    print("Resultatet er.", tall1 - tall2)
elif operasjon == "*":
    #hvis operasjon er * print resultatet med *
    print("Resultatet er:", tall1 * tall2)
elif operasjon == "/":
    #hvis operasjon er / print resultatet med /
    print("Resultatet er:", tall1 / tall2)
else:
    #ellers print ugyldig operasjon
    print("Ugyldig operasjon.")"""

#oppg 2d
"""#variabel kalt tall som spør om et tall i 5 gangen
tall = int(input("Skriv inn et tall i 5 gangen: "))
#når tall ikke er delelig på 5 med 0 rest
while tall % 5 != 0:
    #variabel tall med input om feil
    tall = int(input("Feil. Skriv inn et tall i 5 gangen: "))
#print riktig tall
print("Riktig, du skrev et tall i 5 gangen! Det var ", tall)"""

#oppg 3a
"""#for tall i rekkevidde fra 1 til 10(11 siden det stopper på 10)
for tall in range(1, 11):
    #print tall
    print(tall)"""

#oppg 3b
"""#for tall i rekkevidde fra 80 til 99(100 siden det stopper på 99)
for tall in range(80, 100):
    #print tall
    print(tall)"""

#oppg 3c
"""#for tall i rekkevidde fra 100 til 251(251 siden det stopper på 250) med økning på 2
for tall in range(100, 251, 2):
    #print tall
    print(tall)"""

#oppg 3d
"""#for tall fra 1 til 251, med økning på 2(starter på 1 for oddetall)
for tall in range(1, 251, 2):
    #print tall
    print(tall)"""

#oppg 3e
"""#for tall i rekkevidde fra 0 til 1000, med økning på 9(9 gangen)
for tall in range(0, 1001, 9):
    #print tall
    print(tall)"""

#oppg 4a
"""#variabel kalt tall som spør om et tall fra en gangetabbell(1-10)
tall = int(input("Skriv inn et tall fra en gangetabell(1-10): "))
#for (i) i rekkevidde fra 0 til 101, med økning på tallet brukeren skrev inn
for i in range(0, 101, tall):
    #print gangetabellen til tallet
    print(i)"""

#oppg 4b
"""#variabel kalt summer som summerer tallene fra 1 til 20
summer = 0
#for tall i rekkevidde fra 1 til 21(21 siden det stopper på 20)
for tall in range(1, 21):
    #summer legger til tallene
    summer += tall
    #print summen er:
    print("Summen er:", summer)"""

#oppg 4c
"""#variabel kalt ord som er input om et ord
ord = input("Skriv inn et ord: ")
#for variabel bokstav i variabel ord
for bokstav in ord:
    #print bokstav(hver bokstav i ordet på en ny linje)
    print(bokstav)"""

#oppg 4d