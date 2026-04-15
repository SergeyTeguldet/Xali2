money = int(input("Введите ваш баланс: "))
price = 200
age = int(input("Введите ваш возраст: "))
min_age = 18
count = 100
total_seats = 100
booked = 80

def can_buy_ticket(money, price):
    if money >= price:
        return "билет оплачен, проходит!"
    else:
        return "недостаточно средств для окупки"

def is_allowed_by_age(age, min_age):
    if age >= min_age:
        return "возраст подходит,проход разрешен"
    else:
        return f"вход только с {min_age} лет, извини, но тебе нельзя"

def total_cost(price, count):
    return f"общая стоимость за {count} билетов: {price * count} рублей"

def is_place_available(total_seats, booked):
    if total_seats > booked:
        return "свободные места есть, проходите!"
    else:
        return "к сожалению, все места заняты"

print(can_buy_ticket(money, price))
print(is_allowed_by_age(age, min_age))
print(total_cost(price, count))
print(is_place_available(total_seats, booked))