# C10 · Provozní zkouška

Zkouška proběhla 6. 12. 2026 na samostatném Compose projektu `swi-c09c10`. Výchozí zdrojový commit `7065561` byl doplněn o jednu diagnostickou odpověď v `ApiErrors`; přesná výsledná verze je uvedena v [C09](09_release.md). Data jsou pouze demo účty a budoucí testovací termíny. Příkaz `python verification/provozni_scenare.py` lze zopakovat; [záznam běhu](dukazy/c10_provozni_scenare.txt) obsahuje HTTP výsledky, ID záznamů, nezávislé čtení DB a krátký výřez logů.

| Situace | Očekávání | Pozorováno a ověřeno |
|---|---|---|
| Řidič požádá, vlastník schválí | HTTP 201/200; v DB `CONFIRMED` | 201/200; DB `CONFIRMED` |
| Druhý řidič chce stejný čas | HTTP 409; druhá zůstane `DRAFT`, první `CONFIRMED` | 409; oba stavy potvrzeny přímým čtením DB |
| Primární DB je vypnutá | Čtení selže; po obnově lze číst a původní záznam zůstane | HTTP 503; po startu DB HTTP 200 a původní `CONFIRMED` |
| Restart aplikace | Rezervace zůstane; další zápis funguje | `CONFIRMED` zůstalo v DB; nový návrh HTTP 201 a DB `DRAFT` |

**Logy:** běžné schválení a očekávaný konflikt 409 nepotřebují chybový log. Při výpadku je v logu čas, `GET /api/bookings`, typ `CannotGetJdbcConnectionException` a výsledek HTTP 503; po restartu je vidět nový start aplikace. Log popisuje reakci serveru, správnost stavů dokládá samostatné čtení databáze. Protokol neobsahuje hesla ani údaje skutečných uživatelů. Po neznámém výsledku zápisu by se požadavek neměl naslepo opakovat; zde byl při výpadku použit pouze čtecí požadavek.
