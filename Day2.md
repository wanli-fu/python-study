# Python Learning - Day 2

## Today

Today's goal is to let the program receive user input.

We will focus on:

- `input()`
- strings and numbers
- `int()` type conversion
- simple calculations

## 1. input()

In Python, `input()` reads what the user types.

```python
name = input("Please enter your name: ")
print("Hello,", name)
```

When the program runs, it will wait for the user to type something.

## 2. input() Returns a String

This is very important:

`input()` returns a string by default.

Example:

```python
age = input("Please enter your age: ")
print(age)
```

Even if the user enters `18`, Python still treats it as text.

## 3. Convert String to Number

If you want to do math, you need to convert the string.

```python
age = int(input("Please enter your age: "))
print(age + 1)
```

`int()` means: convert to integer.

## 4. String vs Number

Look at this example:

```python
a = input("First number: ")
b = input("Second number: ")

print(a + b)
```

If the input is `5` and `3`, the result is:

```text
53
```

Why?

Because both `a` and `b` are strings.

Correct version:

```python
a = int(input("First number: "))
b = int(input("Second number: "))

print(a + b)
```

Now the result is:

```text
8
```

## 5. Java vs Python

Java:

```java
Scanner sc = new Scanner(System.in);
int age = sc.nextInt();
```

Python:

```python
age = int(input("Please enter your age: "))
```

Python is much shorter, but you must remember the type conversion.

## Day 2 Practice

Create a file named `day2_practice.py` and complete these tasks:

1. Ask the user to enter their name, then print:

```text
Hello, xxx
```

2. Ask the user to enter their age, then print:

```text
Next year you will be xx
```

3. Ask the user to enter two numbers, then print:

- sum
- difference
- product

## Example

```text
Please enter your name: wlzfw
Hello, wlzfw
Please enter your age: 18
Next year you will be 19
First number: 5
Second number: 3
sum = 8
difference = 2
product = 15
```

## Run

```powershell
python day2_practice.py
```

## Next

After you finish, send me your code and I will review it with you.
