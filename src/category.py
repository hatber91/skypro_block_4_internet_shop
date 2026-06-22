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

    @property
    def products(self) -> str:
        """Возвращает список товаров в виде строки"""

        result = ""

        for product in self.__products:
            result += f"{product.name}, {product.price} руб. Остаток: {product.quantity} шт.\n"

        return result

    def add_product(self, product: Product) -> None:
        """Добавляет товар в категорию"""

        self.__products.append(product)
        Category.product_count += 1
