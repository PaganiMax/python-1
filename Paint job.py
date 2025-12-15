#Paint Project
def getFloatInput(Wspace):
    #get input/validate non-zero/repeat until valid input is recieved

    while True:
        sInput = input(Wspace)
        try:
            fValue = float(sInput)
            if fValue > 0:
                return fValue
            else:
                print("Error: Input must be a positive, non-zero number.")
        except ValueError:
            print("Error: Input must be a numeric value.")

def getGallonsOfPaint(fSquareFeet, fFeetPerGallon):

    iGallons = int(fSquareFeet / fFeetPerGallon)
    return iGallons

def getLaborHours(fLaborHoursPerGallon, iTotalGallons): #calculates labor hours required

    fTotalHours = fLaborHoursPerGallon * iTotalGallons
    return fTotalHours

def getLaborCost(fTotalLaborHours, fLaborChargePerHour): #calculates total labor cost

    fCost = fTotalLaborHours * fLaborChargePerHour
    return fCost

def getPaintCost(iTotalGallons, fPaintPrice): #calculates total paint cost

    fCost = iTotalGallons * fPaintPrice
    return fCost

def getSalesTax(sState): #return the tax rate based on state abbreviation.

    sState = sState.upper()
    if sState == "CT":
        return 0.06
    elif sState == "MA":
        return 0.0625
    elif sState == "ME":
        return 0.085
    elif sState == "NH":
        return 0.0
    elif sState == "RI":
        return 0.07
    elif sState == "VT":
        return 0.06
    else:
        return 0.0

def showCostEstimate(sLastName, fPaintCost, fLaborCost, fTaxRate, iGallons, fLaborHours, fTotalCost):

    fTaxAmount = fTotalCost * fTaxRate                     # Calculate tax amount based on total cost 
    fGrandTotal = fTotalCost + fTaxAmount

    output_lines = [
        f"--- Cost Estimate for {sLastName} ---",
        f"Gallons of Paint: {iGallons}",
        f"Labor Hours: {fLaborHours:.2f}",
        f"Paint Cost: ${fPaintCost:.2f}",
        f"Labor Cost: ${fLaborCost:.2f}",
        f"Tax Rate: {fTaxRate:.4f}",
        f"Tax Amount: ${fTaxAmount:.2f}",
        f"Total Cost: ${fGrandTotal:.2f}"]

    # Print to screen
    for line in output_lines:
        print(line)

# Write to file
    filename = f"{sLastName}_PaintJobOutput.txt"
    try:
        with open(filename, "w") as file:
            for line in output_lines:
                file.write(line + "\n")
        print(f"\nFile created: {filename}")
    except IOError:
        print("\nError: Could not write to file.")

def main():
    #1. Input Section
    print("---Pagan's Paint Job Estimator---")
    fSquareFeet = float(input("Enter Square feet of the Wall: "))
    fPaintPrice = float(input("Enter Paint Price per Gallon: "))
    fFeetPerGallon = float(input("Enter Feet per Gallon of paint: "))
    fLaborHoursPerGallon = float(input("Enter Labor Hours per Gallon: "))
    fLaborChargePerHour = float(input("Enter Painting Labor charge per hour: "))

    #3. State Input
    sState = input("Enter the state for the job (e.g., MA, CT): ")
    
    #4. Last Name Input
    sLastName = input("Enter the customer's last name: ")
    #5. Calculations
    iTotalGallons = getGallonsOfPaint(fSquareFeet, fFeetPerGallon)
    fTotalLaborHours = getLaborHours(fLaborHoursPerGallon, iTotalGallons)
    fTotalPaintCost = getPaintCost(iTotalGallons, fPaintPrice)
    fTotalLaborCost = getLaborCost(fTotalLaborHours, fLaborChargePerHour)
    fTaxRate = getSalesTax(sState)
    
    fSubTotalCost = fTotalPaintCost + fTotalLaborCost
    #6. Output
    showCostEstimate(sLastName, fTotalPaintCost, fTotalLaborCost, fTaxRate, iTotalGallons, fTotalLaborHours, fSubTotalCost)

if __name__== "__main__":
    main()
