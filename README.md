# EC Reservation

**Nabíjení blíž lidem.** EC provozuje vlastní stanice a propojuje řidiče se soukromými i firemními vlastníky. Řidič najde místo na mapě, vybere termín a sleduje rezervaci; vlastník může žádost předem schválit. EC získává provizi z partnerských rezervací.

**Online demo:** [ec.vezem1r.com](https://ec.vezem1r.com/) · běží přes Cloudflare. V prohlížeči lze projít role a ukázkový rezervační postup; změny se neukládají. Pro práci s uloženými rezervacemi použijte místní instanci podle návodu níže.

![Mapa stanic v Praze](zadani/obrazovky/01_ridic_mapa.jpg)

## Co prototyp ukazuje

- **Řidič:** mapa Česka a USA, filtry, dostupnost, rezervace, oblíbené stanice a oznámení.
- **Vlastník a firma:** vlastní stanice, rozvrh, žádosti ke schválení a přehled výnosu.
- **Správce:** moderace stanic, katalog, rezervace a simulovaná telemetrie.

![Schválení rezervace vlastníkem](zadani/obrazovky/02_vlastnik_schvaleni.jpg)

Prototyp používá Spring Boot, PostgreSQL/PostGIS, čtecí repliku, Redis a Flyway. Platby a telemetrie jsou simulované.

**Lokální spuštění:** `docker compose up -d --build`, potom otevřít `http://localhost:18080`. Účet se pro ukázku přepíná v horní liště.

## Sestavení a ověření

Potřebujete Java 21, Maven, Python 3 a Docker Compose. Příkaz `mvn clean verify` sestaví JAR; hlavní behaviorální kontroly jsou integrační skripty s PostgreSQL, nikoli Maven unit testy. Jeden společný běh spustí `python verification/release_check.py`. Skript sestaví aplikaci, vytvoří izolovaný Compose projekt `swi-release-check`, spustí API a integrační scénáře, výsledek uloží do `zadani/dukazy/c09_release_run.txt` a kontejnery zastaví. Testovací svazky nemaže. Porty 18080, 56432, 56433 a 57379 musí být volné.

Provozní scénáře C10 používají jiný izolovaný projekt: `docker compose -p swi-c09c10 up -d --build`, pak `python verification/provozni_scenare.py`. Skript v tomto projektu krátce odpojí primární DB, obnoví ji a restartuje aplikaci. Výsledek je v `zadani/dukazy/c10_provozni_scenare.txt`. Po ověření stačí `docker compose -p swi-c09c10 down` (bez `-v`, data zůstanou dostupná pro kontrolu).

Pro C11/C12 jsou [plán](zadani/11_validace.md) a [karta účastníka](zadani/11_karta_ucastnika.md). Před sezením spusťte `docker compose -p swi-validation up -d --build` a `python verification/priprav_validaci.py`; skript připraví dva termíny a jeden potvrzený záznam. Termíny z `zadani/dukazy/c11_priprava.txt` opište na kartu. Písemné výsledky patří do [C12](zadani/12_validace.md); veřejný náhled je pouze pro čtení a k validaci rezervací nestačí.

České podklady k předmětu, diagramy a obrazovky jsou v [zadani](zadani/README.md).
