from fastapi import FastAPI, HTTPException
from fastapi.params import Path, Query
from fastapi.responses import HTMLResponse, JSONResponse, Response

app = FastAPI()

all_products = [
    {"id": 1, "name": "Айфон", "category": "Электроника", "price": 100000, "count": 0},
    {"id": 2, "name": "Самсунг", "category": "Электроника", "price": 100, "count": 10},
    {"id": 3, "name": "Робот пылесос", "category": "Пылесосы", "price": 299, "count": 17},
    {"id": 4, "name": "Браслет", "category": "Акссесуары", "price": 483478975238, "count": 3},
    {"id": 5, "name": "Чехол", "category": "Акссесуары","price": 300, "count": 0}
]

@app.get("/")
def read_root():
    otvet = "<h1>Hello World!</h1>"
    return HTMLResponse(otvet)

@app.get("/products/")
def get_all_products():
    return all_products[:3]

@app.get("/products/category/{category}")
def get_products_by_category(category: str):
    products = [product for product in all_products if product["category"].lower() == category]
    if not products:
        raise HTTPException(
            status_code=404, detail="Такой категории нет в наличии")
    return products[:3]

@app.get("/products/name/{name}")
def get_product_by_name(name: str):
    products = [product for product in all_products if product["name"].lower() == name]
    if not products:
        raise HTTPException(
            status_code=404, detail="Такого продукта нет в наличии")
    return products[:3]

@app.get("/products/in-stock")
def get_products_in_stock():
    in_stock = [product for product in all_products if product["count"] > 0]
    if not in_stock:
        raise HTTPException(status_code=404, detail="Нет товаров в наличии")
    return in_stock[:3]

@app.get("/products/min-price")
def get_cheapest_product():
    cheapest = all_products[0]
    for product in all_products[1:]:
        if product["price"] < cheapest["price"]:
            cheapest = product
    if not all_products:
        raise HTTPException(status_code=404, detail="Список товаров пустой")
    return cheapest[:3]

@app.get("/products/max-price")
def get_most_expensive_product():
    most_expensive = all_products[0]
    for product in all_products[1:]:
        if product["price"] > most_expensive["price"]:
            most_expensive = product
    if not all_products:
        raise HTTPException(status_code=404, detail="Список товаров пустой")
    return most_expensive[:3]