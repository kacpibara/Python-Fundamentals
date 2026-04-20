Organizacja Środowiska

W pracy z Pythonem absolutnym standardem jest izolowanie zależności projektów za pomocą wirtualnych środowisk, aby uniknąć konfliktów między bibliotekami.

```bash
python -m venv venv
# Aktywacja (Windows)
venv\Scripts\activate
```

Zarządzanie zależnościami
Wszystkie używane biblioteki (np. Flask, pandas, scikit-learn) zapisujemy do pliku requirements.txt:

```bash
pip freeze > requirements.txt
```

Aby zainstalować pakiety pobrane z GitHuba na nowym komputerze, wpisujemy:
```bash
pip install -r requirements.txt
```

Wyrażenia listowe (List Comprehensions)

Python pozwala na tworzenie list w locie w bardzo zwięzły i czytelny sposób, zastępując wielolinijkowe pętle `for`.

zamiast pisać
```python
squares = []
for x in range(5):
    squares.append(x * x)
```
możemy użyć wyrażenia listowego:
```python
squares = [x * x for x in range(5)]
# Wynik: [0, 1, 4, 9, 16]
```

To sprawia, że kod jest szybszy i bardziej elegancki.

Lista

W Pythonie lista to uporządkowana i zmienna kolekcja obiektów.

- Jest dynamiczna: 
    - Listy mogą swobodnie rosnąć i maleć w czasie działania programu na Twoje życzenie, bez konieczności deklarowania ich rozmiaru.

- Jest heterogeniczna: 
    - W jednej liście możesz swobodnie mieszać obiekty różnych typów.


Tworzenie Listy
Listę tworzymy wprost (tzw. lista literalna), umieszczając elementy w nawiasach kwadratowych [] i rozdzielając je przecinkami.
```python
# Lista zawierająca różne typy danych (napisy i liczby)
    car_details = ['Toyota', 'RAV4', 2.2, 60807] 

    # Możesz też stworzyć całkowicie pustą listę
    found = []
```

Aby dodać nowy element na sam koniec istniejącej listy, wywołujemy na niej wbudowaną metodę `.append()`
```python
    found.append('Honda')
```

Python posiada potężny i bardzo czytelny operator in, który pozwala błyskawicznie sprawdzić, czy dany obiekt znajduje się w liście. Możesz też użyć jego zaprzeczenia not in

```python
    vowels = ['a', 'e', 'i', 'o', 'u']

    # Dodaj literę 'u' tylko wtedy, gdy jeszcze jej tam nie ma
    if 'u' not in found:
        found.append('u')
```

Słowniki (Dictionaries)

Listy to zbiory ułożone jeden po drugim. Czasami jednak potrzebujemy czegoś więcej. Tutaj wkraczają słowniki (w Pythonie typ dict). 
Słownik to zbiór par: 
**klucz oraz wartość**. Zamiast odwoływać się do elementu przez jego numer (indeks), odwołujesz się przez jego nazwę (klucz). To fundament wielu struktur danych i odpowiedzi z API (np. plików JSON).

Tworzenie słownika

Słowniki tworzymy używając nawiasów klamrowych {}.

```python
# Tworzymy profil kandydata
candidate = {
    'name': 'Jan',
    'experience_years': 3,
    'current_role': 'Frontend Developer'
}
```

Aby pobrać wartość, podajemy jej klucz w nawiasach kwadratowych.
```python
print(candidate['name'])  # Wyświetli: Jan
```

Słowniki są mutowalne (zmienne). Jeśli przypiszesz wartość do nieistniejącego klucza, Python po prostu go stworzy. Jeśli klucz już istnieje – zaktualizuje jego wartość.
```python
# Dodanie nowej pary klucz-wartość
candidate['target_role'] = 'Python Developer'

# Modyfikacja istniejącej wartości
candidate['experience_years'] = 4
```

Kontrola przepływu

W Pythonie pętla for działa inaczej niż klasyczne pętle znane z C++ czy JavaScriptu (gdzie definiuje się licznik). W Pythonie pętla for to w rzeczywistości pętla foreach – przechodzi element po elemencie przez całą kolekcję (listę, słownik, zbiór).

Przechodzenie przez listę jest niezwykle intuicyjne i przypomina czytanie po angielsku.

```python
technologies = ['Python', 'Flask', 'Linux']

for tech in technologies:
    print(tech)
```

Słowniki są nieco inne, bo mają i klucz, i wartość. Z pomocą przychodzi wbudowana metoda .items(), która pozwala nam w jednej pętli "rozpakować" obie te rzeczy jednocześnie.

Przy okazji wprowadzimy tutaj potężne narzędzie Pythona – f-stringi (od formatted string literals). Dodając literę f przed cudzysłowem, możemy wstrzykiwać zmienne bezpośrednio do tekstu, używając nawiasów klamrowych {}.

```python
candidate_info = {'name': 'Kacper', 'role': 'Python Developer'}

# Zauważ, że podajemy dwie zmienne: key oraz value
for key, value in candidate_info.items():
    print(f"Klucz: {key} zawiera wartość: {value}")
```
(F-stringi to absolutny standard branżowy – są szybkie, czytelne i zrekruterzy na pewno zwrócą uwagę na to, czy z nich korzystasz).

Funkcje

W profesjonalnym programowaniu unikamy pisania tego samego kodu wielokrotnie (to zasada DRY – Don't Repeat Yourself). Jeśli masz fragment kodu, który wykonuje określone zadanie (np. wypisuje profil użytkownika, czyści dane z pliku CSV, albo odpytuje model AI), zamykasz go w funkcję.

W Pythonie funkcję tworzymy za pomocą słowa kluczowego def, po którym nadajemy jej nazwę (pamiętaj: snake_case!), otwieramy nawiasy (gdzie możemy podać parametry/argumenty) i stawiamy dwukropek.

```python
def say_hello():
    print("Cześć! Uczę się Pythona.")
```

Aby funkcja zadziałała, musimy ją wywołać:
```python
say_hello()
```

Funkcje stają się potężne, gdy mogą przyjmować dane wejściowe – tzw. argumenty.
```python
def greet_user(username):
    print(f"Witaj w systemie, {username}!")

greet_user("Kacper")  # Wyświetli: Witaj w systemie, Kacper!
```

Zamiast tylko wyświetlać wynik (co przydaje się głównie do podglądu), funkcje najczęściej zwracają przetworzone dane do dalszego użycia w programie. Używamy do tego słowa return. Gdy Python natrafi na return, kończy działanie funkcji i "wypluwa" wynik.

```python
def multiply(a, b):
    result = a * b
    return result

# Zwrócony wynik możemy przypisać do nowej zmiennej
calculation = multiply(5, 4)
print(calculation)  # Wyświetli: 20
```


Magiczny blok if __name__ == '__main__':

Każdy plik w Pythonie posiada wbudowaną, ukrytą zmienną o nazwie __name__.
- Jeśli uruchamiasz plik bezpośrednio w terminalu (np. wpisując python app.py), Python automatycznie przypisuje tej zmiennej wartość '__main__'.
- Jeśli jednak zaimportujesz ten plik w innym skrypcie (tak jak importuje się moduły), zmienna ta przyjmie po prostu nazwę pliku (czyli 'app').

Wyobraź sobie, że piszesz świetną funkcję (taką jak Twoje display_profile) i chcesz jej użyć w innym projekcie. Jeśli zrobisz import app, Python przeczyta cały Twój plik z góry na dół i od razu wykona funkcję display_profile(my_profile), wypisując dane na ekran, zanim w ogóle zdążysz cokolwiek zrobić w nowym pliku!

Aby temu zapobiec, chronimy "kod wykonawczy" takim blokiem:
```python
def display_profile(profile_data):
    # ... definicja funkcji ...

# Ten kod wykona się TYLKO, gdy uruchomisz app.py bezpośrednio!
if __name__ == '__main__':
    my_profile = {'name': 'Kacper'}
    display_profile(my_profile)
```

We Flasku w tym miejscu uruchamia się serwer WWW.