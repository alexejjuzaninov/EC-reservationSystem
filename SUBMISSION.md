# EC Reservation · závěrečné odevzdání

## Identifikace

- **Tým a loginy:** SW-DEV-AJVZMPIA — Viacheslav Zlobin (`zlo0023`), Maksym Panfilov (`pan0137`), Aleksej Južaninov (`iuz0001`), Ivan Akulovich (`AKU0003`).
- **Kontakt pro hodnocení:** Aleksej Južaninov (`iuz0001`, přes LMS).
- **Repozitář:** `https://github.com/alexejjuzaninov/EC-reservationSystem`
- **Online demo:** [ec.vezem1r.com](https://ec.vezem1r.com/) přes Cloudflare; ukázkový průchod bez ukládání změn.
- **Verze ZIP:** přesný commit a případné lokální změny uvádí `ARCHIVE_VERSION.txt` uvnitř archivu. Ověřený kód: tag `c09-rc1` → `0eceb7d` (větev `EC-rework`); pozdější dokumentační commity nemění aplikační logiku.
- **Spuštění, sestavení a testy:** [README](README.md), části „Lokální spuštění“ a „Sestavení a ověření“. Testovací data připravují migrace V1–V22; scénáře C09/C10 používají izolované Compose projekty.

## Co produkt umí

| Oblast | Stav | Doklad |
|---|---|---|
| Vytvořit návrh rezervace | specifikováno, implementováno, ověřeno | [C02](zadani/02_specifikace_operaci.md), `BookingService.create`, [HTTP + DB](zadani/dukazy/overeni_rezervaci.txt) |
| Zjistit dostupnost | specifikováno, implementováno, ověřeno | [C02](zadani/02_specifikace_operaci.md), `BookingService.availability`, [C05](zadani/05_detailni_navrh_a_testy.md) |
| Potvrdit rezervaci | specifikováno, implementováno, ověřeno | `BookingService.confirm`, [V22](src/main/resources/db/migration/V22__reservation_approval.sql), [C09 běh](zadani/dukazy/c09_release_run.txt) |
| Zrušit rezervaci | specifikováno, implementováno, ověřeno | `BookingService.cancel`, [C05](zadani/05_detailni_navrh_a_testy.md) |
| Schválit nebo zamítnout žádost | specifikováno, implementováno, ověřeno | `BookingService.decide`, [C08](zadani/08_rizena_zmena_a_predani.md), [HTTP + DB](zadani/dukazy/overeni_rezervaci.txt) |
| Zabránit dvojímu obsazení | implementováno, ověřeno pro konkrétní souběh | [C01 pravidla](zadani/01_zamer_a_pozadavky.md), [paralelní pokus](zadani/dukazy/overeni_paralelniho_schvaleni.txt) |

## Dokončený průchod: potvrzení rezervace

Řidič chce mít jistý termín u vybrané stanice. Na stanici s pravidlem schvalování po jeho potvrzení vznikne žádost; místo je jisté až po rozhodnutí vlastníka. U jiné stanice se rezervace potvrdí přímo.

| Krok | Kde jej najít |
|---|---|
| Cíl, pravidla a scénáře včetně kolize a cizího aktéra | [C01](zadani/01_zamer_a_pozadavky.md) BR-02/05; [C02](zadani/02_specifikace_operaci.md) O3 a Decide Approval |
| Stavový, aktivitní, sekvenční a komponentový pohled | [diagramy 08, 09, 07 a 06](zadani/diagramy/) |
| Architektonické rozhodnutí a odpovědnost za stav | [C03](zadani/03_architektura_a_rozhodnuti.md) ADR-01; aktuální prototyp je jeden Spring Boot proces |
| Detailní návrh a větve rozhodnutí | [C05](zadani/05_detailni_navrh_a_testy.md) `BookingService`, T1–T9 |
| Kód a trvalý stav | `src/main/java/com/ec/reservation/booking/BookingService.java` (`confirm`, `decide`); `src/main/resources/db/migration/V22__reservation_approval.sql` |
| Provedené pozitivní, negativní a paralelní scénáře | [C09 automatický běh](zadani/dukazy/c09_release_run.txt), [C05 evidence](zadani/dukazy/) |
| Provozní výpadek a obnova | [C10](zadani/10_provoz.md) |

**Omezení:** platba a telemetrie jsou simulované; role jsou demo, nikoli produkční identita. Zátěž při více než dvou souběžných požadavcích a externí validace uživatelem zatím nejsou doložené.

## Rejstřík podkladů C01–C12

| Zadání | Podklad a stav |
|---|---|
| C01 | [Záměr, pravidla a spike](zadani/01_zamer_a_pozadavky.md) |
| C02 | [Specifikace v0.1/v0.2](zadani/02_specifikace_operaci.md), [stavový diagram](zadani/diagramy/08_stavy.png) |
| C03 | [AS-IS, varianty, ADR a cílové pohledy](zadani/03_architektura_a_rozhodnuti.md) |
| C04 | [Místní měření kvality](zadani/04_kvalita_a_mereni.md); samostatný výstup C04 finální zadání nevyžaduje |
| C05 | [Detailní návrh a DB testy](zadani/05_detailni_navrh_a_testy.md) |
| C06 | [Externí hodnocení](zadani/06_externi_hodnoceni.md): týmu nebyl přidělen projekt jiné skupiny; hodnocení neproběhlo, vyučující je podle týmu informován |
| C07 | [Technická kontrola](zadani/07_technicke_review.md), [rizika a status](zadani/07_rizika_a_stav.md), [šest snímků](zadani/stav_projektu.pptx) |
| C08 | [Řízená změna CR-01 a rozhodnutí ACCEPT](zadani/08_rizena_zmena_a_predani.md) |
| C09 | [Kandidát verze](zadani/09_release.md), [CI success](zadani/dukazy/c09_ci.txt), [čistý běh Alekseje Južaninova](zadani/dukazy/c09_peer_run_aleksej.txt); review bez připomínek, demo GO |
| C10 | [Čtyři provozní situace](zadani/10_provoz.md), [pozorování](zadani/dukazy/c10_provozni_scenare.txt) |
| C11 | [Čtyři plány A–D](zadani/11_validace.md), [karta účastníka](zadani/11_karta_ucastnika.md) |
| C12 | [Ověření s novým účastníkem](zadani/12_validace.md), [nezávislá kontrola DB](zadani/dukazy/c12_stavy_db.txt); oba postupy dokončeny, porozumění čekajícímu stavu před schválením nezaznamenáno |

## Technický závěr

Lokálně lze předvést celý průchod rezervace a schválení. Nejdůležitější rozhodnutí je vlastnictví stavu v rezervační doméně a databázová ochrana slotu; [ADR-01](zadani/03_architektura_a_rozhodnuti.md) popisuje přínos i cenu cílového oddělení služeb. Build, integrace s PostgreSQL, čistá reprodukce druhým členem a obnova po výpadku byly ověřeny, viz C09/C10. C12 doložila dokončení obou úloh jedním novým účastníkem; jistota před schválením nebyla slovně ověřena. **Pro lokální demo: GO. K odevzdání: READY**, s uvedenou výjimkou C06, o níž je podle týmu vyučující informován.
