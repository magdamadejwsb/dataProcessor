import pytest
import pandas as pd

from decimal import Decimal

from validator import _dodatnia_liczba_calkowita, _poprawna_cena, sprawdz_dane


@pytest.mark.parametrize(
    "wartosc, oczekiwany",
    [
        ("1", 1),
        ("0", None),
        ("-1", None)
    ]
)
def test_dodatnia_liczba_calkowita(wartosc, oczekiwany):
    # funkcja zostanie uruchomiona osobno dla każdej pary
    wynik = _dodatnia_liczba_calkowita(wartosc)

    assert wynik == oczekiwany


# testy poprawności cen
@pytest.mark.parametrize(
    "wartosc, oczekiwany",
    [
        ("1", Decimal("1")),
        ("0.01", Decimal("0.01")),
        ("0.02", Decimal("0.02")),
        ("1.1", Decimal("1.1")),
        ("1.10", Decimal("1.10")),
        ("99.99", Decimal("99.99")),
        ("999999.99", Decimal("999999.99")),
        ("001.50", Decimal("1.50")),

        ("0", None),
        ("-0.01", None)
    ]
)
def test_poprawna_cena(wartosc, oczekiwany):

    wynik = _poprawna_cena(wartosc)

    assert wynik == oczekiwany

    if oczekiwany is not None:
        assert isinstance(wynik, Decimal)


# testy funkcji sprawdz_dane
def test_sprawdz_dane_poprawny_rekord(poprawne_dane):

    wynik = sprawdz_dane(poprawne_dane)

    assert wynik["liczba_wszystkich"] == 1
    assert len(wynik["poprawne"]) == 1
    assert wynik["odrzucone"].empty


def test_sprawdz_dane_wszytskie_poprawne(dane_sprzedazowe):

    wynik = sprawdz_dane(dane_sprzedazowe)

    assert wynik["liczba_wszystkich"] == 3
    assert len(wynik["poprawne"]) == 3
    assert len(wynik["odrzucone"]) == 0


# testowanie dat i wartości brzegowych
@pytest.mark.parametrize(
    "tekst_daty",
    [
        "2024-02-29",
        "2026-01-01",
        "2026-12-31",
        "0001-01-01",
        "9999-12-31"
    ]
)
def test_sprawdz_dane_poprawne_daty(poprawne_dane, tekst_daty):
    poprawne_dane.loc[0, "data"] = tekst_daty

    wynik = sprawdz_dane(poprawne_dane)

    assert len(wynik["poprawne"]) == 1
    assert wynik["odrzucone"].empty