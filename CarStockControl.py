# Simulate car part stock using a dictionary
car_parts_stock = {
    "balata": 15,
    "buji": 50,
    "yağ filtresi": 30,
    "hava filtresi": 25,
    "fren diski": 8,
    "triger kayışı": 12,
    "silecek": 40
}

# Get part name from user
part_name = input("Lütfen stok durumunu öğrenmek istediğiniz araba parçasının adını girin (örn: balata): ").lower()

# Check stock
if part_name in car_parts_stock:
    quantity = car_parts_stock[part_name]
    print(f"{part_name.capitalize()} depoda mevcut. Kalan miktar: {quantity} adet.")
else:
    print(f"{part_name.capitalize()} depoda bulunmamaktadır veya stokta kalmamıştır.")
