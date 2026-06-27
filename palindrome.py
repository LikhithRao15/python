a = input("Enter a string: ")
reverse = a[::-1]
print(reverse)
print("palindrome" if (a == reverse) else "not palindrome")
