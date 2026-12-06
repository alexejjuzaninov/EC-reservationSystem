# C12 · Ověření s novým uživatelem

**Metoda:** A, pozorování dvou úloh podle [C11](11_validace.md). Sezení proběhlo 6. 12. 2026 na místní instanci `swi-validation` s kódem `c09-rc1` (`0eceb7d`). Účastník `P1` je člověk mimo tým, aplikaci předem neznal a souhlasil s anonymním záznamem. Zastupoval roli řidiče a dostal jen [kartu úloh](11_karta_ucastnika.md).

**Průběh:** P1 nejprve jako Anna podal žádost o nabíjení na 14. 12., poté zrušil připravenou rezervaci na 15. 12. Nakonec sám přepnul na demo účet vlastníka Ilya a první žádost schválil. Tím se průběh odchýlil od plánu C11, kde měl rozhodnutí vlastníka provést moderátor. Podle sdělení týmu trvaly samotné uživatelské kroky přibližně 10 sekund na úlohu; čas od zadání do potvrzení první rezervace se stopkami neměřil. Databázové události vznikly mezi 21:47 a 21:56 místního času.

| Úloha | Pozorování | Nezávislá kontrola | Výsledek |
|---|---|---|---|
| A1 · Zajistit nabíjení | P1 našel Stromovka Home Charger, vybral 14. 12. 13:00–14:00 a podal žádost. Po pozdějším schválení uvedl jako známky jistoty oznámení, zprávu na obrazovce a stav v My trips. Podle sdělení týmu bez chyby a nápovědy. V dodatečné odpovědi uvedl, že už před schválením chápal žádost jako čekající: upozornila ho zpráva na obrazovce a označení rezervace. | Žádost `58fe92a9-c4f2-49ac-94f3-699ad2280f8a`: nejprve `PENDING_APPROVAL`, po schválení `CONFIRMED`; [DB a události](dukazy/c12_stavy_db.txt). | Splněno; porozumění čekajícímu stavu potvrdil účastník dodatečně. |
| A2 · Zrušit jinou rezervaci | P1 samostatně použil seznam a filtry, našel potvrzenou rezervaci na 15. 12. 13:00–14:00 a zrušil ji. Podle sdělení týmu bez chyby a nápovědy. | Rezervace `849e52a9-2f89-4438-8b98-b702ac8ceaf0`: `CONFIRMED` před sezením, poté `CANCELLED`; [DB a události](dukazy/c12_stavy_db.txt). | Splněno. |

P1 podle předaných poznámek ocenil vzhled a jednoduchost aplikace; doslovný přepis těchto slov nevznikl. Nebyly hlášeny chyby rozhraní.

**Závěr týmu:** oba úkoly šlo v testovací instanci dokončit a uložený stav odpovídá výsledku na obrazovce. P1 podle vlastní dodatečné odpovědi rozlišil čekající žádost od potvrzené rezervace. Ponecháme současný postup. Odpověď o čekajícím stavu nebyla zachycena přímo v okamžiku žádosti; jeden účastník a simulované platby neprokazují vhodnost pro skutečný provoz.
