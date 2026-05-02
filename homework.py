# Get input from user
start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))

even = []
odd = []
squares = []

for i in range(start,end+1):
    sq = i*i
    squares.append(sq)
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)
# Display results
print("\nAll square values:", squares)
print("Even square values:", even)
print("Odd square values:", odd)