## 1.Input()
name = input("please enter your name: ")
print("hello",name)


## 2.input() Returns a String
age = input("Please enter your age: ")
print(age)

# print(age + 1) input() 返回的内容默认都是字符串 str，不是数字。

## 4. String vs Number
a = input("First number: ")
b = input("Second number: ")

# Because both a and b are strings.
print(a + b)

a = int(input("First number: "))
b = int(input("Second number: "))
print(a + b)
