str_IP1 = set(input('Введите первую строку IP ').split())
str_IP2 = set(input('Введите вторую строку IP ').split())
str_IP3 = set(input('Введите третью строку IP ').split())

in_all = str_IP1 & str_IP2 & str_IP3
all_ips = str_IP1 | str_IP2 | str_IP3
result = all_ips - in_all

print(*sorted(result))