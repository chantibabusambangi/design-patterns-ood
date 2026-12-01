
from abc import ABC, abstractmethod
import xml.etree.ElementTree as ET


# =====================================
# 1. Target Interface
# =====================================

class ProductService(ABC):
    @abstractmethod
    def get_product(self, product_id: int) -> dict:
        pass

# =====================================
# 2. Existing APIs old
# =====================================

class LegacyInventoryAPI:

    def get_product_xml(self, product_id: int) -> str:
        return """
        <product>
            <product_code>101</product_code>
            <product_name>Laptop</product_name>
            <product_price>55000</product_price>
            <available_stock>20</available_stock>
        </product>
        """


class ModernInventoryAPI:

    def get_product_json(self, product_id: int) -> dict:
        return {
            "id": product_id,
            "product": "Laptop",
            "cost": 55000,
            "quantity": 20
        }


# =====================================
# 3. Adapters
# =====================================

class XMLProductAdapter(ProductService):

    def __init__(self, legacy_api: LegacyInventoryAPI) -> None:
        self.legacy_api = legacy_api

    def get_product(self, product_id: int) -> dict:

        xml_data: str = self.legacy_api.get_product_xml(product_id)
        root = ET.fromstring(xml_data)
        print("the root in xmlproduct adapter is :",  root)

        return {
            "product_id": int(root.find("product_code").text),
            "name": root.find("product_name").text,
            "price": int(root.find("product_price").text),
            "stock": int(root.find("available_stock").text)
        }


class JSONProductAdapter(ProductService):

    def __init__(self, api: ModernInventoryAPI) -> None:
        self.api = api

    def get_product(self, product_id: int) -> dict:

        data: dict = self.api.get_product_json(product_id)

        return {
            "product_id": data["id"],
            "name": data["product"],
            "price": data["cost"],
            "stock": data["quantity"]
        }


# =====================================
# 4. Client
# =====================================

class ProductController:

    def __init__(self, service: ProductService) -> None:
        self.service = service

    def show_product(self, product_id: int) -> None:

        product: dict = self.service.get_product(product_id)

        print(f"ID    : {product['product_id']}")
        print(f"Name  : {product['name']}")
        print(f"Price : ₹{product['price']}")
        print(f"Stock : {product['stock']}")


# =====================================
# 5. Client Code
# =====================================

if __name__ == "__main__":

    xml_adapter = XMLProductAdapter(LegacyInventoryAPI())
    json_adapter = JSONProductAdapter(ModernInventoryAPI())

    controller = ProductController(xml_adapter)

    print("Using XML API:")
    controller.show_product(101)

    controller = ProductController(json_adapter)

    print("\nUsing JSON API:")
    controller.show_product(101)
