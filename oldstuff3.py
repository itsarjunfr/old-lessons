numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
fruits = ['apple', 'banana', 'cherry', 'date']

print(numbers[2])

print(fruits[::-1])

even = [x for x in numbers if x % 2 == 0]
print(even)

def starts_with_a(string):
    return string[0] == 'a'
fruits_filter = list(filter(starts_with_a, fruits))
print(fruits_filter)

def square(x):
    return x^2
squared_numbers = list(map(square, numbers))
print(squared_numbers)

for index, fruit in enumerate(fruits):
    print (index, fruit)
    
color = ('red', 'yellow', 'red', 'brown')
for f, c in zip(color, fruits):
    print(f, c)
    