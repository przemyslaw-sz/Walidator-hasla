print('\n STWÓRZ HASŁO')
print('Hasło musi mieć:')
print('Minimum 8 znaków')
print('Przynajmeniej 1 wielką literę')
print('Minimum 1 cyfrę')
print('Minimum 1 znak specjalny')

haslo = input('Podaj hasło zgodnie z kryteriami: ')
ma_znak = False 
ma_cyfre = False 
ma_znak_specjalny = False
znaki_specjalne = "!@#$%^&*()"
    
for znak in haslo:
    if znak.isupper():
        ma_znak = True
    elif znak.isdigit():
        ma_cyfre = True
    elif znak in znaki_specjalne:
        ma_znak_specjalny = True

if len(haslo) >= 8 and ma_znak and ma_cyfre and ma_znak_specjalny:
    print('\n Hasło dobrze skonfigurowane')
else:
    print('\n Hasło błędnie skonfigurowane')