from product import product_details
def test_product_details():
    expected_output=(
    "Product Name: Dell Laptop\n"           
    "Product ID: P1001\n"
    "Quantity: 10\n"
    "Price: 75000\n"
    )
    assert product_details("Dell Laptop","P1001","10",75000) == expected_output
