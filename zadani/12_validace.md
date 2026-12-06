# C12 · Ověření s novým uživatelem

**Zvolená metoda:** A, pozorování dvou úloh podle [plánu C11](11_validace.md). Zjišťujeme, zda nový řidič bez návodu pozná rozdíl mezi žádostí a jistou rezervací a zda umí rezervaci zrušit. Účastník dostane pouze [svou kartu](11_karta_ucastnika.md) a přístup k místní testovací aplikaci. Moderátor připraví data v izolovaném projektu `swi-validation` a odečte stav z DB mimo účastníka.

**Stav:** `NOT RUN`. K 6. 12. 2026 nemáme skutečný záznam člověka mimo tým, který aplikaci dosud neznal. Technická zkouška asistenta by tento požadavek nenahradila. Výsledek ani úspěch účastníka zde proto nejsou předvyplněné.

## Záznam po sezení

| Údaj | Skutečnost |
|---|---|
| Souhlas a anonymní označení | |
| Datum, místo, délka | |
| Testovaný commit a způsob spuštění | |
| Účastník: zamýšlený uživatel, nebo proxy? | |
| Připravené termíny a ID vzorových rezervací | A1 14. 12. 2026 13:00; A2 15. 12. 2026 13:00, ID `849e52a9-2f89-4438-8b98-b702ac8ceaf0`; [kontrola DB](dukazy/c11_priprava.txt). Před sezením znovu ověřit, že A1 je volný a A2 potvrzený. |
| Změny oproti plánu před začátkem | |

| Úloha | Kroky a doslovná slova účastníka | Čas, chyba, pomoc | Co si účastník myslel | Skutečný stav v aplikaci a DB | Výsledek |
|---|---|---|---|---|---|
| A1 · Zajistit nabíjení | | | | | `NOT RUN` |
| A2 · Zrušit jinou rezervaci | | | | | `NOT RUN` |

**Zjištění:** doplnit z pozorování, včetně neúspěšných kroků.

**Rozhodnutí týmu:** co ponechat, změnit nebo znovu prověřit a proč.

**Limit:** jeden proxy účastník neprokazuje vhodnost pro všechny řidiče ani skutečný provoz plateb a nabíječek.

Tento záznam se má vyplnit před finálním ZIPem. Dokud je `NOT RUN`, C12 není splněno.
