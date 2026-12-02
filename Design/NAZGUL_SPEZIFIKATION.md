# Nazgûl – verbindliche Anforderungen (2026-12-02)
Ersetzt die bisherige Planung kombinierter Reiter-Reittier-Figuren. Der bestehende dev1-Prototyp ist noch nicht entsprechend umgebaut.

## Identität und Reittiere
- Neun eindeutige Ringgeist-Identitäten pro Spielstand, maximal ein aktiver Pawn pro Identität, einschließlich Karten, Welt-Pawns, Karawanen und Quests.
- Ringgeister besitzen vollständige Figurentexturen; schwarze Pferde sind separate Pawns. Geflügelte Reittiere ebenfalls separat geplant.
- Giddy-Up optional. Aktive Modliste enthält memegoddess.giddyup (Giddy-Up 2 Continued). Ohne Giddy-Up erscheinen die Ringgeister zu Fuß; mit Giddy-Up beritten. Schnittstelle und Reitfähigkeit der gewählten Pawn-Rasse müssen geprüft werden; keine harte Assembly-Abhängigkeit.
- Besiegte Ringgeister können sich nach einer noch festzulegenden Regenerationszeit neu manifestieren und mit neuem Pferd zurückkehren. Tod des Pferds allein ist keine Niederlage des Reiters.
- Vorgeschlagene Implementierung: persistente GameComponent mit Identitäts-ID, Pawn-Referenz, Zustand und frühestem Wiederkehr-Tick. Spawn-Reservierung zentral, Freigabe bei Fehler, Wiederherstellung nach Laden. Keine zufällige Mehrfachgenerierung durch PawnGroupMaker.
- Kein natürlicher Tod durch Alterung; gewöhnliche Waffen können äußere Gestalt besiegen, aber nicht dauerhaft vernichten. Unsichtbarkeit ohne Kleidung, geistige Wahrnehmung.

## Werte (Nutzervorgabe)
| Zustand | Nazgûl | Hexenkönig |
|---|---:|---:|
| Nachts | 200 % | 300 % |
| Tagsüber unter Dach | 100 % | 100 % |
| Tagsüber im Freien | 50 % | 75 % |
| Feuerschadensmultiplikator | 4 | 3 |
| Schmerzempfindlichkeit | 0 % | 0 % |

Vorschlag, noch nicht abgenommen: Stärke skaliert Nahkampfschaden, magische Effekte, Terror und Widerstandsfähigkeit, nicht Bewegung oder Feuermultiplikator. Lokale Spielzeit, Dachprüfung, künstliches Licht ohne Einfluss. Definition von Tag/Nacht und genaue Stat-Skalierung offen.

## Fähigkeiten
Alle: Terror-Aura, Schwarzer Atem (bis zum Tod), Morgul-Klinge (potenziell unterworfener Geist), Schreckensschrei, geistige Wahrnehmung, Unsichtbarkeit ohne Kleidung, Wiederkehr, Nachtverstärkung. Flug durch Reittiere.
Hexenkönig zusätzlich: Waffen aus Entfernung zerbrechen, Belagerungsmagie (Stein schwächen, Grond verstärken), Flammenschwert, magische Lähmung/Verstummen, überlegene Terror-Aura, Magieunterdrückung. Filmvorlage für Stabzerstörung als Inspiration, nicht Buchkanon.
Konkrete Reichweiten, Dauer, Cooldowns, Resistenzregeln, Regenerationszeit, Verhalten bei Gefangenschaft und Quest-/Raidhäufigkeit offen. Keine globale Magie- oder Waffen-Patches ohne eng begrenzten Effekt.

## Nächste Schritte
1. Pawn-Kompatibilität mit Giddy-Up prüfen und persistente Identitäten/Manifestierung entwickeln.
2. Hexenkönig und separates Pferd mit je drei transparenten Spieltexturen, ab-/aufsitzen testen.
3. Tag/Nacht, Dach, Feuer und Schmerz mit isolierten Tests.
4. Alle neun Identitäten; Basisfähigkeiten; Hexenkönig-Fähigkeiten.
5. Kolonieüberfälle, Karawanenhinterhalte, Questkarten und UI nach Aragorn-Referenz.
6. Flugreittiere, Gesamtabnahme inklusive Mac M3 und voller Modliste.

Tests: Mehrfach-Spawn, gleichzeitig mehrere Karten, Save/Load, Pferdetod, Reitertod, Rückzug, Wiedermanifestierung, mit/ohne Giddy-Up. Keine behauptete Ingame-Abnahme vor tatsächlichem Test.
