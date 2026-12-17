from item import Item


class Book(Item):
    def __init__(self, title, author, available=1):
        super().__init__(title, author)
        self.available = available

    @classmethod
    def from_line(cls, line):
        title, author, available = line.split(";")
        return cls(title, author, int(available))

    def describe(self):
        return f"{self.title} by {self.author} ({self.available} available)"

    def loan_days(self):
        return 14

    def __repr__(self):
        return f"Book({self.title!r}, {self.author!r}, {self.available})"
