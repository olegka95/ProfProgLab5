import csv
import os

FILENAME = "input.csv"
DIRECTORY = "."
EXPENSIVE_PRICE = 1000
TYPE_PIECE = "piece"
TYPE_WEIGHT = "weight"

# Базовый класс товара
class Product:

    def __init__(self, article, name, price):

        setattr(self, "article", article)
        setattr(self, "name", name)
        setattr(self, "price", price)

    
    # Перегрузка repr
    def __repr__(self):

        return (f"Product(article={self.article}, "
                f"name={self.name}, "
                f"price={self.price})")

    
    # Статический метод
    @staticmethod
    def is_expensive(price):

        return price > EXPENSIVE_PRICE



# Штучный товар
class PieceProduct(Product):

    def __init__(self,
                 article,
                 name,
                 quantity,
                 price):

        super().__init__(article, name, price)

        setattr(self, "quantity", quantity)

    def __repr__(self):

        return (f"PieceProduct("
                f"article={self.article}, "
                f"name={self.name}, "
                f"quantity={self.quantity}, "
                f"price={self.price})")



# Весовой товар
class WeightProduct(Product):

    def __init__(self,
                 article,
                 name,
                 weight,
                 price):

        super().__init__(article, name, price)

        setattr(self, "weight", weight)

    def __repr__(self):

        return (f"WeightProduct("
                f"article={self.article}, "
                f"name={self.name}, "
                f"weight={self.weight}, "
                f"price={self.price})")



# Коллекция товаров
class ProductCollection:

    def __init__(self):

        setattr(self, "products", [])

        setattr(self, "_index", 0)

    
    # Добавление товара
    def add_product(self, product):

        self.products.append(product)

    
    # Доступ по индексу
    def __getitem__(self, index):

        return self.products[index]

    
    # Итератор
    def __iter__(self):

        self._index = 0

        return self

    def __next__(self):

        if self._index >= len(self.products):
            raise StopIteration

        product = self.products[self._index]

        self._index += 1

        return product

    
    # Генератор дорогих товаров
    def expensive_products(self):

        for product in self.products:

            if Product.is_expensive(product.price):
                yield product

    
    # Сортировка по имени
    def sort_by_name(self):

        self.products.sort(
            key=lambda product: product.name
        )

    
    # Сортировка по цене
    def sort_by_price(self):

        self.products.sort(
            key=lambda product: product.price
        )

    
    # Сохранение в CSV
    def save_to_csv(self, filename):

        with open(filename,
                  "w",
                  newline="",
                  encoding="utf-8") as file:

            writer = csv.writer(file)

            # Заголовки
            writer.writerow([
                "type",
                "article",
                "name",
                "amount",
                "price"
            ])

            # Данные
            for product in self.products:

                # Поштучный товар
                if isinstance(product, PieceProduct):

                    writer.writerow([
                        TYPE_PIECE,
                        product.article,
                        product.name,
                        product.quantity,
                        product.price
                    ])

                # Весовой товар
                elif isinstance(product, WeightProduct):

                    writer.writerow([
                        TYPE_WEIGHT,
                        product.article,
                        product.name,
                        product.weight,
                        product.price
                    ])

    
    # Загрузка из CSV
    @staticmethod
    def load_from_csv(filename):

        collection = ProductCollection()

        with open(filename,
                  "r",
                  encoding="utf-8") as file:

            reader = csv.DictReader(file)

            for row in reader:

                # Поштучный товар
                if row["type"] == TYPE_PIECE:

                    product = PieceProduct(
                        row["article"],
                        row["name"],
                        int(row["amount"]),
                        float(row["price"])
                    )

                # Весовой товар
                else:

                    product = WeightProduct(
                        row["article"],
                        row["name"],
                        float(row["amount"]),
                        float(row["price"])
                    )

                collection.add_product(product)

        return collection



# Подсчет количества файлов

def count_files(directory):

    count = 0

    for item in os.listdir(directory):

        path = os.path.join(directory, item)

        if os.path.isfile(path):
            count += 1

    return count



# Главная функция

def main():

    # Количество файлов
    files_count = count_files(DIRECTORY)
    print(f"Количество файлов: {files_count}")

    
    # Загрузка данных
    products = ProductCollection.load_from_csv(
        FILENAME
    )

    
    # Все товары
    print("\nВсе товары:")

    for product in products:
        print(product)

    
    # Доступ по индексу
    print("\nПервый товар:")
    print(products[0])

    
    # Сортировка по имени
    print("\nСортировка по имени:")
    products.sort_by_name()

    for product in products:
        print(product)

    
    # Сортировка по цене
    print("\nСортировка по цене:")
    products.sort_by_price()

    for product in products:
        print(product)

    
    # Генератор дорогих товаров
    print("\nДорогие товары:")

    for product in products.expensive_products():
        print(product)

    
    # Добавление новых товаров
    milk = PieceProduct(
        "A100",
        "Молоко",
        20,
        89
    )

    apples = WeightProduct(
        "A101",
        "Яблоки",
        3.5,
        140
    )

    products.add_product(milk)
    products.add_product(apples)

    
    # Сохранение
    products.save_to_csv(FILENAME)

    print("\nДанные сохранены.")



# Запуск программы

main()#тестовый комментарий
#тестовый комментарий branch1
#Изменение в ветке branch-conflict-1
#Изменение в ветке branch-conflict-2, провоцирующее конфликт
