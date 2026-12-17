from item import Item


class Book(Item):
    def __init__(self, title, author, copies=1):
        super().__init__(title, author)
        self._copies = copies

    @property
    def available(self):
        return self._copies

    def borrow(self):
        if self._copies > 0:
            self._copies -= 1
            return True
        return False

    def give_back(self):
        self._copies += 1

    def describe(self):
        return f"{self.title} by {self.author} ({self._copies} available)"

    def loan_days(self):
        return 14

    @classmethod
    def from_line(cls, line):
        title, author, copies = line.split(";")
        return cls(title, author, int(copies))

    def __repr__(self):
        return f"Book({self.title!r}, {self.author!r}, {self._copies})"