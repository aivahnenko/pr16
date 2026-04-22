a = input('введите данные на основном сервере ').split()
b = input('введите данные на резервном сервере ').split()

primary_set = set(a)
backup_set = set(b)

new_set = primary_set & backup_set
print('Общие ', *sorted(new_set))

Neew_set = primary_set - backup_set
print('Потерянные ', *sorted(Neew_set))