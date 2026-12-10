def total(items: list[float]) -> float:
    return sum(items)

name: str = "Charan"
age: int = 22
prices: list[float] = [9.99, 4.50]
nickname: str | None = None

print(name, age)
print("Total:", total(prices))

# Experiment: does Python stop this?
age = "hello"
print("Age is now:", age)