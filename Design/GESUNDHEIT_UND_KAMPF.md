# Nazgûl – Gesundheits- und Kampfsystem 1.0 (Entwurf)
2026-12-03. Keine Spielcodeänderung. Zahlen sind Startwerte zur Abnahme, nicht Testergebnisse. Ergänzt TECHNISCHER_ARBEITSPLAN.md. Core 1.6, The Profaned als vorläufige Basis, keine Pflicht für Biotech/Royalty. Giddy-Up optional. Lokale DLL/API-Prüfung vor Implementierung.

## Charakterwerte
Körpergröße 1.0; Standardgeschwindigkeit Mensch 4.6 Zellen/s. Gesundheitsfaktor skaliert Körperteil-HP, kein zusätzlicher HP-Balken. Rüstung als einzelne echte Ausrüstungsschicht, keine versteckten doppelten Schutzschichten. Werte ohne Tagesfaktor, Waffenwerte vor Rüstung/Trefferwahrscheinlichkeit.
| Identität | HP-Faktor | Tempo-Faktor | scharf/stumpf/Hitze | Waffe | Schaden | AP | Cooldown s |
|---|---:|---:|---|---|---:|---:|---:|
| Hexenkönig | 4 | 1.5 | 85/60/0 % | Schwarzes Langschwert | 45 | 85% | 2 |
| Khamûl | 3 | 1.4 | 65/40/0 % | Ostlingsklinge | 36 | 70% | 1.8 |
| Dunkler Marschall | 3 | 1.2 | 80/55/0 % | Schweres Langschwert | 38 | 75% | 2.2 |
| Verräter | 2.5 | 1.4 | 50/30/0 % | Giftklinge | 28 | 55% | 1.6 |
| Schattenfürst | 2.5 | 1.3 | 50/30/0 % | Schattenklinge | 30 | 60% | 1.8 |
| Unsterblicher | 3.5 | 1.2 | 70/45/0 % | Verfluchtes Schwert | 35 | 65% | 2.2 |
| Dwimmerlaik | 2.5 | 1.3 | 50/30/0 % | Morgulschwert | 30 | 60% | 2 |
| Befleckter | 3 | 1.3 | 60/40/0 % | Verderbte Klinge | 33 | 65% | 2 |
| Ritter von Umbar | 3.5 | 1.4 | 80/55/0 % | Kriegsschwert | 42 | 80% | 2.2 |
Hexenkönig alternativ schwarzer Streitkolben: 55 stumpf, AP 70%, 2.8 s. Nahkampf 18–20/20, Schießen 10–14/16; Trefferbonus 10/15 Prozentpunkte, Ausweichen 10/20 Prozentpunkte, Stun-Dauer ×0.5/×0.25. Wahrscheinlichkeiten begrenzen. Waffenstats von anderen Mods respektieren, Stärke genau einmal auf effektiven Schaden anwenden. Waffen und Rüstungen sind identitätsgebunden und nicht erbeutbar; Biokodierung plus Pickup/Equip-Regeln; fallengelassene eigene Gegenstände bei Verbannung entfernen, auch nach Kartenwechsel. Bei Stun Entwaffnung als expliziter Effekt prüfen; Rüstung bleibt am Körper, keine globale Inventarlöschung.

## Körper und Schadensmodell
Kein Bedarf Nahrung/Wasser/Schlaf/Erholung/Stimmung/Sauerstoff; keine Alterung, Fruchtbarkeit, Blutung, Schmerz, Gift, normale Krankheiten, Infektionen, Krebs, gewöhnliche Temperaturerkrankungen, Drogenwirkung. Psychische Empfindlichkeit 25%, EMP keine spezielle Anfälligkeit (nicht maschinell). Externe Hediffs gezielt abfangen, keine pauschale Löschung aller Hediffs; Stuns und echte Verletzungen zulassen. Verlust von Gliedmaßen bleibt bis zur Neumanifestierung. Keine Schnellheilung im Kampf; frühestens 2500 Ticks ohne Schaden UND außerhalb aktiver Kampfjobs/naher Feinde; Heilungsbudget pro Spielstunde 5 gewöhnlich, 10 Unsterblicher/Hexenkönig verteilt auf nichtpermanente Verletzungen. Keine Wiederherstellung fehlender Teile, Narben erst bei neuer Manifestierung.
Stärkefaktor S: Nacht 2/3 (gewöhnlich/König), Tag Dach 1/1, Tag frei .5/.75. Tag lokal 06–18, Nacht 18–06, künstliches Licht irrelevant; Sonnenfinsternis später. Kein Faktor auf MaxHP/Tempo/Cooldown/AP. Effektiver normaler Nahkampfschaden ×S, eingehender gewöhnlicher Schaden /S, magische numerische Effektstärke ×S (Dauer/Radius/Cooldown unverändert). Feuer/Brand auf Ziel ×4/×3 statt /S; direkte Feuer-DamageDefs und Brennen explizit prüfen, kein doppelter Multiplikator, kein Hitzeschutz. Reguläre Rüstungsprüfung beibehalten, kein mehrfacher globaler Patch. Bei Nazgûl vs. Nazgûl beide Seiten jeweils einmal. Westernis-Waffe ignoriert eingehenden Tagesresistenzfaktor, nicht normale Rüstung; ×2 Basisschaden gegen Ringgeister. Keine Sonderbehandlung für gewöhnliche Gegner.
Niederlage: echter Tod oder anhaltende kampfunfähige Gestalt (Vorschlag 600 Ticks downed; vorübergehender Stun zählt nicht), deterministisch verbannen, zufälliges Storyteller-Death-on-down gezielt prüfen und wenn nötig nur für Nazgûl ersetzen. Kein Gefangener/keine Rekrutierung des Originals; Geistereffekt, Loot genau einmal, Ausrüstung bereinigen, Registry atomar aktualisieren. Regeneration 30 Tage, Khamûl 40, Hexenkönig 60; Westernis 90/120/180 wenn markierter Treffer in letzten 2500 Ticks vor Niederlage. Rückzug ist keine Niederlage. Eine ID je aktiver Originalgestalt. Ringträger/Sauron spätere Regeln.

## Gemeinsame Fähigkeiten, Entwurfswerte
Zeit in Spielticks; 60 Ticks pro Realzeitsekunde bei 1x, 2500 Ticks pro Spielstunde, 60000 pro Spieltag.
- Terror-Aura: Radius 8 Zellen (König 12), Puls alle 120 Ticks, Furcht +0.035×S (König +0.05×S), max 1, stärkste Aura pro Puls statt Summe. Sichtlinie, feindliche lebende Ziele; Resistenz aus eigener Regel, normale psychische Empfindlichkeit 0–1 begrenzt. Außerhalb Aura 0.02/120 Ticks Abbau nach 300 Ticks. Ab .25 Bewusstsein −10%, ab .5 Bewegung −25%, Bewusstsein −20%, ab .8 einmalige Flucht 300 Ticks und 1200 Ticks Wiederholsperre. Kein Dauer-Stunlock. Keine eigene Wirkung auf Nazgûl, mechanoide oder eindeutig geistlose Ziele.
- Schwarzer Atem: Exposition innerhalb 3 Zellen mit Sichtlinie alle 250 Ticks +0.015×S, max 0.25 durch Nähe pro Spielstunde; keine Stapel durch mehrere Ringgeister. Bei erstmaligem 0.1 beginnt Krankheit; +0.10 pro Tag unbehandelt; ab .25 Bewusstsein −15%, ab .5 −30% und Bewegung −30%, ab .75 −60% und Bewegung −50%, bei 1 Tod. Athelas-Behandlung mit 6 Stunden Schutz, −0.35 Schwere; normale Medizin lindert, heilt nicht (Entwurf: Progression halbe Geschwindigkeit 1 Tag). Keine mechanischen/untoten Ziele, definierte Resistenzadapter.
- Morgulwunde: Nur bestätigter verletzender Treffer durch dafür markierte Waffe (20% Chance, König 30%, pro Ziel 1200 Ticks Sperre); initial 0.1, +0.15/Tag, ab .5 Bewusstsein −30%/Bewegung −30%; bei 1 später niedere Geisterverwandlung, in erster Version tödlich mit Warnung; Operation Splitter entfernen und Athelas erforderlich. Keine automatische Umwandlung zu einem der Neun.
- Schreckensschrei: Radius 12 (König 16), 120 Ticks Vorwarnung, +0.25×S Furcht (König +0.35×S), CD 2500/3000 Ticks, LOS; bei 0.8 Flucht gemäß Aura-Sperre.
- Geistige Wahrnehmung: normales Targeting, optional erweiterte Suche bis 25 Zellen (Khamûl 35); kein Wallhack/keine fremde Unsichtbarkeits-API ohne Adapter.
- Geisterkörper, Nachtverstärkung, Wiederkehr siehe oben.
Dynamischer Faktor nur auf initiale numerische Effekte, nicht spätere Krankheitsprogression. Effektgrenzen 0..1. Keine Angst-/Flucht-Ketten mehrerer Quellen.

## Individuelle Fähigkeiten (Tabletop-inspirierte Spielmechaniken)
| Figur | Wirkung bei S=1 | Reichweite / CD / Dauer |
|---|---|---|
| Khamûl | Lebensentzug 18 Schaden, heilt bis 9 tatsächlich erlittenen Schaden | 6 / 1800 / sofort |
| Dunkler Marschall | Verbündete +20% Nahkampfschaden | 10 / 3000 / 600 |
| Verräter | Verderbnis bei verletzendem Treffer: 12 Schaden über 600 Ticks, kein biologisches Gift gegen Mechs | Nahkampf / 1200 je Ziel / 600 |
| Schattenfürst | Fernkampfschaden ×0.75 | selbst + 6 / 3500 / 600 |
| Unsterblicher | Bei unterstütztem magischem Treffer bis 15 Heilung, keine Gliedmaßen; später Adapter | selbst / 1800 / sofort |
| Dwimmerlaik | Unterstützte aktive Fähigkeiten: verbleibender Cooldown +600 Ticks, keine globale Psycast-Manipulation | 10 / 3000 / sofort |
| Befleckter | Feindliches Bewusstsein −15%, Bewegung −15% | 6 / 3000 / 600 |
| Ritter von Umbar | Bei starkem Nahkampfgegner +25% Nahkampfschaden | selbst / 3000 / 750 |
Numerische Werte skalieren soweit sinnvoll mit S; prozentuale Buffs nicht über +50%, Schutz nicht unter ×0.5, keine multiplikativen Stacks identischer Effekte. Unsterblicher-Heilung als ausdrücklich begrenzte Ausnahme zur normalen Regeneration; Khamûl ebenso. Individuelle Kräfte nach Basis-KI testen.

## Hexenkönig
- Waffenzerstörung: 12 Zellen, LOS, 180 Ticks Vorwarnung, CD 5000; 35% der maximalen Waffen-HP bei S=1, nachts potenziell vollständige Zerstörung; nur ausgerüstete Waffe, keine Inventar-/Gebäudeeffekte. Warnung vor Angriff; Quest-/geschützte Artefakte nicht zerstören (Haltbarkeit min. 1), Kompatibilität prüfen.
- Belagerungsmagie: 12 Zellen, LOS, 180 Ticks Vorwarnung, CD 3000; 150×S Gebäudeschaden an einem feindlichen Gebäude; keine Flächenschädigung eigener Truppen. Grond später.
- Flammenschwert: CD 3500, Dauer 750; +12×S Brandschaden bei bestätigtem Hauptwaffentreffer; kein Eigenschaden durch Fähigkeit, normales fremdes Feuer gefährlich.
- Magische Lähmung: 10 Zellen, LOS, 120 Ticks Warnung, CD 3500, 300 Ticks; Bewegung −50%, Bewusstsein −20%, Caps 80%/50% Reduktion bei Skalierung; keine erneute Anwendung während Effekt +600 Ticks Sperre.
- Überlegener Terror: bereits in allgemeinen Werten.
- Magieunterdrückung: 10 Zellen, LOS, 120 Ticks Warnung, CD 5000, Dauer 600; blockiert nur ausdrücklich unterstützte Fähigkeiten; Royalty/Psycast-Mod-Adapter optional. Kein Entfernen von Fähigkeiten, kein permanenter Schaden.
KI: nur valide feindliche Ziele, Sichtlinie/Reichweite, keine allwissende Auswahl, keine Verschwendung auf ungültige Ziele, Cast-Warnung, Cooldown nur bei tatsächlichem Cast, Zielverlust abbrechen mit kurzer Wiederholsperre. Abklingzeiten speichern.

## Gegenmittel / Design / Abnahme
Feuer immer wirksam; Tageslicht, Abstand/Deckung, Athelas und Westernis als Gegenmaßnahmen. Warnungen/Tooltip zeigen Stärken, Schwächen, Gefahr, Dauer, Behandlung; native Briefe, Aragorn-Palette und eigene Icons, Effekte ohne permanenten visuellen Spam. Status-Hediff zeigt aktuelle Stärke. Tests: 9 Identitäten, volle Modliste + Core-only mit erforderlicher Basis, Tag/Nacht/Dach/Feuer mit festen Inputs, Immunitäten, Stun/Downed/Death, Waffendrop, Fremdwaffen, Cooldowns und Save/Load, Westernis-Markierung und Loot, Reiter/Pferd, mehrere Karten, Performance. GitHub CI kompiliert gegen verifizierte Referenzen; echte Tests auf Mac M3 erforderlich.
Quellen: https://rimworldwiki.com/wiki/Human ; https://rimworldwiki.com/wiki/Move_Speed ; https://rimworldwiki.com/wiki/Damage ; https://rimworldwiki.com/wiki/Downed ; https://rimworldwiki.com/wiki/Pain_Shock_Threshold ; https://rimworldwiki.com/wiki/Monosword ; https://rimworldwiki.com/wiki/Time ; https://rimworldwiki.com/wiki/Modding_Tutorials/Custom_Comp_Classes . Lore/Spezialisierungen gemäß bisheriger Recherche; Zahlen sind Moddesign, nicht Tolkien-Kanon. Lokale DLLs/Aragorn-ZIP in diesem Schritt nicht erneut zugänglich; konkrete API/Kompatibilität und Balance ungetestet.
