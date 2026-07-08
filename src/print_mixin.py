class PrintMixin:
    """Миксин для вывода информации о созданном объекте."""

    def __init__(self, *args, **kwargs) -> None:
        print(repr(self))
        super().__init__(*args, **kwargs)
