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

    number = int(input("Enter a positive integer: "))

    if number > 0:

        sequence = collatz_sequence(number)
        print(sequence)

        number_of_length = len(sequence)

        print("Number of iterations for the number", number,
              "is", number_of_length - 1)

        print("Sequence length:", number_of_length)

        print("Maximum value in the sequence:", max(sequence))

        print("Minimum value in the sequence:", min(sequence))

        print("Average of the numbers in the sequence:",
              sum(sequence) / number_of_length)

        print("The sum of the numbers that appear in the sequence:",
              sum(sequence))

    else:
        print("Please enter a positive integer.")
