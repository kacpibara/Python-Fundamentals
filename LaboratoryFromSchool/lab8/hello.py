from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

#To jest nasza statyczna baza danych
stock = [
    {'item': 'RC_Car',
    'price': 100.00,
    'quantity': 10},
    {'item': 'RC_Plane',
    'price': 200.00,
    'quantity': 5},
    {'item': 'RC_Boat',
    'price': 150.00,
    'quantity': 7},
    {'item': 'RC_Helicopter',
    'price': 250.00,
    'quantity': 3}
]

@app.route('/') # to jest dekorator, który mówi, że funkcja poniżej ma być wywołana, gdy wejdziemy na stronę główną (/ - czyli bezpośrednio po adresie strony)
def index():
    return render_template('index.html') # zwracamy plik index.html, który znajduje się w folderze templates

@app.route('/stock/html') # to jest dekorator, który mówi, że funkcja poniżej ma być wywołana, gdy wejdziemy na stronę /stock/html
def render_stock_html():
    return render_template('stock.html', stock=stock) # zwracamy plik stock.html, który znajduje się w folderze templates, przekazując do niego zmienną stock - czyli nasza bazę danych

@app.route('/html/text', methods=['GET', 'POST']) 
def text_form():
    if request.method == 'POST': # jeśli metoda to POST, to znaczy, że formularz został wysłany
        received_text = request.form.get('text') # pobieramy wartość z pola o nazwie 'text' z formularza
        received_text2 = request.form.get('text2')# pobieramy wartość z pola o nazwie 'text2' z formularza
        print("Received text:", received_text, received_text2) # wypisujemy wartość w konsoli
        return "Received text: " + received_text + ' ' + received_text2 # zwracamy wartość na stronie
    return render_template('text_form.html') # jeśli metoda to GET, to zwracamy formularz i będziemy czkeąć na jego wypełnienie

@app.route('/hello/<name>') # to jest dekorator, który mówi, że funkcja poniżej ma być wywołana, gdy wejdziemy na stronę /hello/<name>, gdzie name to dowolny ciąg znaków
def hello_name(name): # funkcja przyjmuje argument name, który jest przekazany z adresu strony
    return 'Hello, ' + name # zwracamy napis Hello, i przekazane imię

@app.route('/stock')
def get_stock():
    return jsonify(stock) # zwracamy naszą bazę danych w formacie JSON

@app.route('/stock/item/<item>') # to jest dekorator, który mówi, że funkcja poniżej ma być wywołana, gdy wejdziemy na stronę /stock/item/<item>, gdzie item to dowolny ciąg znaków
def get_stock_item(item): # funkcja przyjmuje argument item, który jest przekazany z adresu strony
    for d in stock: # dla każdego elementu w bazie danych
        if d.get('item') == item: # jeśli nazwa wartości klucza 'item' jest równa przekazanemu argumentowi
            return jsonify(d) # zwracamy ten element w formacie JSON
    return jsonify({'error': 'item not found'}) # jeśli nie znaleziono elementu, zwracamy błąd

@app.route('/stock', methods=['POST']) # to jest dekorator, który mówi, że funkcja poniżej ma być wywołana, gdy wejdziemy na stronę /stock i wyślemy żądanie POST. 
def add_item():
    stock.append(request.json) # dodajemy do naszej bazy danych nowy element, który przyszedł w formacie JSON
    return jsonify(stock) # zwracamy naszą bazę danych w formacie JSON

@app.route('/stock/update_price/<item>', methods=['PUT']) # to jest dekorator, który mówi, że funkcja poniżej ma być wywołana, gdy wejdziemy na stronę /stock/update_price/<item> i wyślemy żądanie PUT.
def update_price(item):
    data = request.get_json() # pobieramy dane z żądania w formacie JSON
    new_price = data.get('price') # pobieramy nową cenę z danych
    
    for product in stock:
        if product['item'] == item:
            product['price'] = new_price # aktualizujemy cenę dla produktu o nazwie item
            return jsonify({"message": f"Price for {item} updated successfully to {new_price}"}) # zwracamy informację o sukcesie
    
    return jsonify({"message": f"Item '{item}' not found"}), 404 # jeśli nie znaleziono produktu, zwracamy błąd 404

@app.route('/stock/delete_item/<item>', methods=['DELETE']) # to jest dekorator, który mówi, że funkcja poniżej ma być wywołana, gdy wejdziemy na stronę /stock/delete_item/<item> i wyślemy żądanie DELETE.
def delete_item(item):
    global stock # deklarujemy, że chcemy użyć zmiennej stock zdefiniowanej na początku pliku
    stock = [product for product in stock if product['item'] != item] # usuwamy produkt o nazwie item z naszej bazy danych
    return jsonify({"message": f"Item '{item}' deleted successfully"}) # zwracamy informację o sukcesie

if __name__ == '__main__':
    app.run(debug=True) # uruchamiamy naszą aplikację na porcie 5000
