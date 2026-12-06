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


number = int(input("Enter a positive integer: "))

if number > 0:
    print(collatz_sequence(number))
else:
    print("Please enter a positive integer.")     