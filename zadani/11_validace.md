# C11 · Plán ověření s uživatelem

**Produkt:** EC Reservation, web na `http://localhost:18080`. Plán a testovací data vycházejí z commitu `0eceb7d`; před sezením se znovu zapíše přesný testovaný commit. Řidič hledá nabíječku a chce mít jistý termín. Vlastník vybrané stanice schvaluje žádosti. Veřejný náhled je jen pro prohlížení, proto se úlohy provedou na místní testovací instanci.

**Prostředí:** samostatný Compose projekt `swi-validation` s testovacími daty; postup spuštění je v [README](../README.md). Role se přepíná v horní liště. Pro scénáře použijeme řidičku Anna, vlastníka Ilya a stanici **Stromovka Home Charger** v Praze, která vyžaduje souhlas vlastníka. [Příprava dat](dukazy/c11_priprava.txt) ověřila volný termín pro A1 a samostatnou potvrzenou rezervaci pro A2; oba termíny jsou na kartě. Testovací záznamy se po sezení ponechají v izolované DB jako evidence, potom lze celý projekt zastavit bez zásahu do ostatních dat.

**Ověření výsledku:** při tvrzení „rezervováno“ moderátor samostatně přečte `reservation.bookings.status` podle ID a detail rezervace v aplikaci. `DRAFT` a `PENDING_APPROVAL` nejsou potvrzené místo. Při schválení kontroluje `CONFIRMED`; při zrušení `CANCELLED`. Nečte pouze úspěšnou hlášku na obrazovce. Účastníkovi se SQL ani očekávaný stav neukazuje.

Technická příprava 6. 12. ověřila, že stanice je vidět v Discover, formulář ukazuje souhlas vlastníka, A1 je volný a A2 je v DB potvrzený. Nejde o výsledek účastníka.

**Účastník:** jeden člověk mimo tým, který aplikaci dosud nezná; může jít o studenta zastupujícího řidiče. Souhlas stačí ústní, v protokolu bude jen `P1`. Jeden takový člověk neprokazuje vhodnost pro všechny řidiče ani pro produkční provoz.

## A · Pozorované úlohy

**Otázka:** Dokáže nový uživatel bez návodu podat žádost a poznat, zda už má místo zajištěné?

Účastník dostane [samostatnou kartu](11_karta_ucastnika.md). Úloha A1: jako Anna najít Stromovka Home Charger a zajistit nabíjení na přidělený termín. Moderátor může po žádosti zahrát roli vlastníka a schválit ji, ale neřekne účastníkovi, kam kliknout. Úloha A2 je nezávislá: moderátor předem připraví jinou potvrzenou rezervaci; účastník ji má najít a zrušit po změně plánu.

Moderátor zapisuje čas od zadání do cíle, pořadí kroků, chyby, nápovědu a doslovnou odpověď na „Máte teď místo jisté?“. Předem daný úspěch A1: účastník bez pomoci dojde k žádosti, po rozhodnutí vlastníka pozná potvrzený stav; DB ukazuje `CONFIRMED`. Úspěch A2: účastník najde správnou rezervaci, zruší ji a DB ukazuje `CANCELLED`. Pomoc se vždy zapíše a výsledek se pak označí „s pomocí“. Metoda ukáže překážky těchto dvou úloh, ne četnost problémů v celé populaci.

## B · Rozhovor a krátké použití

**Otázka:** Jaké informace řidič potřebuje, aby rezervaci považoval za jistou?

Pět otevřených otázek před použitím:

1. Jak dnes hledáte místo pro nabíjení před cestou?
2. Co potřebujete vědět před výběrem stanice a času?
3. Podle čeho poznáte, že je místo opravdu zajištěné?
4. Co byste čekal(a), když vlastník musí žádost potvrdit?
5. Co byste udělal(a), kdyby se plán cesty změnil?

Potom účastník v aplikaci zkusí najít termín a podat žádost. Moderátor odděleně zapíše doslovné odpovědi, očekávání před kliknutím, skutečné kroky a odpověď na otázku „Co se teď stalo?“. ID a uložený stav ověří mimo účastníka. Rozhovor ukáže potřeby a rozdíl mezi očekáváním a rozhraním; sám o sobě nedokazuje funkčnost systému.

## C · Posouzení dvou scénářů

**Otázka:** Odpovídá postup rezervace a schvalování tomu, co lidé potřebují?

| Scénář | Předem dané přijetí | Co posoudí účastník | Kontrola |
|---|---|---|---|
| C1 · Řidič chce termín u soukromé stanice | Po odeslání je jasné, že jde o čekající žádost; vlastník ji schválí; teprve poté je vidět potvrzená rezervace. | Jsou stavy a další krok srozumitelné? | Provedeme celý scénář; HTTP/detail a DB `PENDING_APPROVAL` → `CONFIRMED`. |
| C2 · Vlastník žádost odmítne | Řidič vidí, že místo nemá; nevznikne potvrzená rezervace ani platba. | Je výsledek odmítnutí dostatečně jasný? | Připravíme druhou žádost; DB `REJECTED`, bez platebního záznamu. |

Účastník nejprve posoudí oba scénáře vlastními slovy a navrhne, co mu v nich chybí; alespoň C1 pak provede v běžící aplikaci. Moderátor nezamění názor účastníka za formální souhlas zákazníka. Jeden proxy účastník neověří cenovou politiku ani skutečnou platební službu.

## D · Krátký pilot

**Otázka:** Udrží aplikace přehledný stav, když se plán během jedné cesty změní?

Účastník jako Anna plánuje nabíjení v Praze, vybere Stromovka Home Charger a požádá o termín. Moderátor jako Ilya žádost schválí. Poté účastník dostane novou informaci: cestu musí zrušit. Má v aplikaci vyřešit i rezervaci. Příběh trvá nejvýše 20 minut; k dispozici je jen běžné rozhraní a karta cíle.

Moderátor po každém kroku zapisuje, co účastník věří o stavu, zda žádal o pomoc a co ukazuje obrazovka. Nezávisle zkontroluje DB po žádosti (`PENDING_APPROVAL`), po schválení (`CONFIRMED`) a po zrušení (`CANCELLED`). Závěrečné otázky: „Ve kterém okamžiku jste měl(a) jistotu, že místo máte?“ a „Co bylo při změně plánu nejasné?“. Pilot neověří dlouhodobý provoz, reálné platby ani chování všech rolí.

**C12:** zvolíme A, protože přímo ukáže, zda nový řidič splní hlavní cíl bez návodu. Skutečné výsledky jsou zatím `NOT RUN`; do [záznamu C12](12_validace.md) patří až po sezení.
