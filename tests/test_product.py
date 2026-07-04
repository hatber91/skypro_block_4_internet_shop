from unittest.mock import patch

from src.product import Product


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
