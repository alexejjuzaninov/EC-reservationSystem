# C09 · Kandidát verze

**Změna:** CR-01 z [C08](08_rizena_zmena_a_predani.md), schvalování rezervace vlastníkem. Rozhodnutí `ACCEPT`. Před změnou: commit `6fa569b`, schéma V21. Implementace: commit `1f91b87`, schéma V22. Ověřený kandidát: tag `c09-rc1` → commit `0eceb7d` (stejná rezervační logika V22, doplněná diagnostika z C10). Rozsah zůstává u rezervací, politiky stanice, stavů, webového zobrazení a oznámení; mapa se kvůli této změně nemění.

**Kontrola změny:** porovnal jsem `BookingService.confirm/decide`, migraci V22, chybové větve a očekávání v [C02](02_specifikace_operaci.md). Vlastník je ověřen před rozhodnutím; čekající žádost neobsazuje místo ani nespouští platbu; schválení znovu kontroluje dostupnost a běží v transakci. Ochranu při souběhu tvoří zámek rozvrhu a databázové omezení. Skripty níže zkoušejí cizí rozhodnutí, zamítnutí, konflikt, expiraci a souběh. Tuto kontrolu provedl asistent; nejde o review druhého člena týmu.

**Reprodukce:** `python verification/release_check.py` podle [README](../README.md). Maven sestaví `target/reservation-preview-0.1.0.jar`; skript spustí čtyři integrační scénáře přes skutečné API a PostgreSQL a nezávisle čte stav DB. [Záznam](dukazy/c09_release_run.txt) obsahuje příkazy, návratové kódy, výsledky a kontrolu Flyway V22. JAR z čistého běhu má SHA-256 `ed50bf4022731c5ba47686aa87f0d5faa155d61f06e49b9b3a639cd0fcebc05a`. Lokální automatizovaný běh prošel. [CI workflow](../.github/workflows/release-check.yml) spouští stejný postup při push/PR; vzdálený CI běh zatím není doložen.

**Čistá kopie:** asistent vytvořil nový klon commitu `0eceb7d` v `target/c09-clean-checkout` a spustil v něm jediný příkaz z README. Výsledek a hash JAR jsou v uvedeném záznamu. Tím se ověřuje závislost na čistém checkoutu; požadované zopakování **jiným členem týmu** zůstává otevřené, dokud jej tým skutečně neprovede.

**Identita a provoz:** Java 21, Maven 3.9, Spring Boot 4.1.2, PostgreSQL/PostGIS 16, Redis 7, schéma V22. Místní heslo z Compose slouží jen pro testovací instanci. Návrat samotného JAR na V21 nestačí: V22 přidává stavy a sloupce. Před skutečným návratem je nutná záloha/obnova DB nebo dopředná kompatibilní migrace; obnova produkčních dat se zde netestovala.

**Rozhodnutí: CONDITIONAL.** Pro lokální demonstraci je kandidát doložen buildem, API a DB testy. Jako finální splnění C09 je ještě potřeba review a čistý běh druhým členem; produkční provoz navíc vyžaduje skutečnou identitu, platby a zátěžové ověření. Zelený automatický běh tyto limity neodstraňuje.
