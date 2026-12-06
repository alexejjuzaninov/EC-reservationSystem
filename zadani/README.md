# EC Reservation · podklady SWI

**Tým SW-DEV-AJVZMPIA:** Viacheslav Zlobin (`zlo0023`), Maksym Panfilov (`pan0137`), Aleksej Južaninov (`iuz0001`), Ivan Akulovich (`AKU0003`).
**Projekt:** rezervační systém pro nabíjecí stanice provozované EC, firmami a soukromými vlastníky.

**Online demo:** [ec.vezem1r.com](https://ec.vezem1r.com/) přes Cloudflare. Rezervační postup lze projít v prohlížeči; pro ověření uloženého stavu slouží místní instance podle [README](../README.md).

Řidič hledá stanici na mapě, volí termín a sleduje rezervaci. U vybraných stanic rozhoduje vlastník o žádosti; EC získává provizi 12 %. Platby a telemetrie jsou v prototypu simulované.

| Část | Dokument | Obsah |
|---|---|---|
| C01 | [Záměr a požadavky](01_zamer_a_pozadavky.md) | Project Frame, pravidla, budoucí tlak, spike a walking skeleton |
| C02 | [Specifikace](02_specifikace_operaci.md) | operace, stavy, negativní případy |
| C03 | [Architektura](03_architektura_a_rozhodnuti.md) | AS-IS, cílové mikroservisy, ADR a pohledy |
| C04 | [Kvalita](04_kvalita_a_mereni.md) | kritéria, měření, rozhodnutí |
| C05 | [Detailní návrh](05_detailni_navrh_a_testy.md) | rezervační jednotka, kontrakty, ověření |
| C06 | [Externí hodnocení](06_externi_hodnoceni.md) | projekt jiné skupiny nebyl přidělen |
| C07 | [Technická kontrola](07_technicke_review.md), [rizika a stav](07_rizika_a_stav.md) | zjištění, rizika a stav projektu |
| C08 | [Řízená změna](08_rizena_zmena_a_predani.md) | schvalování vlastníkem, dopady, testy |
| C09 | [Kandidát verze](09_release.md) | build, integrace, čistý checkout a rozhodnutí |
| C10 | [Provozní zkouška](10_provoz.md) | úspěch, konflikt, výpadek DB a restart |
| C11 | [Plán validace](11_validace.md) | čtyři metody A–D a karta účastníka |
| C12 | [Záznam validace](12_validace.md) | pozorování nového účastníka a kontrola uložených stavů |

[Diagramy](diagramy/) obsahují kontext, strukturu prototypu, cílovou architekturu, skutečné i cílové nasazení, tři use case pohledy, komponenty, sekvenci, stavy, aktivitu, doménový a návrhový model. [Obrazovky](obrazovky/) ukazují řidiče, vlastníka a správce. [Prezentace stavu](stav_projektu.pptx) má šest snímků.

**Implementace:** modulární Spring Boot aplikace s PostgreSQL, PostGIS replikou a Redis. **Cílová architektura:** doménové mikroservisy s odděleným vlastnictvím dat a asynchronními událostmi.
