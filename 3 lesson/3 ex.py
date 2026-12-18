# Пользователь вводит Имя, Возраст и Город, сформировать
# приветственное сообщение путем форматирования 3-мя способами

first_name = input('Введите имя:')
age = int(input('Введите возраст:'))
city = input('Введите город:')
# info = 'Hello %(first_name)s, \nage %(age)d, \ncity %(city)s \nGoodbye' % {
#     'first_name': first_name,
#     'age': age,
#     'city': city,
# }
# info = (
#     'Hello {first_name}, \n'
#     'age {age}, \n'
#     'city {city} \n'
#     'Goodbye'
# ).format(
#     first_name=first_name,
#     age=age,
#     city=city,
# )
info = f'Hello {first_name}, \nage {age}, \ncity {city} \nGoodbye'
print(info)
