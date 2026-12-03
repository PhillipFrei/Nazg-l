# Nazgûl – Technischer Arbeitsplan (Entwurf, 2026-12-03)
Ergänzt NAZGUL_SPEZIFIKATION.md; bei Widersprüchen zu neuen Nutzeranforderungen gilt die neuere Planung. Kein Spielcode geändert.

## Grundlagen
RimWorld 1.6.4871 rev597; The Profaned zunächst als Basis, Harmony bei Bedarf, kein verpflichtendes Biotech/Royalty/Aragorn/Giddy-Up. Giddy-Up optional, API der tatsächlich installierten Version prüfen. Vollständige Figuren, separate Waffen und Reittier-Pawns. Eine feindliche Fraktion ohne notwendige Weltbasen. Die sieben lizenzierten Tabletop-Titel/Spezialisierungen sind keine Tolkien-Buchnamen. Eine sichtbare Gestalt; Geistabflug beim Tod. Keine erbeutbare Nazgûl-Ausrüstung; Waffen biokodiert plus eigene Regeln für Aufheben, Verlust, Tod und Bereinigung. Loot separat. Erste Version auf Raids, Hinterhalte und Jagdbegegnungen begrenzen; Endgame später.

## Architektur
- Gemeinsame Race/Health- und PawnKind-Definitionen; neun dauerhafte Identitäten mit individuellen Def-Daten. Humanlike vs. The Profaned-Basis und Reit-/Ausrüstungs-Kompatibilität zuerst prüfen. Eigenes DefModExtension, keine Gene.
- GameComponent mit gespeicherten Zuständen verfügbar/reserviert/manifestiert/verbannt/Finale/endgültig besiegt; eindeutiger ID, Pawn-Referenz, Rückkehr-Tick, Ring-Status, Reittier-Referenz. Eine Instanz je Identität über Karten, Welt und Quests. Spawn-Transaktion mit Rollback. Rückzug ist kein Tod. Kein unkontrolliertes PawnGroupMaker-Spawning. Save-Migration und Zustandsprüfung nach Laden, keine erzwungene Löschung bei unklarem Status.
- Normale Ausrüstung mit eigener Schadens-/Biocodierungslogik; Waffenwerte anderer Mods respektieren. Bei Tod nur einmal Loot, eigene Ausrüstung verschwindet auch wenn zuvor fallen gelassen; keine globale Löschung fremder Items.
- Stärkefaktor laut Nutzer: Nacht 2/3, Tag Dach 1/1, Tag frei .5/.75. Vorschlag: Nahkampf- und magische Effektstärke skalieren, Nicht-Feuerschaden invers skalieren, Feuer separat ×4/×3 ohne Tagesfaktor. Schmerz 0. Körpergröße etwa 1; Bewegung 120–150 % als Entwurf. Lokale Spielzeit, Dachprüfung, künstliches Licht irrelevant; genaue Dämmerung und Sonderkarten klären. Immunitäten gezielt: Nahrung, Schlaf, Blutverlust, Gift, Krankheiten, Alterung, Atmung; Stun/EMP/psychische Effekte, Regeneration und Niederschlagbarkeit noch abnehmen.
- Eigene Fähigkeitseffekte über Hediffs/Comps, KI mit Cooldowns/valider Zielwahl; Terror zunächst graduelle Schwächung mit Resistenz und zeitlich begrenzter Flucht; schwarzer Atem als behandelbarer Hediff, Morgulwunde als eigener Fluch; Athelas und Westernis als Gegenmittel/Anti-Nazgûl-Waffe. Waffenzerstörung nur am gültigen Ziel mit Warnung/Cooldown; magische Unterdrückung zunächst eigene Fähigkeiten, optionale Psycast-Adapter später.
- Separate Pferde, Giddy-Up-Adapter optional; zu Fuß ohne Adapter bzw. bei fehlgeschlagener Reitzuordnung. Kein Ersatzpferd mitten im Kampf. Tod des Pferds löst keine Wiederkehr des Reiters aus. Flugreittiere erst nach Framework-Prototyp.
- Eigene IncidentWorker / Questlogik, native Storyteller- und Karawanen-Map-Wege nach Prüfung der 1.6 API. Bedrohung steuert primär Gegnerzahl/Unterstützung, nicht individuelle Werte. Niedrigste Stufe genau ein verfügbarer Ringgeist; keine erzwungenen Doppelspawns, kein Incident ohne verfügbare Identität; Spawn-Reservierung bei Questannahme/Planung mit Ablauf. Keine frühe unvermeidbare Übermacht; Mindestkoloniealter, Vorwarnung und Ereignishäufigkeit festlegen.
- Endgame: alle neun gleichzeitig verbannt -> einmalige Finale-Quest, normale Regeneration während Finale aussetzen, vorhandene Identitäten kontrolliert wieder manifestieren. Sauron und neun Ringgeister. Ringbeute ist gewollte Lore-Abweichung. Ring-Transfer, Spieler-Träger, wiederkehrende Originale und endgültige Vernichtung erst nach konsistentem Design; keine Duplikate oder Endlosschleifen beim Loot.
- UI: native Briefe, Questbuch, Weltkarten-Navigation, eigene Statusansicht, Settings gemäß Aragorn. Referenzdateien exakt vergleichen, Design- und Grafikfreigabe. Deutsch/Englisch; keine globalen UI-Patches.
- Grafik: 27 Basis-Pawn-Texturen (S/N/E), Pferd separat, Waffen separat, ggf. extra Ost/West bei Asymmetrie; transparente PNG, einheitliche Pivot/Größe, Lesbarkeit im Spiel; eigene Icons, Geisterabflug, Kartenmarker. Keine Platzhalter in erster regulärer Version.

## Phasen und Abnahme
0. Lokale DLLs, Core und Mod-ZIPs prüfen; aktuelle ModsConfig sichern, Aragorn-UI und Renderpfad verifizieren. Lizenz/Referenzdateien nicht in öffentliches Repo kopieren.
1. Technischer Test: ein Pawn, echte Ausrüstung, Immunitäten, Debug-Spawn, Animation, Save/Load, optionaler Mount-Prototyp.
2. Identitätsverwaltung, Wiederkehr, Loot einmalig, zwei Karten, Questabbruch, Rückzug, Save/Load. Tag/Nacht und Feuer mit reproduzierbaren Schadentests.
3. Neun fertige Charaktere, Waffen, Pferd, gemeinsame Fähigkeiten, erste Hexenkönig-Fähigkeiten; Grafik- und KI-Abnahme.
4. Kolonieüberfall, Karawanenhinterhalt, Jagdort; Briefe/Queststatus/Einstellungen; Bedrohungsskala, keine Doppelgänger, sichere Kartenbereinigung.
5. Erste reguläre Testversion: ZIP mit DLL, Defs, Texturen, Übersetzung und Changelog; GitHub-CI; Mac M3 Ingame- und Modlistenprüfung.
6. Später: individuelle Fähigkeiten vollständig, Westernis/Athelas, Ring-Verwandlung, Sauron-Finale, Festungen, Flugreittiere, optionale Integrationen.

## Noch abzustimmen
- Grundgesundheit, Rüstung, Schaden, Stun, Niederschlagbarkeit, Heilung, Regenerationsdauer und Loot.
- Exakte Fähigkeitseffekte, Reichweiten, Cooldowns, Resistenzregeln, KI.
- Ereignisfrequenz, erste Angriffe und Skalierung; Unterstützungstruppen.
- Waffenverlust im Kampf, Pferd nach Tod des Reiters, Gefangennahme.
- Ringbeute vor/nach Finale, Spieler-Verwandlung und Identitätskonflikt, Ringverlust, endgültige Vernichtung.
- Umfang erste reguläre Version und Designfreigabe.

## Quellen und Grenzen
GitHub-Spezifikation: Design/NAZGUL_SPEZIFIKATION.md. RimWorld Wiki: https://rimworldwiki.com/wiki/Modding_Tutorials/GameComponent ; https://rimworldwiki.com/wiki/Modding_Tutorials/Custom_Comp_Classes ; https://rimworldwiki.com/wiki/Modding_Tutorials/RimWorld_1.6_Mod_Updates . Giddy-Up: https://steamcommunity.com/sharedfiles/filedetails/?id=3674332861 (grundsätzliche Unterstützung feindlicher Reiter, keine verifizierte lokale API).
Die lokalen Archive und DLLs konnten in diesem Planungsschritt nicht erneut geöffnet werden. Aktuell sichtbare ModsConfig.xml enthält nur Core, Royalty und Biotech; die vollständige aktive Modliste ist deshalb nicht bestätigt. Keine technische Abnahme oder Build behauptet.
