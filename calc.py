# calc.py
import fire

def add(a: float, b: float = 0):
    """Add two numbers."""
    return a + b

if __name__ == "__main__":
    fire.Fire(add)