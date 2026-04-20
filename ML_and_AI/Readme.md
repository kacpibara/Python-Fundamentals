Do tej pory to my, jako programiści, pisaliśmy reguły. Na przykład: "Jeśli konwersja wynosi ponad 10%, to kampania jest sukcesem".
<br>
W Machine Learningu odwracamy ten proces: podajemy komputerowi dane z przeszłości, a algorytm sam znajduje w nich ukryte reguły i zależności matematyczne. Dzięki temu może przewidywać przyszłość (to właśnie znaczy "model predykcyjny").

Najprostszy, ale powszechnie używany w biznesie model: <br>
- Regresję Liniową. 

Wyobraź sobie, że dział marketingu planuje nową kampanię na Wielkanoc. Szacują, że wygenerują 2500 kliknięć, ale szef pyta: "Ile dzięki temu będziemy mieli konwersji (sprzedaży)?".

Zamiast zgadywać, nakarmimy model naszymi dotychczasowymi danymi z pliku CSV, aby znalazł korelację między kliknięciami a konwersjami, a następnie poprosimy go o prognozę!

W każdym modelu predykcyjnym dzielimy dane na dwie części:

- Zmienna niezależna / Cechy (oznaczane wielką literą X): 
    - To dane, na podstawie których wnioskujemy. U nas to będą kliknięcia. Scikit-learn zawsze oczekuje, że X będzie tabelą (czyli 2D), dlatego podajemy to w podwójnych nawiasach: df[['clicks']].

- Zmienna zależna / Cel (oznaczany małą literą y): 
    - To, co chcemy przewidzieć. U nas to konwersje. To jest pojedynczy wektor, więc używamy pojedynczych nawiasów: df['conversions'].

Samo trenowanie modelu w bibliotece scikit-learn ogranicza się do 3 banalnie prostych linijek:

```python
from sklearn.linear_model import LinearRegression

model = LinearRegression() # 1. Wybieramy algorytm
model.fit(X, y)            # 2. Trenujemy model na naszych danych (to tu dzieje się "magia" ML)
wynik = model.predict(nowe_dane) # 3. Przewidujemy wynik dla nowych, nieznanych danych
```


Czym jest Prompt Engineering?

To sztuka takiego formułowania zapytań (promptów), aby model zwrócił dokładnie to, czego oczekujemy w sposób powtarzalny i ustrukturyzowany. W kodzie z API OpenAI prompt nie jest tylko jednym zdaniem. Dzieli się go najczęściej na role:

- System
    - nadaje modelowi "osobowość" i sztywne zasady (np. "Jesteś asystentem analityka, odpowiadaj krótko i tylko w formacie JSON").

- User 
    – to właściwe zadanie i dane wejściowe