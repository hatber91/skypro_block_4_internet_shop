import pytest

from src.category import Category
from src.product import Product


@pytest.fixture
def product_1() -> Product:
    """Возвращает тестовый товар."""

    return Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет", 180000.0, 5)


@pytest.fixture
def product_2() -> Product:
    """Возвращает тестовый товар."""

    return Product("Iphone 15", "512GB, Gray space", 210000.0, 8)


@pytest.fixture
def category(product_1: Product, product_2: Product) -> Category:
    """Возвращает тестовую категорию."""

    Category.category_count = 0
    Category.product_count = 0

    return Category(
        "Смартфоны",
        "Смартфоны для повседневного использования",
        [product_1, product_2],
    )
