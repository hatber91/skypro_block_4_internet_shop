import pytest

from src.base_product import BaseProduct
from src.product import Product


def test_base_product_cannot_be_created() -> None:
    """Проверяет, что BaseProduct является абстрактным классом."""

    with pytest.raises(TypeError):
        BaseProduct()  # type: ignore[abstract]


def test_product_is_base_product() -> None:
    """Проверяет, что Product является наследником BaseProduct."""

    product = Product("Товар", "Описание", 100.0, 5)

    assert isinstance(product, BaseProduct)
