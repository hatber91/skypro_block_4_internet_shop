from src.category import Category


def test_category_init(category: Category) -> None:
    """Проверяет корректность создания объекта Category."""

    assert category.name == "Смартфоны"
    assert category.description == "Смартфоны для повседневного использования"
    assert len(category.products) == 2


def test_category_count(category: Category) -> None:
    """Проверяет подсчёт количества категорий."""

    assert Category.category_count == 1


def test_product_count(category: Category) -> None:
    """Проверяет подсчёт количества товаров."""

    assert Category.product_count == 2
