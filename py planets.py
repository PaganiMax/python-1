#different gravity weight on each planet
fMERCURY = 0.38
fVENUS = 0.91
fMOON = 0.165
fMARS = 0.38
fJUPITER = 2.34
fSATURN = 0.93
fURANUS = 0.92
fNEPTUNE = 1.12
fPLUTO = 0.066

#asks for your weight
yName = input('Hey what is your name?: ')
fWeight = float( input('Enter Your Earth Weight in pounds: '))

#multipy your weight on each planet
Mer_Weight = fWeight * fMERCURY
Ven_Weight = fWeight * fVENUS
Moo_Weight = fWeight * fMOON
Mar_Weight = fWeight * fMARS
Jup_Weight = fWeight * fJUPITER
Sat_Weight = fWeight * fSATURN
Ura_Weight = fWeight * fURANUS
Nep_Weight = fWeight * fNEPTUNE
Plu_Weight = fWeight * fPLUTO

# end result persons weight on each planet
print ('well', yName, "Here's what you weigh around the galaxy")
print (f"{format('your Weight on Mercury is: ')} {format(Mer_Weight, '5.2f')}{(' pounds')}")
print(f"{format('Your Weight on Venus is: ')} {format(Ven_Weight, '5.2f')}{(' pounds')}")
print(f"{format('Your Weight on the Moon is: ')} {format(Moo_Weight, '5.2f')}{(' pounds')}")
print (f"{format('Your Weight on Mars is: ')} {format(Mar_Weight, '5.2f')}{(' pounds')}")
print (f"{format('Your Weight on Jupiter is: ')} {format(Jup_Weight, '5.2f')}{(' pounds')}")
print (f"{format('Your Weight on Saturn is: ')} {format(Sat_Weight, '5.2f')}{(' pounds')}")
print (f"{format('Your Weight on Uranus is: ')} {format(Ura_Weight, '5.2f')}{(' pounds')}")
print (f"{format('Your Weight on Neptune is: ')} {format(Nep_Weight, '5.2f')}{(' pounds')}")
print (f"{format('Your Weight on Pluto is: ')} {format(Plu_Weight, '5.2f')}{(' pounds')}")
