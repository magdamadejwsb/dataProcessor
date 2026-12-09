import pytest
import pandas as pd

from loader import lista_plikow, wczytaj_dane, BladWczytywania

NAGLOWEK = (
    "id_transakcji,data,produkt,kategoria,ilosc,cena_jednostkowa\n"
)
REKORD = "1,2026-01-15,Mysz,Elektronika,2,49.99\n"


# testy funkcji lista_plikow()

def test_lista_plikow(tmp_path):
    # ARRANGE 
    (tmp_path / "sprzedaz.csv").touch()

    # ACT
    wynik = lista_plikow(tmp_path)

    # ASSERT
    assert len(wynik) == 1
    assert wynik[0].name == "sprzedaz.csv"


def test_lista_plikow_pusty_katalog(tmp_path):
    # Przypadek brzegowy - katalog nie zawiera plików
    wynik = lista_plikow(tmp_path)

    assert wynik == []


def test_lista_plikow_sortowanie(tmp_path):
    (tmp_path / "z.csv").touch()   
    (tmp_path / "b.csv").touch()   
    (tmp_path / "a.csv").touch()   

    wynik = lista_plikow(tmp_path)

    assert [plik.name for plik in wynik] == ["a.csv", "b.csv", "z.csv"]


def test_lista_plikow_filtrowanie(tmp_path):
    (tmp_path / "dane.csv").touch()  
    (tmp_path / "dane.txt").touch()  
    (tmp_path / "dane.xlsx").touch()  

    wynik = lista_plikow(tmp_path)

    assert wynik == [tmp_path / "dane.csv"]


def test_lista_plikow_nieistniejacy_katalog(tmp_path):
    with pytest.raises(
        BladWczytywania,
        match="Katalog danych nie istnieje"
    ):
        lista_plikow(tmp_path / "brak")    

# Błąd odczytu pliku (PermissionError)
# Duże litery w rozszerzeniu pliku      

# testy funkcji wczytaj_dane()

def test_wczytaj_dane_poprawny_plik(tmp_path):
    plik = tmp_path / "dane.csv"
    plik.write_text(NAGLOWEK + REKORD, encoding="utf-8")

    wynik = wczytaj_dane(plik)

    # sprawdzanie typu zwróconego obiektu
    assert isinstance(wynik, pd.DataFrame)

    # Sprawdzanie liczby wierszy i kolumn
    assert wynik.shape == (1, 6)

    # Sprawdzanie konkretnej wartości w pierwszym rekordzie 
    assert wynik.iloc[0]["produkt"] == "Mysz"