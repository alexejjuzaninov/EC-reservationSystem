# C07 · Technická kontrola

Kontrola commitu `0eceb7d` ze 6. 12. 2026: `BookingService`, databázová omezení, API a výsledky integračních scénářů.

| Pozorování | Důkaz | Rozhodnutí |
|---|---|---|
| Dvě současná schválení téhož času nesmějí vytvořit dva platné sloty. | `BookingService.decide`, PostgreSQL exclusion a [paralelní pokus](dukazy/overeni_paralelniho_schvaleni.txt): HTTP 200/409, DB právě jeden `CONFIRMED`. | Splněno pro ověřenou dvojici; širší zátěž není změřena. |
| Role se vybírá demo hlavičkou `X-Demo-User`. | `ApiController.actor` a [riziko R4](07_rizika_a_stav.md). | Přijatelné jen pro demo. Před skutečným provozem zavést ověřenou identitu a autorizační testy. |
| Maven sestaví JAR, ale projekt nemá vlastní Java test třídy. | `src/test` a [C09 běh](dukazy/c09_release_run.txt): ověření dělají čtyři integrační skripty přes API a DB. | Současné scénáře jsou ověřené; chybí širší jednotkové pokrytí změn. |

Review změny C09 provedl Aleksej Južaninov (`iuz0001`), závěr: **bez připomínek**. [Jeho čistý běh](dukazy/c09_peer_run_aleksej.txt) potvrdil build, čtyři integrační scénáře a schéma V22. Externí hodnocení C06 je vedeno [samostatně](06_externi_hodnoceni.md).
