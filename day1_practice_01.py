print("Hello, Python!")
print("内容")
# 这是你的第一个变量
name = "wlzfw"

## 1. output 输出
print("欢迎你开始学习 Python，", name)

# 试着修改下面这两个数字，然后重新运行程序
a = 5
b = 3

print("a + b 的结果是：", a + b)

print("这是打印测试3")


## 2. 变量 variables
name = "Tom"
age = 18
city = "beijing"
print(name)
print(age)

print ("My name is", name)

""" f 放在字符串前面，表示字符串里可以直接放变量
{age} 会被替换成变量 age 的值
print(...) 把最终结果输出出来 """

# 核心就是：

# f"..." 表示格式化字符串
# {变量名} 可以放多个
# {} 里还可以写简单表达式
print(f"My age is {age}")
print(f"my name is {name}, I am {age} years old, and I live in {city}.")


## 3. if Statements if声明
# if age >= 18: 这一行最后有 :
# 下一行前面有缩进（通常 4 个空格）
# 这个缩进的内容，就属于 if 的代码块
if age >= 18:
    print("Adult")

score = 85

if score >= 90:
    print("A")
elif score >= 60:
    print("pass")
else:
    print("Fail")

## 4. for Loops
i = 10 
for i in range(5):
    print(i)
