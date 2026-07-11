from unittest.mock import patch

import pytest

from src.product import LawnGrass, Product, Smartphone


def test_product_init(product_1: Product) -> None:
    """Проверяет корректность создания объекта Product"""

    assert product_1.name == "Samsung Galaxy S23 Ultra"
    assert product_1.description == "256GB, Серый цвет"
    assert product_1.price == 180000.0
    assert product_1.quantity == 5


def test_new_product() -> None:
    """Проверяет создание товара через класс-метод."""

    product_data = {
        "name": "Xiaomi Redmi Note 11",
        "description": "1024GB, Синий",
        "price": 31000.0,
        "quantity": 14,
    }

    product = Product.new_product(product_data)

    assert product.name == "Xiaomi Redmi Note 11"
    assert product.description == "1024GB, Синий"
    assert product.price == 31000.0
    assert product.quantity == 14


def test_new_product_duplicate(product_1: Product) -> None:
    """Проверяет объединение одинаковых товаров."""

    product_data = {
        "name": "Samsung Galaxy S23 Ultra",
        "description": "256GB, Серый цвет",
        "price": 200000.0,
        "quantity": 3,
    }

    product = Product.new_product(product_data, [product_1])

    assert product.quantity == 8
    assert product.price == 200000.0


def test_price_setter_positive(product_1: Product) -> None:
    """Проверяет установку положительной цены."""

    product_1.price = 190000.0

    assert product_1.price == 190000.0


def test_price_setter_negative(product_1: Product, capsys) -> None:
    """Проверяет, что отрицательная цена не устанавливается."""

    product_1.price = -100

    captured = capsys.readouterr()

    assert captured.out == "Цена не должна быть нулевая или отрицательная\n"
    assert product_1.price == 180000.0


def test_price_setter_zero(product_1: Product, capsys) -> None:
    """Проверяет, что нулевая цена не устанавливается."""

    product_1.price = 0

    captured = capsys.readouterr()

    assert captured.out == "Цена не должна быть нулевая или отрицательная\n"
    assert product_1.price == 180000.0


@patch("builtins.input", return_value="y")
def test_price_decrease_confirmed(mock_input, product_1: Product) -> None:
    """Проверяет подтвержденное понижение цены."""

    product_1.price = 100000.0

    assert product_1.price == 100000.0


@patch("builtins.input", return_value="n")
def test_price_decrease_cancelled(mock_input, product_1: Product) -> None:
    """Проверяет отмену понижения цены."""

    product_1.price = 100000.0

    assert product_1.price == 180000.0


def test_product_str(product_1: Product) -> None:
    """Проверяет строковое представление товара."""

    assert str(product_1) == "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт."


def test_product_add(product_1: Product, product_2: Product) -> None:
    """Проверяет сложение двух товаров."""

    assert product_1 + product_2 == 2580000.0


def test_smartphone_init() -> None:
    """Проверяет создание смартфона."""

    smartphone = Smartphone(
        "Samsung Galaxy S23 Ultra",
        "256GB, Серый цвет, 200MP камера",
        180000.0,
        5,
        95.5,
        "S23 Ultra",
        256,
        "Серый",
    )

    assert smartphone.name == "Samsung Galaxy S23 Ultra"
    assert smartphone.price == 180000.0
    assert smartphone.quantity == 5
    assert smartphone.efficiency == 95.5
    assert smartphone.model == "S23 Ultra"
    assert smartphone.memory == 256
    assert smartphone.color == "Серый"


def test_lawn_grass_init() -> None:
    """Проверяет создание газонной травы."""

    grass = LawnGrass(
        "Газонная трава",
        "Элитная трава для газона",
        500.0,
        20,
        "Россия",
        "7 дней",
        "Зеленый",
    )

    assert grass.name == "Газонная трава"
    assert grass.price == 500.0
    assert grass.quantity == 20
    assert grass.country == "Россия"
    assert grass.germination_period == "7 дней"
    assert grass.color == "Зеленый"


def test_add_same_class_products() -> None:
    """Проверяет сложение товаров одного класса."""

    smartphone_1 = Smartphone("Samsung", "Описание", 100000.0, 2, 90.0, "S23", 256, "Черный")
    smartphone_2 = Smartphone("Iphone", "Описание", 150000.0, 3, 95.0, "15", 512, "Белый")

    assert smartphone_1 + smartphone_2 == 650000.0


def test_add_different_class_products() -> None:
    """Проверяет ошибку при сложении товаров разных классов."""

    smartphone = Smartphone("Samsung", "Описание", 100000.0, 2, 90.0, "S23", 256, "Черный")
    grass = LawnGrass("Трава", "Описание", 500.0, 10, "Россия", "7 дней", "Зеленый")

    with pytest.raises(TypeError):
        smartphone + grass


def test_product_and_smartphone_cannot_be_added() -> None:
    """Проверяет, что Product и Smartphone нельзя сложить."""

    product = Product("Обычный товар", "Описание", 1000.0, 10)
    smartphone = Smartphone("Samsung", "Описание", 100000.0, 2, 90.0, "S23", 256, "Черный")

    with pytest.raises(TypeError):
        product + smartphone


def test_print_mixin_product(capsys) -> None:
    """Проверяет печать при создании Product."""

    Product("Товар", "Описание", 100.0, 5)

    captured = capsys.readouterr()

    assert "Product('Товар', 'Описание', 100.0, 5)" in captured.out


def test_print_mixin_smartphone(capsys) -> None:
    """Проверяет печать при создании Smartphone."""

    Smartphone("Samsung", "Описание", 100000.0, 2, 90.0, "S23", 256, "Черный")

    captured = capsys.readouterr()

    assert "Smartphone('Samsung', 'Описание', 100000.0, 2)" in captured.out


def test_product_zero_quantity() -> None:
    """Проверяет ошибку при создании товара с нулевым количеством."""

    with pytest.raises(ValueError) as exc_info:
        Product("Бракованный товар", "Неверное количество", 1000.0, 0)

    assert str(exc_info.value) == "Товар с нулевым количеством не может быть добавлен"
