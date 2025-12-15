#real estate analyzer

#prompt user for a property sales value and then return a float
#keep prompting until we get a valid float

def getFloatInput (s_prompt):
    while True:
        #show prompt and read line from user
       
        s_user_input = input(s_prompt + " ")
        try:
            #attempt to con string to a float
            f_value = float(s_user_input)
            if f_value <= 0:
                print("Number greater than 0")
                continue
           
            return f_value
        except ValueError:
            print("Input number greater than 0")
           
           
def getMedian(l_sorted_values):
    #compute median of a sorted list
    #determine how many items are in the list
    i_count = len(l_sorted_values)
    #defensive programming
    if i_count == 0:
        raise ValueError("Median is undefined for empty list")
    #integer midpoint
    i_mid = i_count // 2
   
    if i_count % 2 == 1:
        return float(l_sorted_values[i_mid])
       
    f_left_middle = l_sorted_values[i_mid - 1]
    f_right_middle = l_sorted_values[i_mid]
    f_median = (f_left_middle + f_right_middle) / 2.0
    return f_median

def get_yes_no(s_prompt):
    while True:
        s_answer = input(s_prompt + " ").strip()
       
        if s_answer in ("Y", "y"):
            return True
        elif s_answer in ("N", "n"):
            return False
           
def main():
    print("Real Estate Analyzer")
   
    #create a list
    l_sales = []
    #input loop for all entries
    while True:
        f_sales_price = getFloatInput("Enter property value")
       
        l_sales.append(f_sales_price)
       
        b_another = get_yes_no("Enter a value Y or N")
        if not b_another: #error
            break
           
    #sort from smallest up
    l_sales.sort()
    #print a header
    print(f"\n With {len(l_sales)} entries:")
   
    for i_index, f_value in enumerate(l_sales, start=1):
        print(f"Property {i_index} ${f_value:,.2f}")
       
    #min values
    f_min = min(l_sales)
    #max
    f_max = max(l_sales)
    #sum
    f_total = sum(l_sales)
    #average
    f_average = f_total / len(l_sales)
    #median
    f_median = getMedian(l_sales)
   
    #commission
    f_commission = f_total * 0.03
   
    #OUTPUT
    print(f"Minimum: ${f_min:,.2f}")
    print(f"Maximum: ${f_max:,.2f}")
    print(f"total: ${f_total:,.2f}")    
    print(f"Average: ${f_average:,.2f}")    
    print(f"Median: ${f_median:,.2f}")
    print(f"commission: ${f_commission:,.2f}")
   
if __name__ == "__main__":
    main()
