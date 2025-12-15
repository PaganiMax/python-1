#Compunding interest loop
print("Hello, let's compound those interests")
#input rates from user

    try:
        fPrincipal_Investment = float(input("what is your principal?: "))
        fInterest_Rate = float(input("What Is Your Interest Rate?: "))
        iCompounding_Times = int(input("how many times a year will this compound?: "))
        fTerm_Years = float(input("how many years will you invest?: "))

        if fPrincipal_Investment <=0:
            print("input must be a number and greater than Zero!")
        else:
            break
            except ValueError:
                print("UH-OH: Please only input numbers and greater than Zero!")
        if fInterest_Rate <=0:
            print("UH-OH: Please only input numbers and greater than Zero!")
        else:
            break
        except ValueError:
            print("Please enter a numerical value")
        if iCompounding_Times <=0:
            print("UH-OH: Please enter a number greater than Zero!")
        else:
            break
        except ValueError:
            print("")
        
        if fTerm_Years <=0:
            print("UH-OH: Please only use numbers that equal or are greater than 0.")
        else:
            break
        except ValueError:
            print("Please Enter a numerical value")
    
#computation steps
fIRate = fInterest_Rate / 100
fCrate = fIRate / iCompounding_Times + 1
fCTimes = iCompounding_Times * fTerm_Years
fPValue = fPrincipal_Investment * fCrate ** fCTimes

#loop zone

#print rate of interest
print(f"{"Great Your Investment Will be Valued at: ":25s}{f"${fPValue:,.2f}":<10s}")

