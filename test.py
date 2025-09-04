car = {
  "brand": "Toyota",
  "model": "Prius",
  "year": 2019
}

print(car["brand"])  # Toyota
print(car["model"])  # Prius
print(car["year"])   # 2019
print(car)

for key in car:
    print(f"{key} {car[key]}")
        
    