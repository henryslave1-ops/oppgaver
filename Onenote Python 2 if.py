#oppg 1a
"""#variabel som er input som spør om et tall mellom 1 og 10
tall = int(input("Skriv et tall mellom 1 og 10: "))
#sjekk om tallet er lik 5 og printer hvis input er 5.
if tall == 5:
    print("Tallet er 5")
else:
    #print hvis input ikke er 5.
    print("Tallet er ikke 5")"""

#oppg 1b
"""#2 variabler som er input som spør om tall
tall1 = float(input("Skriv inn et tall: "))
tall2 = float(input("Skriv inn et annet tall: "))
#sjekker om tall1 er større.
if tall1 > tall2:
    #print tall1 er størt hvis sant
    print(tall1, "er større enn ", tall2)
elif tall1 == tall2:
    #print tallene er like.
    print("Tallene er like store.")
else:
    #printer tall2 er størst hvis sant
    print(tall2, "er større enn ", tall1)"""

#oppg 1c
"""#variabel som er input som spør om alder
alder = int(input("Skriv inn alderen din: "))
#sjekker om alder er større eller lik 18
if alder >= 18:
    #print du kan få lappen
    print("Du kan få lappen.")
else: 
    #print du er for ung
    print("Du er for ung til å få lappen.")"""

#oppg 2a
"""#variabel som er input som spør om alder
alder = int(input("Skriv inn alderen din: "))
#hvis alder er større eller lik 18
if alder >= 18:
    #print du er voksen
    print("Du er voksen.")
elif alder > 12:
    #hvis alder er større enn 12 print tenåring
    print("Du er tenåring.")
else:
    #ellers print du er et barn
    print("Du er et barn.")"""
#oppg 2b
"""#variabel som er input som spør om temperatur i celsius
temperatur = int(input("Skriv inn temperaturen i celsius: "))
#hvis temperatur er mindre enn 0
if temperatur < 0:
    #print veldig kaldt
    print("Det er veldig kaldt.")
elif temperatur <= 15:
    #temperatur mindre enn eller lik 15 print kaldt
    print("Det er kaldt.")
elif temperatur <= 25:
    #temperatur mindre eller lik 25 print behagelig
    print("Det er behagelig.")
else:
    #ellers print varmt
    print("Det er varmt.")"""

#oppg 3
"""#print velkommen
print("Velkommen til kalkulatoren!")
#variabel tall1 input som spør om et tall
tall1 = int(input("Skriv inn et tall: "))
#variabel operasjon som er input som spør om en operasjon
operasjon = input("Skriv inn en operasjon (+, -, *, /): ")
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

#oppg 4
"""#variabel poeng som er input som spør om poengsum
poeng = int(input("Skriv inn poengsummen din (0-100): "))
#hvis poengsum er over 100
if poeng > 100:
    #print ugyldig poengsum
    print("Ugyldig poengsum.")
elif poeng >= 90:
    #hvis poeng er større eller lik 90 print karakter 6
    print("Karakter: 6")
elif poeng >= 80:
    #hvis poeng er større eller lik 80 print karakter 5
    print("Karakter: 5")
elif poeng >= 60:
    #hvis poeng er større eller lik 60 print karakter 4
    print("Karakter: 4")
elif poeng >= 40:
    #hvis poeng er større eller lik 40 print karakter 3
    print("Karakter: 3")
elif poeng >= 20:
    #hvis poeng er større eller lik 20 print karakter 2
    print("Karakter: 2")
elif poeng >= 0:
    #hvis poeng er større eller lik 0 print karakter 1
    print("Karakter: 1")
else:
    #ellers print ugyldig poengsum
    print("Ugyldig poengsum.")"""

#oppg 5
"""#variabel sum som er input som spør om summen i kroner
sum = int(input("Skriv inn summen i kr:"))
#hvis sum er over 1000kr gi 10% rabatt
if sum > 1000:
    #print summen med 10% rabatt
    print("Summen med 10% rabatt er:", sum * 0.9, "kr")
elif sum >= 500:
    #hvis sum er lik eller over 500kr gi 5% rabatt
    print("Summen med 5% rabatt er:", sum * 0.95, "kr")
else:
    #ellers ingen rabatt
    print("Ingen rabatt. Summen er:", sum, "kr")"""

#oppg 6
"""#variabel som er input som spør om navn
navn = input("Skriv inn ditt navn: ")
lengde = len(navn)
#hvis lengde er mindre enn 5
if lengde < 5:
    #print navnet er kort
    print("Navnet ditt er kort.")
elif lengde > 8:
    #hvis lengde er større enn 8 print navnet er langt
    print("Navnet ditt er langt.")
else:
    #ellers print navnet er normal lengde
    print("Navnet ditt er normal lengde.")"""

#oppg 7
#variabler av navn av husvalgene med startverdi 0
Griffing = 0
Håsblås = 0
Ravnklo = 0
Smygard = 0
#variabel som er input som spør om modighet
modig = str(input("Er du modig? (ja/nei): "))
#hvis modig er ja
if modig == "ja":
    #legg til 1 poeng til Griffing
    Griffing += 1
#variabel som er input som spør om tålmodighet
tålmodig = str(input("Er du tålmodig? (ja/nei): "))
#hvis tålmodig er ja
if tålmodig == "ja":
    #legg til 1 poeng til Håsblås
    Håsblås += 1
else:
    #ellers legg til 1 poeng til Smygard
    Smygard += 1
#variabel som er input som spør om fokusert
fokusert = str(input("Er du fokusert? (ja/nei): "))
#hvis fokusert er ja
if fokusert == "ja":
    #legg til 1 poeng til Ravnklo
    Ravnklo += 1
kreativ = str(input("Er du kreativ? (ja/nei): "))
#hvis kreativ er ja
if kreativ == "ja":
    #legg til 1 poeng til Ravnklo
    Ravnklo += 1
#variabel som er input som spør om nysgjerrig¨
nysgjerrig = str(input("Er du nysgjerrig? (ja/nei): "))
#hvis nysgjerrig er ja
if nysgjerrig == "ja":
    #legg til 1 poeng til Griffing
    Griffing += 1
#variabel som er input som spør om organisert
organisert = str(input("Er du organisert? (ja/nei): "))
#hvis organisert er ja
if organisert == "ja":
    #legg til 1 poeng til Ravnklo
    Ravnklo += 1
#variabel som er input som spør om snill
snill = str(input("Er du snill? (ja/nei): "))
#hvis snill er ja
if snill == "ja":
    #legg til 1 poeng til Håsblås, Ravnklo og Griffing
    Håsblås += 1
    Ravnklo += 1
    Griffing += 1
#variabel som er input som spør om rettferdig
rettferdig = str(input("Er du rettferdig? (ja/nei): "))
#hvis rettferdig er ja
if rettferdig == "ja":
    #legg til 1 poeng til Håsblås og Griffing
    Håsblås += 1
    Griffing += 1
else:
    #ellers legg til 1 poeng til Smygard
    Smygard += 1
#variabel som er input som spør om lojalitet
lojal = str(input("Er du lojal? (ja/nei): "))
#hvis lojal er ja
if lojal == "ja":
    #legg til 1 poeng til Griffing og Ravnklo
    Griffing += 1
    Ravnklo += 1
else:
    #ellers legg til 1 poeng til Smygard
    Smygard += 1

print("Her ser du hvor du passer best i poengsummer:", "Griffing:", Griffing, "Håsblås:", Håsblås, "Ravnklo:", Ravnklo, "Smygard:", Smygard)
