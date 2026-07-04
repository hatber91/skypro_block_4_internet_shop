from src.category import Category
from src.product import Product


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
