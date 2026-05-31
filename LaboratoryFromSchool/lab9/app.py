#Streamlit app
import streamlit as st
from PIL import Image
from Classification import Classification
import numpy as np
import time

data = np.random.randn(10, 1) # Losowanie 10 liczb

st.title("Image Classification with ResNet50") # Duzy tytul strony
st.write("Upload an image to classify it using a pre-trained ResNet50 model.") # Zwykly tekst

uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"]) # Upload obrazka

if uploaded_file is not None: # Jesli obrazek zostal zaladowany:
    image = Image.open(uploaded_file) # Przekonwertuj na PIL Image
    st.image(image, caption='Uploaded Image.', use_column_width=True) # Wyswietl obrazek
    st.write("")
    st.write("Classifying...")
    with st.spinner('Trwa klasyfikacja!'):
        time.sleep(3) # Oszukany timer
    img_tensor = Classification.load_image(image) # Przekonwertuj obrazek na tensor
    result = Classification.classify(img_tensor) # Wykonaj klasyfikacje
    st.write(f"Class: {result['class']}") # Wyswietl klase
    st.write(f"Confidence: {result['confidence']:.4f}") # Wyswietl pewnosc modelu

with st.form("my_form"): # Kontekst formularza
   st.write("Formularz satysfakcji klienta")
   slider_val = st.slider("Form slider") # Slider
   checkbox_val = st.checkbox("Form checkbox") # Checkbox
   textbox = st.text_input('e-mail') # Inputtext

   submitted = st.form_submit_button("Submit") # Wysłanie formularza
   if submitted:
       st.write("slider", slider_val, "checkbox", checkbox_val, "email", textbox) # Wypisz wartości wysłane w formularzu na stronie
       print('Wypełniono formularz dla: ', textbox) # Wypisz maila w konsoli

tab1, tab2, tab3, tab4 = st.tabs(["Overview", "Cat", "Owl", "Chart"]) # Definicja "podstron"
with tab1: # kontekst pierwszej podstrony
    st.write('Oto przegląd informacji o zwierzętach.')
with tab2:
    st.image('cat.webp', caption='cat')
    st.write('''Koty mają w nosie dodatkowy narząd węchowy zwany narządem Jacobsona
        (lub narządem womeronasalnym). Dzięki temu koty mogą wyczuwać feromony i inne
        substancje chemiczne, co pozwala im lepiej komunikować się z innymi kotami i
        rozumieć swoje otoczenie. Kiedy kot podnosi górną wargę i marszczy nos,
        wygląda to jak "uśmiech", ale w rzeczywistości używa narządu Jacobsona do
        analizowania zapachów - to zachowanie nazywa się reakcją Flehmena.''')
with tab3:
    st.image('owl.webp', caption='Owl')
    st.write('''Sowy mają specjalne pióra, które pomagają im latać niemal bezszelestnie.
        Krawędzie piór sowy są ząbkowane, co rozprasza powietrze i redukuje hałas podczas lotu.
        To pozwala im podkradać się do zdobyczy bez bycia usłyszanym, co jest niezwykle
        przydatne w ich nocnych łowach. Dzięki temu sowy są jednymi z najskuteczniejszych i
        najcichszych drapieżników w świecie ptaków.''')
with tab4:
    st.write('Oto ciekawe dane:')
    tab4.line_chart(data) # Wyświetlenie wykresu na podstawie wylosowanych na poczatku danych
