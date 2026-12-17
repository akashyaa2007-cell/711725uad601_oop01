from enum import Enum


class Light(Enum):
    RED = "red"
    GREEN = "green"
    AMBER = "amber"

    def next(self):
        order = list(Light)
        return order[(order.index(self) + 1) % len(order)]

    @property
    def seconds(self):
        times = {
            Light.RED: 30,
            Light.GREEN: 25,
            Light.AMBER: 5
        }
        return times[self]


light = Light.RED

for _ in range(4):
    print(light.name, light.seconds)
    light = light.next()