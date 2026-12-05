from datetime import date
from time import sleep
datezero = date(2026, 8, 22)
currentdate = date.today()
day = 0
month = 0
year = 0
ventrayear = 0
ventramonth = 0
ventraday = 0
print("- Converter Kalender Masehi ke Kalender Ventra")
print("")
print(" - [1] use current date")
print(" - [2] use another date")
print(" - [3] change conversion method")
print("")
answer = input("- choose one dingus  :")

def calculateyear():
    global difference, currentdate, datezero, calculate, year
    difference = abs((currentdate - datezero).days)
    print("difference =", difference)
    print("Calculating...")
    calculate = difference
    while True:
        if calculate >= 100:
            year += 1
            calculate -= 100
        else:
            print("Year =", year)
            break

def calculatemonth():
    global calculate, month
    while True:
        if calculate >= 10:
            month += 1
            calculate -= 10
        else:
            print("Month =", month)
            break

def calculatedays():
    global calculate, day
    while True:
        if calculate >= 1:
            day += 1
            calculate -= 1
        else:
            print("Day =", day)
            break

def ventramonth():
    global month, ventramonth
    if month == 1:
        ventramonth = "Ventruary"
    elif month == 2:
        ventramonth = "Ventbruary"
    elif month == 3:
        ventramonth = "Ventrarch"
    elif month == 4:
        ventramonth = "Ventpril"
    elif month == 5:
        ventramonth = "Venmay"
    elif month == 6:
        ventramonth = "Ventune"
    elif month == 7:
        ventramonth = "Vently"
    elif month == 8:
        ventramonth = "Ventgust"
    elif month == 9:
        ventramonth = "Ventember"
    elif month ==10:
        ventramonth = "Ventocber"
        
if answer == "1":
    print("current date =", date.today())
    calculateyear()
    calculatemonth()
    calculatedays()


    ventrayear =  "000" + str(year)
    month += 1
    ventraday = day + 1
    ventramonth()
    print("")
    print(ventraday, ventramonth, ventrayear)
    print("")
    input("Done :DDDD")
    
if answer =="2":
    print("- pls type in a date with the format DD/MM/YYYY")
    customday = int(input("- day (DD)  :"))
    if customday > 31:
        print("- bruh")
        customday = int(input("- day (DD) :"))
    custommonth = int(input ("- month (MM)  :"))
    if custommonth > 12:
         print("- bruh")
         custommonth = int(input ("- month (MM)  :"))
    customyear = int(input("- year (YYYY)  :"))
    customdate = date(customyear,              custommonth, customday)
    print(customdate)
    currentdate = customdate
    calculateyear()
    sleep(0.5)
    calculatemonth()
    sleep(0.5)
    calculatedays()
    ventrayear =  "000" + str(year)
    month += 1
    ventraday = day + 1
    ventramonth()
    print("")
    print(ventraday, ventramonth, ventrayear)
    print("")
    input("Done :DDDD")
    



