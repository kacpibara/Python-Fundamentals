import os
import csv
import random
import string

## ZADANIE 1
def my_function(my_folder):
    sum = 0
    for root, dirs, files in os.walk(my_folder):
        for file in files:
            if file.endswith('.txt'):
                with open(os.path.join(root, file), 'r') as f:
                    for line in f:
                        number = int(line.strip())
                        sum += number
    return sum

total_sum = my_function('C:\\Users\\Kacper\\PycharmProjects\\PPY\\LAB4\\my_folder1')

print(total_sum)

## ZADANIE 2

import random

def losuj_slowo(nazwa_pliku):
    with open(nazwa_pliku, 'r', encoding='utf-8') as plik:
        hasla = plik.read().splitlines()
    return random.choice(hasla)

def zapisz_wynik(nickname, points):
    with open('wyniki.txt', 'a', encoding='utf-8') as plik:
        plik.write(f"{nickname};{points}\n")

nickname = input('Podaj Nickname: ')
wylosowane_haslo = losuj_slowo('C:\\Users\\Kacper\\PycharmProjects\\PPY\\LAB4\\hasla_wisielec.txt')
odkryte_haslo = ["_"] * len(wylosowane_haslo)
used_letters = set()
points = 100
lives = 10

while "_" in odkryte_haslo and lives > 0:
    print(" ".join(odkryte_haslo))
    print(f"Pozostałe życia: {lives}, Punkty: {points}")
    litera = input('Zgadnij literę: ').lower()

    if litera in used_letters:
        print("Ta litera została już użyta.")
    elif litera in wylosowane_haslo:
        used_letters.add(litera)
        print("Dobra litera!")
        for index, char in enumerate(wylosowane_haslo):
            if char == litera:
                odkryte_haslo[index] = litera
    else:
        used_letters.add(litera)
        print("Nie ma takiej litery w haśle.")
        lives -= 1
        points -= 10

if "_" not in odkryte_haslo:
    print("Gratulacje! Odgadłeś hasło:", wylosowane_haslo)
else:
    print("Niestety, przegrałeś. Hasło to:", wylosowane_haslo)
    points -= 100

print("Pozostałe punkty:", points)
zapisz_wynik(nickname, points)

## ZADANIE 3

def random_string(max_length):
    length = random.randint(1, max_length)
    return ''.join(random.choices(string.ascii_letters + string.punctuation, k=length))

def anonymize_data(input_file, output_file):
    with open(input_file, 'r', newline='', encoding='utf-8') as infile:
        reader = csv.reader(infile, delimiter=';')
        with open(output_file, 'w', newline='', encoding='utf-8') as outfile:
            writer = csv.writer(outfile, delimiter=';')
            for row in reader:
                name = random_string(20)
                surname = random_string(20)
                if '@' in row[2]:
                    email_local, email_domain = row[2].split('@')
                    email = random_string(20) + '@' + email_domain
                else:
                    email = "undefined@undefined.com"
                loan = row[3]
                writer.writerow([name, surname, email, loan])

anonymize_data('C:\\Users\\Kacper\\PycharmProjects\\PPY\\LAB4\\departament.csv', 'C:\\Users\\Kacper\\PycharmProjects\\PPY\\LAB4\\departament_anonymized.csv')








