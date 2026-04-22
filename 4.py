CRU = set(input('Введите разведчиков ЦРУ ').split())
MI_6 = set(input('Введите разведчиков МИ-6 ').split())
KGB = set(input('Введите разведчиков КГБ ').split())

shpiyon = CRU & MI_6
not_shpiyon = KGB & shpiyon
is_shpiyon = shpiyon - not_shpiyon

print(*sorted(is_shpiyon, reverse=True))


