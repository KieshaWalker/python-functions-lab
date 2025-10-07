def calculate_area_triangle(base, height):
    """Calculate the area of a triangle given its base and height."""
    return 0.5 * base * height
print('Exercise 1:', calculate_area_triangle(10, 5))


def simple_interest(principal, rate, time):
    """Calculate simple interest."""
    return (principal * rate * time) / 100

print('Exercise 2:', simple_interest(1000, 5, 2))

def apply_discount(price, discount):
    """Apply a discount to a price."""
    return price - (price * discount / 100)

print('Exercise 3:', apply_discount(100, 25))

def convert_temperature(temp, scale):
    """Convert temperature between Celsius and Fahrenheit."""
    if scale == 'C':
        return (temp * 9.0/5.0) + 32
    elif scale == 'F':
        return (temp - 32) * 5.0/9.0
    else:
        raise ValueError("Scale must be 'C' or 'F'")
    
print('Exercise 4: Convert 0°C to Fahrenheit:', convert_temperature(0, 'C')) 
print('Exercise 4: Convert 32°F to Celsius:', convert_temperature(32, 'F')) 

def sum_to(n):
    return sum(range(1, n + 1))

print('Exercise 5:', sum_to(6))

def largest(x,y,z):
    return max(x,y,z)

print('Exercise 6:', largest(1, 2, 3))
print('Exercise 6:', largest(3, 2, 100))
print('Exercise 6:', largest(1, 3, 28))


def calculate_tip(bill,tip_percent):
    return bill * (tip_percent / 100)
print('Exercise 7:', calculate_tip(50, 20))
             
def product(array):
    result = 1
    for num in array:
        result *= num
    return result

print('Exercise 8:', product([2, 5, 5]))
print('Exercise 8:', product([-1, 4]))

def basic_calculator(num1, num2, op):
    if op == '+':
        return num1 + num2
    elif op == 'subtract':
        return num1 - num2
    elif op == '*':
        return num1 * num2
    elif op == '/':
        if num2 != 0:
            return num1 / num2
        else:
            return "Error: Division by zero"
    else:
        return "Error: Invalid operator"
print('Exercise 9 Result:', basic_calculator(10, 5, "subtract"))
print('Exercise 9 Result:', basic_calculator(10, 5, "+"))
print('Exercise 9 Result:', basic_calculator(10, 5, "*"))
print('Exercise 9 Result:', basic_calculator(10, 5, "/"))
