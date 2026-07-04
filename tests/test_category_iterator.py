from src.category import Category
from src.category_iterator import CategoryIterator


def test_category_iterator(category: Category) -> None:
    """Проверяет итератор товаров категории."""

    iterator = CategoryIterator(category)

    products = []

    for product in iterator:
        products.append(product.name)

    assert products == ["Samsung Galaxy S23 Ultra", "Iphone 15"]
