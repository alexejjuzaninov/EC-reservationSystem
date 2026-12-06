# C09 · Kandidát verze

Schvalování rezervací vlastníkem (CR-01) navazuje na přijaté rozhodnutí v [C08](08_rizena_zmena_a_predani.md). Řidič podá žádost, vlastník rozhodne a řidič vidí výsledek.

**Review:** Aleksej Južaninov (`iuz0001`) porovnal změnu s [C02](02_specifikace_operaci.md). Výsledek: **bez připomínek**. Kontrola se zaměřila na oprávnění vlastníka, čekající stav a souběh při schvalování.

**Testy:** `python verification/release_check.py` podle [README](../README.md) sestaví aplikaci a provede čtyři nové i regresní scénáře přes API a skutečný PostgreSQL. Pokryty jsou zamítnutí, konflikt, expirace a souběh; výsledek se čte také přímo z DB. [Lokální běh](dukazy/c09_release_run.txt) i [CI](dukazy/c09_ci.txt) prošly. Projekt nemá samostatné Java unit testy.

**Čistý běh:** Aleksej zopakoval postup v novém klonu. [Jeho protokol](dukazy/c09_peer_run_aleksej.txt) potvrzuje úspěšný build, start aplikace a všechny čtyři scénáře.

**Verze:** před změnou `6fa569b` (V21), implementace `1f91b87` (V22), ověřený tag `c09-rc1` (`0eceb7d`). Postup spuštění je v [README](../README.md), hashe JAR v protokolech. Návrat ke starší verzi by vyžadoval i obnovu databáze; tento postup jsme nezkoušeli.

**Rozhodnutí: GO pro demonstraci.** Nasazení pro skutečné uživatele vyžaduje ověřenou identitu, platby a zátěžové ověření.
