# Python Learning - Day 1

## Today

Today's goal is to move from Java basics to Python basics.

We will focus on:

- output
- variables
- `if` statements
- `for` loops

## 1. Output

In Python, output is usually done with `print()`.

Java:

```java
System.out.println("Hello");
```

Python:

```python
print("Hello")
```

## 2. Variables

Python does not require you to write the type when creating a variable.

Java:

```java
int age = 18;
String name = "Tom";
```

Python:

```python
age = 18
name = "Tom"
```

You can print variables directly:

```python
print(name)
print(age)
```

You can also combine text and variables:

```python
print("My name is", name)
print(f"My age is {age}")
```

## 3. if Statements

Python uses indentation instead of `{}`.

Java:

```java
if (age >= 18) {
    System.out.println("Adult");
}
```

Python:

```python
if age >= 18:
    print("Adult")
```

Important rules:

- a condition ends with `:`
- the code block is shown by indentation

More complete example:

```python
score = 85

if score >= 90:
    print("A")
elif score >= 60:
    print("Pass")
else:
    print("Fail")
```

## 4. for Loops

Java:

```java
for (int i = 0; i < 5; i++) {
    System.out.println(i);
}
```

Python:

```python
for i in range(5):
    print(i)
```

`range(5)` means:

```text
0, 1, 2, 3, 4
```

## Java vs Python

- `System.out.println(...)` -> `print(...)`
- `if (...) {}` -> `if condition:`
- `for (int i = 0; i < n; i++)` -> `for i in range(n):`
- Python usually does not use `;`
- Python uses indentation instead of braces

## Day 1 Practice

Create a file named `day1_practice.py` and finish these tasks:

1. Define `name` and `age`, then print:

```text
My name is xxx, I am xx years old
```

2. Define `score`

- if score is at least 60, print `Pass`
- otherwise print `Fail`

3. Use a `for` loop to print `0` to `4`

## Run

In this folder, run:

```powershell
python day1_practice.py
```

## Next

After you finish, send me your code and I will review it with you.
