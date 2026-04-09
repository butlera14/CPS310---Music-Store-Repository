class Product: 

    def __init__(self, productNumber, name, price, brand, color, year, instrumentType, quantity, description):
        self.name = name
        self.price = price
        self.brand = brand
        self.color = color
        self.year = year
        self.instrumentType = instrumentType
        self.quantity = quantity
        self.description = description

    def displayInfo(self):
        print("Name: " + self.name + "\nProduct Number: " + self.productNumber + "\nBrand: " + self.brand + "\nColor: " + self.color +
              "\nYear: " + str(self.year) + "\nInstrument: " + self.instrumentType + "\nQuantity: " + str(self.quantity) + "\nDescription: " + self.description)

