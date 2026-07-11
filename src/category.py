from src.product import Product


class Category:
    """Класс для описания категории товаров"""

    name: str
    description: str
    __products: list[Product]

    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: list[Product]) -> None:
        self.name = name
        self.description = description
        self.__products = products

        Category.category_count += 1
        Category.product_count += len(products)

    def __str__(self) -> str:
        """Возвращает строковое представление категории."""

        total_quantity = 0

        for product in self.__products:
            total_quantity += product.quantity

        return f"{self.name}, количество продуктов: {total_quantity} шт."

    def middle_price(self) -> float:
        """Возвращает среднюю цену товаров в категории."""

        try:
            total_price = 0.0

            for product in self.__products:
                total_price += product.price

            return total_price / len(self.__products)

        except ZeroDivisionError:
            return 0

    @property
    def products(self) -> list[Product]:
        """Возвращает список товаров."""

        return self.__products

    @property
    def product_objects(self) -> list[Product]:
        """Возвращает список объектов товаров."""

        return self.__products

    def add_product(self, product: object) -> None:
        """Добавляет товар в категорию"""

        if not isinstance(product, Product):
            raise TypeError("Можно добавлять только товары или их наследников")

        self.__products.append(product)
        Category.product_count += 1
