Flask to tzw. mikroframework webowy do Pythona. Jego zadaniem jest nasłuchiwanie na żądania (ang. requests) od użytkownika (np. z przeglądarki internetowej) i odsyłanie odpowiednich odpowiedzi (ang. responses).

Zasada działania jest prosta:

- Przeglądarka pyta o adres (tzw. ścieżkę lub endpoint), np. http://localhost:5000/.

- Flask sprawdza w Twoim kodzie Pythona, czy napisałeś funkcję przypisaną do tej ścieżki (tzw. routing).

- Funkcja wykonuje swoją logikę (np. pobiera Twój profil ze słownika) i zwraca go do przeglądarki.

Oto jak wygląda absolutnie minimalna aplikacja we Flasku:
```python
from flask import Flask # 1. Importujemy framework

app = Flask(__name__)   # 2. Tworzymy instancję aplikacji

@app.route('/')         # 3. Definiujemy ścieżkę (routing) - tutaj to strona główna "/"
def home():             # 4. Funkcja, która się wykona po wejściu na ten adres
    return "Witaj na mojej nowej stronie!"

if __name__ == '__main__':
    app.run(debug=True) # 5. Uruchamiamy serwer (debug=True sprawia, że serwer sam się resetuje po zmianie kodu)
```
(Znak @app.route('/') to tzw. dekorator. Jest to funkcja owijająca inną funkcję. Było o nich w Twoim wykładzie z uczelni, ale na ten moment musisz tylko wiedzieć, że to one "łączą" adres URL z Twoją funkcją w Pythonie).

Gdy ktos wysyła zapytanie do Twojej aplikacji na serwerze, nie chce dostać w odpowiedzi ładnego zdania jak "Welcome to my profile: name: Kacper...". Taki tekst jest trudny do przetworzenia dla innych programów.

Maszyny i systemy (np. procesy ETL) wymieniają się ustrukturyzowanymi danymi. Branżowym standardem jest JSON (JavaScript Object Notation). Wygląda on niemal identycznie jak pythonowy słownik!

Flask ułatwia tworzenie API do granic możliwości. Dostarcza wbudowaną funkcję jsonify, która automatycznie zamienia Twoje słowniki (lub listy) na format JSON i dodaje odpowiednie nagłówki HTTP informujące przeglądarkę: "Hej, to nie jest zwykła strona tekstowa, to są surowe dane API!".

Najpierw musimy doimportować tę funkcję z Flaska:

```python
from flask import Flask, jsonify
```

A następnie po prostu "owinąć" nasz słownik tą funkcją w instrukcji return

```python
@app.route('/example')
def example_api():
    data = {'status': 'success', 'code': 200}
    return jsonify(data)
```