W świecie analityki danych, inżynierii danych i Machine Learningu absolutnym królem w Pythonie jest biblioteka Pandas. To narzędzie, które pozwala wczytywać, filtrować, grupować i modyfikować ogromne zbiory danych (to właśnie litera "T" - Transform, z akronimu ETL).

Głównym obiektem, na którym będziemy teraz pracować, jest DataFrame (Ramka Danych). Najłatwiej wyobrazić ją sobie jako arkusz w Excelu lub tabelę w bazie danych (np. wspomnianym w ogłoszeniu ClickHouse). Składa się ona z wierszy (indeksów) i kolumn (cech).

Tak jak Flaska, Pandasa musimy zainstalować w naszym środowisku wirtualnym:

```python
pip install pandas
```

W kodzie przyjęło się importować tę bibliotekę pod skróconą nazwą (tzw. aliasem) pd – to ogólnoświatowy standard, którego trzymają się wszyscy programiści Pythona.

```python
import pandas as pd
```

Pandas genialnie łączy się ze strukturami, które już znasz – słownikami i listami! Możemy stworzyć tabelę przekazując do Pandasa słownik, w którym klucze to nazwy kolumn, a wartości to listy z danymi.

```python
# Słownik z danymi
campaign_data = {
    'campaign_name': ['Black Friday', 'Cyber Monday', 'Christmas Sale'],
    'clicks': [1000, 1500, 2000],
    'conversions': [125, 225, 185]
}

# Konwersja słownika na DataFrame
df = pd.DataFrame(campaign_data)

print(df)
```
Terminal wyświetli to w pięknej, tabelarycznej formie.

(Zauważ, że Pandas automatycznie dodał numery wierszy od 0 po lewej stronie – to tzw. indeks).

w procesach ETL (Extract, Transform, Load) właśnie wykonaliśmy "E" (wyciągnęliśmy dane z naszego słownika) oraz "L" (załadowaliśmy je do struktury DataFrame).

W branży marketingu internetowego nikt nie analizuje samych surowych kliknięć. Analityków i systemy AI interesują wskaźniki (tzw. KPI). Najpopularniejszym z nich jest Conversion Rate (Współczynnik Konwersji), czyli procent osób, które po kliknięciu faktycznie dokonały zakupu.

W czystym Pythonie musielibyśmy napisać pętlę for, przejść przez każdą wartość i liczyć to ręcznie. Pandas wykorzystuje jednak zjawisko zwane wektoryzacją. Oznacza to, że możemy wykonywać operacje matematyczne na całych kolumnach jednocześnie!

Tworzenie nowej kolumny na podstawie obliczeń
Wystarczy odwołać się do nowej nazwy kolumny i podać wzór matematyczny:

```python
# Wzór: (konwersje / kliknięcia) * 100
df['conversion_rate_%'] = (df['conversions'] / df['clicks']) * 100
```

Pandas pod spodem "podzieli" wiersz 0 przez wiersz 0, wiersz 1 przez wiersz 1 itd., wykonując to błyskawicznie nawet dla milionów rekordów.

Filtrowanie danych (Wybieranie konkretnych wierszy)

Bardzo często systemy Big Data muszą odrzucić słabe dane. W Pandasie używamy do tego tzw. masek logicznych. Wygląda to nieco dziwnie na pierwszy rzut oka, ale jest bardzo logiczne: "Wyświetl mi z Ramki Danych (df) tylko te wiersze, dla których w Ramce Danych (df) w kolumnie X wartość jest większa niż Y".

```python
# Przykład: Wybranie kampanii, które miały więcej niż 1200 kliknięć
popular_campaigns = df[df['clicks'] > 1200]
```

- Extract (Wydobycie) – załadowałeś surowe dane ze słownika do struktury DataFrame.

- Transform (Transformacja) – wyliczyłeś nową kolumnę (wskaźnik KPI) i przefiltrowałeś zbiór, zostawiając tylko to, co jest wartościowe z punktu widzenia biznesu.


Przetworzone dane nie mogą po prostu "wyparować" po zamknięciu terminala. Musimy je gdzieś zapisać, aby inne systemy (np. te do wizualizacji lub modele AI) mogły z nich skorzystać.

W prawdziwym projekcie użyłbyś metody Pandas o nazwie .to_sql(), aby wypchnąć tę tabelę prosto do bazy danych. Na potrzeby naszej nauki zastosujemy format, który jest uniwersalny i najczęściej używany w codziennej pracy z danymi – plik CSV (Comma-Separated Values).

Pandas sprawia, że eksport danych jest równie prosty co ich transformacja. Używamy do tego wbudowanej metody .to_csv().

```python
# Zapisanie tabeli do pliku
# Parametr index=False sprawia, że do pliku nie zapiszą się te numerki 0, 1 z lewej strony
df.to_csv('nazwa_pliku.csv', index=False)
```