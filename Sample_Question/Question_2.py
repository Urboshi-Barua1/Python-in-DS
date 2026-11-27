n = int(input("Enter a positive integer: "))

even_sum = 0
count_odd = 0
div_sum = 0
average = 0

if n > 0:
    for i in range(1, n + 1):
        if i % 2 == 0:
            even_sum = even_sum + i
        else:
            count_odd = count_odd + 1
        
        if i % 3 == 0 and i % 5 == 0:
            div_sum = div_sum + i
    
    average = sum(range(1, n + 1))/n

print("\nSum of all even numbers:", even_sum)
print("Number of odd numbers:", count_odd)
print("Sum of numbers divisible by both 3 and 5:", div_sum)
print("Average of all integers:", average)