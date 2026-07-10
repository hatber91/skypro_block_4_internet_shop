import pytest

from src.category import Category
from src.product import LawnGrass, Product, Smartphone


def test_category_init(category: Category) -> None:
    """Проверяет создание категории."""

    assert category.name == "Смартфоны"
    assert category.description == "Смартфоны для повседневного использования"


def test_category_products_getter(category: Category) -> None:
    """Проверяет геттер товаров."""

    assert len(category.products) == 2
    assert category.products[0].name == "Samsung Galaxy S23 Ultra"
    assert category.products[1].name == "Iphone 15"


def test_add_product(category: Category) -> None:
    """Проверяет добавление товара в категорию."""

    product = Product('55" QLED 4K', "Фоновая подсветка", 123000.0, 7)

    category.add_product(product)

    assert len(category.products) == 3
    assert category.products[-1].name == '55" QLED 4K'
    assert category.products[-1].price == 123000.0
    assert category.products[-1].quantity == 7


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

    assert category.products[-1].name == "Обычный товар"
    assert category.products[-1].price == 1000.0
    assert category.products[-1].quantity == 10


def test_add_product_accepts_smartphone(category: Category) -> None:
    """Проверяет добавление смартфона."""

    smartphone = Smartphone("Samsung", "Описание", 100000.0, 2, 90.0, "S23", 256, "Черный")

    category.add_product(smartphone)

    assert category.products[-1].name == "Samsung"
    assert category.products[-1].price == 100000.0
    assert category.products[-1].quantity == 2


def test_add_product_accepts_lawn_grass(category: Category) -> None:
    """Проверяет добавление газонной травы."""

    grass = LawnGrass("Трава", "Описание", 500.0, 10, "Россия", "7 дней", "Зеленый")

    category.add_product(grass)

    assert category.products[-1].name == "Трава"
    assert category.products[-1].price == 500.0
    assert category.products[-1].quantity == 10


def test_add_product_rejects_not_product(category: Category) -> None:
    """Проверяет ошибку при добавлении не товара."""

    with pytest.raises(TypeError):
        category.add_product("не товар")


def test_middle_price() -> None:
    """Проверяет расчет средней цены товаров."""

    product1 = Product("Товар 1", "Описание", 100.0, 10)
    product2 = Product("Товар 2", "Описание", 200.0, 5)
    product3 = Product("Товар 3", "Описание", 300.0, 3)

    category = Category("Категория", "Описание", [product1, product2, product3])

    assert category.middle_price() == 200.0


def test_middle_price_empty_category() -> None:
    """Проверяет среднюю цену в пустой категории."""

    category = Category("Пустая категория", "Описание", [])

    assert category.middle_price() == 0
