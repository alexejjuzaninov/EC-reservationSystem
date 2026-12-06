# C09 · Kandidát verze

**Změna:** CR-01 z [C08](08_rizena_zmena_a_predani.md), schvalování rezervace vlastníkem. Rozhodnutí `ACCEPT`. Před změnou: commit `6fa569b`, schéma V21. Implementace: commit `1f91b87`, schéma V22. Ověřený kandidát: tag `c09-rc1` → commit `0eceb7d` (stejná rezervační logika V22, doplněná diagnostika z C10). Rozsah zůstává u rezervací, politiky stanice, stavů, webového zobrazení a oznámení; mapa se kvůli této změně nemění.

**Kontrola změny:** porovnání `BookingService.confirm/decide`, migrace V22 a chybových větví s [C02](02_specifikace_operaci.md). Vlastník je ověřen před rozhodnutím; čekající žádost neobsazuje místo ani nespouští platbu. Schválení znovu kontroluje dostupnost v transakci; souběh chrání zámek rozvrhu a databázové omezení. Integrační scénáře pokrývají cizí rozhodnutí, zamítnutí, konflikt, expiraci a souběh.

**Reprodukce:** `python verification/release_check.py` podle [README](../README.md). Maven sestaví `target/reservation-preview-0.1.0.jar`; skript spustí čtyři integrační scénáře přes skutečné API a PostgreSQL a nezávisle čte stav DB. [Záznam](dukazy/c09_release_run.txt) obsahuje příkazy, návratové kódy, výsledky a kontrolu Flyway V22. JAR z čistého běhu má SHA-256 `ed50bf4022731c5ba47686aa87f0d5faa155d61f06e49b9b3a639cd0fcebc05a`. Lokální automatizovaný běh prošel. [CI běh 47669166455](https://github.com/alexejjuzaninov/EC-reservationSystem/actions/runs/47669166455) na commitu `f9cbfa6` také skončil `success`; [stručný záznam](dukazy/c09_ci.txt) uvádí ověřený krok a commit.

**Čistá kopie:** v novém klonu commitu `0eceb7d` ve složce `target/c09-clean-checkout` prošel příkaz z README. Výsledek a hash JAR jsou v [záznamu](dukazy/c09_release_run.txt). Recenzentem za tým je Aleksej Južaninov (`iuz0001`); jeho vlastní čistý běh zatím není doložen. Může jej provést v novém adresáři na stejném počítači.

**Identita a provoz:** Java 21, Maven 3.9, Spring Boot 4.1.2, PostgreSQL/PostGIS 16, Redis 7, schéma V22. Místní heslo z Compose slouží jen pro testovací instanci. Návrat samotného JAR na V21 nestačí: V22 přidává stavy a sloupce. Před skutečným návratem je nutná záloha/obnova DB nebo dopředná kompatibilní migrace; obnova produkčních dat se zde netestovala.

**Rozhodnutí: CONDITIONAL.** Kandidát je použitelný pro lokální demonstraci. C09 ještě vyžaduje závěr Aleksejovy kontroly a jeho čistý běh. Produkční provoz navíc vyžaduje ověřenou identitu, skutečné platby a zátěžové ověření.
