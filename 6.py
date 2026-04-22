IP = {'0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10'}  

IP_1 = set(input('Введите IP 1 отдела ').split())
IP_2 = set(input('Введите IP 2 отдела ').split())
IP_3 = set(input('Введите IP 3 отдела ').split())

all_IP = IP_1 | IP_2 | IP_3
total_IP = IP - all_IP

print(*sorted(total_IP))