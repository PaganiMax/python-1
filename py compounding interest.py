#input rates from user
fPrincipal_Investment = float(input("what is your principal?: "))
fInterest_Rate = float(input("What Is Your Interest Rate?: "))
iCompounding_Times = int(input("how many times a year will this compound?: "))
fTerm_Years = float(input("how many years will you invest?: "))

#computation steps
fIRate = fInterest_Rate / 100
fCrate = fIRate / iCompounding_Times + 1
fCTimes = iCompounding_Times * fTerm_Years
fPValue = fPrincipal_Investment * fCrate ** fCTimes


#print rate of interest
print(f"{"Great Your Investment Will be Valued at: ":25s}{f"${fPValue:,.2f}":<10s}")
