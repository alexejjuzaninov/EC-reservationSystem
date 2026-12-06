# C07 · Technická kontrola

Kontrola nad commitem `0eceb7d`, provedena 6. 12. 2026 asistentem nad `BookingService`, databázovými omezeními, API a vykonanými scénáři. Nenahrazuje nezávislé review druhého člena týmu.

| Pozorování | Důkaz | Rozhodnutí |
|---|---|---|
| Dvě současná schválení téhož času nesmějí vytvořit dva platné sloty. | `BookingService.decide`, PostgreSQL exclusion a [paralelní pokus](dukazy/overeni_paralelniho_schvaleni.txt): HTTP 200/409, DB právě jeden `CONFIRMED`. | Splněno pro ověřenou dvojici; širší zátěž není změřena. |
| Role se vybírá demo hlavičkou `X-Demo-User`. | `ApiController.actor` a [riziko R4](07_rizika_a_stav.md). | Přijatelné jen pro demo. Před skutečným provozem zavést ověřenou identitu a autorizační testy. |
| Maven sestaví JAR, ale projekt nemá vlastní Java test třídy. | `src/test` a [C09 běh](dukazy/c09_release_run.txt): ověření dělají čtyři integrační skripty přes API a DB. | Současné scénáře jsou ověřené; chybí širší jednotkové pokrytí změn. |

Tento záznam nevydává lokální kontrolu za hodnocení jiné skupiny z C06.
