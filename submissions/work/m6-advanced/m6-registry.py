class Exporter:
    registry = {}

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        Exporter.registry[cls.fmt] = cls

    @classmethod
    def create(cls, fmt):
        return cls.registry[fmt]()

    def export(self, rows):
        raise NotImplementedError


class CsvExporter(Exporter):
    fmt = "csv"

    def export(self, rows):
        return "\n".join(",".join(map(str, row)) for row in rows)


class JsonExporter(Exporter):
    fmt = "json"

    def export(self, rows):
        return str([list(row) for row in rows])


print(sorted(Exporter.registry))

rows = [(1, "Asha"), (2, "Ravi")]

print(Exporter.create("csv").export(rows))
print(Exporter.create("json").export(rows))