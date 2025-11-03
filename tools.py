# tools.py
import fire

def greet(name: str = "world"):
    return f"Hello, {name}!"

class Math:
    def mul(self, a: int, b: int): return a * b
    def pow(self, base: float, exp: float = 2): return base ** exp

TOOLBOX = {
    "greet": greet,
    "math": Math(),
}

if __name__ == "__main__":
    fire.Fire(TOOLBOX)