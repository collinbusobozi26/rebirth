from reborn import collatz_sequence


def analyse_range(start, end):
    results = []
    for n in range(start, end+1):
        sequence = collatz_sequence(n)
        iterations = len(sequence) -1
        maximum = max (sequence)

        results.append([n,iterations, maximum])


    return results

start = int(input("Enter starting integer:"))
end = int(input("Enter ending integer:"))

if 1<= start <= end:
    results = analyse_range(start, end)
    print("Number| Iterations| Maximum")
    print(f"{'Number':>10} {'Iterations':>12} {'Maximum':>12}")

    for row in results:
        print(f"{row[0]:>10} {row[1]:>12} {row[2]:>12}")
else:
    print("Invalid range")
            