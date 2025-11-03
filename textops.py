# textops.py
import fire

class TextOps:
    def upper(self, s: str):
        "Uppercase a string."
        return s.upper()

    def repeat(self, s: str, n: int = 2, sep: str = " "):
        "Repeat text n times with a separator."
        return sep.join([s] * n)

if __name__ == "__main__":
    fire.Fire(TextOps)