#Project-Visualising the collatz conjencture, returning the length and the sequence of each number in question-
def collatz_sequence(n:int) ->list[int]:
    sequence = [n]

    while n!=1:
        if n%2==0:
            n = n//2
        else:
            n = 3*n + 1
        
        sequence.append(n)

    return sequence    

if __name__ == "__main__":
    number = int(input("starting number: "))

    print("starting number:", number)
    if number > 0:
        print(collatz_sequence(number))
    else:
        print("Please enter a positive integer.") 

    number_of_length = len(collatz_sequence(number))
    print("number of interations for the number", number, "is", number_of_length-1)
    print("sequence length:", number_of_length)
    print("maximum value in the sequence:", max(collatz_sequence(number)))
    print("minimum value in the sequence:", min(collatz_sequence(number)))
    print("Average of the numbers in the sequence:", sum(collatz_sequence(number))/number_of_length)
    print("The sum of the numbers that appear in the sequence is:", sum (collatz_sequence(number)))
    #iterations are 1 unit less than the length
        