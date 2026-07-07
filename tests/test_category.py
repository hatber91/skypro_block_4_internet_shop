import pytest

from src.category import Category
from src.product import LawnGrass, Product, Smartphone


def test_category_init(category: Category) -> None:
    """Проверяет создание категории."""

    assert category.name == "Смартфоны"
    assert category.description == "Смартфоны для повседневного использования"


def test_category_products_getter(category: Category) -> None:
    """Проверяет геттер товаров."""

    assert category.products == (
        "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт.\n" "Iphone 15, 210000.0 руб. Остаток: 8 шт.\n"
    )


def test_add_product(category: Category) -> None:
    """Проверяет добавление товара в категорию."""

    product = Product('55" QLED 4K', "Фоновая подсветка", 123000.0, 7)

    category.add_product(product)

    assert '55" QLED 4K, 123000.0 руб. Остаток: 7 шт.\n' in category.products
    assert Category.product_count == 3


def test_category_count(category: Category) -> None:
    """Проверяет счетчик категорий."""

    assert Category.category_count == 1


def test_product_count(category: Category) -> None:
    """Проверяет счетчик товаров."""

    assert Category.product_count == 2


def test_category_str(category: Category) -> None:
    """Проверяет строковое представление категории."""

    assert str(category) == "Смартфоны, количество продуктов: 13 шт."


def test_add_product_accepts_product(category: Category) -> None:
    """Проверяет добавление обычного товара."""

    product = Product("Обычный товар", "Описание", 1000.0, 10)

    category.add_product(product)

    assert "Обычный товар, 1000.0 руб. Остаток: 10 шт.\n" in category.products


def test_add_product_accepts_smartphone(category: Category) -> None:
    """Проверяет добавление смартфона."""

    smartphone = Smartphone("Samsung", "Описание", 100000.0, 2, 90.0, "S23", 256, "Черный")

    category.add_product(smartphone)

    assert "Samsung, 100000.0 руб. Остаток: 2 шт.\n" in category.products


def test_add_product_accepts_lawn_grass(category: Category) -> None:
    """Проверяет добавление газонной травы."""

    grass = LawnGrass("Трава", "Описание", 500.0, 10, "Россия", "7 дней", "Зеленый")

    category.add_product(grass)

    assert "Трава, 500.0 руб. Остаток: 10 шт.\n" in category.products


def test_add_product_rejects_not_product(category: Category) -> None:
    """Проверяет ошибку при добавлении не товара."""

    with pytest.raises(TypeError):
        category.add_product("не товар")
