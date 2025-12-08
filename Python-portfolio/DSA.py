def bubblesort(theSeq):
    n = len(theSeq)
    count = 0
    swapped = True

    while swapped:
       swapped = False
       count += 1

       for i in range(n-1):
            for j in range(n-i-1):
                if theSeq[j] > theSeq[j+1]:
                    tmp = theSeq[j]
                    theSeq[j] = theSeq[j+1]
                    theSeq[j+1] = tmp
                    swapped = True
    return theSeq, count
 


# Get input
theSeq = list(map(int, input().split()))  # User must enter space-separated numbers
sorted_list, passes = bubblesort(theSeq)
print("Sorted:", sorted_list)
print("Passes:", passes)

        
