"""
Prac 6
Estimate 20min
Actual: 23min
"""

class ProgrammingLanguage:
    """Represent programming language."""

    def __init__(self, name="", typing="", reflection=False, year=0000):
        self.name = name
        self.typing = typing
        self.reflection = reflection
        self.year = year

    def is_dynamic(self):
        return self.typing.lower() == "dynamic"

    def __str__(self):
        return f"{self.name}, {self.typing} Typing, Reflection={self.reflection}, First appeared in {self.year}"