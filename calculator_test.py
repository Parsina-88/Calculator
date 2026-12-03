print("===== My Calculator =====")

num1 = float(input("Enter First Number="))
operator = input("Use One Of This (+ - * /)=")
num2 = float(input("Enter Second Number="))

if operator == "+":
    result = num1 + num2

elif operator == "-":
    result = num1 - num2

elif operator == "*":
    result = num1 * num2

elif operator == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result="تقسیم بر صفر امکان پذیر نیست!"
else:
    result="عملیات نامعتبر است!"
print("Result=", result)
