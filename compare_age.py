# compare_age.py

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def compare_age(self, other):
        if self.age < other.age:
            return f"{other.name} mendan katta."
        elif self.age > other.age:
            return f"{other.name} mendan kichik."
        else:
            return f"{other.name} men bilan teng yoshda."



if __name__ == "__main__":
    p1 = Person("Sardor", 24)
    p2 = Person("Jasur", 36)
    p3 = Person("Laylo", 24)

    print(p1.compare_age(p2)) 
    print(p2.compare_age(p1)) 
    print(p1.compare_age(p3)) 

    # 2 chi vazifa 

def is_palindrome(x: int) -> bool:
    if x < 0:
        return False
    
    original = x
    reversed_num = 0

    while x > 0:
        digit = x % 10
        reversed_num = reversed_num * 10 + digit
        x //= 10
    
    return original == reversed_num


print(is_palindrome(121))    
print(is_palindrome(-121))   
print(is_palindrome(10))    
