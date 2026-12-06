## Fresh-Runner-Paket-Smoke: Docker Engine, Readiness und fail-closed Auth nach PR #771 (2026-12-06)

[PR #771](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/771) wurde als Merge [31391765e17365e2cfd5c721375ae6c2ac273bd1](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/31391765e17365e2cfd5c721375ae6c2ac273bd1) übernommen. Der Fresh-Runner-Smoke prüft auf Ubuntu 24.04 amd64 nun zusätzlich die Erreichbarkeit der installierten Docker Engine (systemd-Readiness plus docker info), validiert Controller-Health und Cluster-Status als JSON mit begrenzten Wiederholungen und wartet vor sowie nach dependency-ordered Neustarts von etcd, Control und Agent. Die negative Secret-Prüfung verlangt jetzt ausdrücklich, dass der Agent-Private-Key vorhanden ist, und prüft anschließend als unabhängiger Account den verweigerten Zugriff; Credential-Inhalte werden nicht ausgegeben.

Die Post-Merge-Prüfungen waren erfolgreich: [Native inklusive Real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47708493678), [Test-Job](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47708493678/job/146268421927), [Real-etcd-Job](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47708493678/job/146268421630), [Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47708493735) und [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47708493777). Frühere Läufe fanden dabei zwei echte Testfehler (fehlquotierter Contract-Marker und fehlende Root-Berechtigung im test -f-Check); beide wurden korrigiert und erst danach als bestanden gewertet.

Die Evidence bleibt ausdrücklich "fresh-runner-package-preflight-only; not immutable RC production evidence". RC3 bleibt unverändert No-Go (Tag-Commit 6fad5ce4f13120d45f5bd0b47e6597dc9a472987), productionReady=false, Countdown **84/100**. Der nächste Kandidat muss als neuer unveränderlicher RC exakt auf Main 31391765e17365e2cfd5c721375ae6c2ac273bd1 getaggt und anschließend durch alle taggebundenen Live-Gates geführt werden.

## Fresh-Runner-Paket-Smoke: Readiness, Neustarts und negative Secret-Autorisierung nach PR #769 (2026-12-06)

[PR #769](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/769) wurde als `5855dbb48616fcc04afb79daaa455de914836160` gemergt. Der Fresh-Runner-Smoke installiert das Debian-Paket auf Ubuntu 24.04 amd64 und führt nun zusätzlich eine begrenzte Controller-Readiness-Wartephase, Neustarts in Abhängigkeitsreihenfolge (`werftkern-etcd.service`, `werftkern-control.service`, `werftkern-agent.service`) sowie eine negative Prüfung der privaten Agent-Schlüsselberechtigung für einen unabhängigen Account aus. Es werden keine Geheimnisinhalte ausgegeben.

Die Post-Merge-Prüfungen waren erfolgreich: [Native inklusive Real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47701050642), [Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47701050658) und [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47701050669). Die Evidence bleibt ausdrücklich `fresh-runner-package-preflight-only; not immutable RC production evidence`; `productionReady=false`.

RC3 bleibt unverändert No-Go (Tag-Commit `6fad5ce4f13120d45f5bd0b47e6597dc9a472987`). Der nächste Kandidat muss als neuer unveränderlicher RC exakt auf Main `5855dbb48616fcc04afb79daaa455de914836160` getaggt und anschließend durch alle taggebundenen Live-Gates geführt werden. Countdown bleibt **84/100**; Punkte 10–13, 57–58 und 91–100 bleiben offen.

## RC3-Live-Gates: No-Go und Installationsfix (2026-12-06)

Der Pre-Release-Candidate [v0.2.0-rc.3](https://github.com/JossefMo1/Werftkern_Kubernetes/releases/tag/v0.2.0-rc.3) war exakt an den Tag-Commit `6fad5ce4f13120d45f5bd0b47e6597dc9a472987` gebunden. Build/Attestation, Source/Privacy, Kubernetes-Contracts, Native-Test und Real-etcd liefen erfolgreich. Die taggebundenen [Real-VM](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47670843259/job/146150233979), [Upgrade/Rollback](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47670843259/job/146150233945) und [Load/Soak](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47670843259/job/146150233914)-Läufe scheiterten jedoch beim installierten Setup mit `CREDENTIAL_PARENT_DIRECTORY_UNSAFE`. RC3 bleibt unverändert **No-Go** und wird nicht nachqualifiziert; die Release-Metadaten melden `immutable=false` und keine Assets.

[PR #766](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/766) wurde als `5b11887d46c1e0c0a1a92fcd34a744405edf50a7` gemergt. Der echte [Ubuntu-24.04-Paket-Smoke](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47695200886/job/146226482952) besteht nun: Debian-Paketinstallation, privilegiertes `werft setup`, etcd/Controller/Agent, mTLS-Health, CLI-Status und Berechtigungsgrenzen. Dieser Lauf ist ausdrücklich Fresh-Runner-Preflight und kein unveränderliches Production-Gate.

Countdown bleibt **84/100**, `productionReady=false`, Entscheidung **no-go**. Für den nächsten Lauf ist ein neuer unveränderlicher RC auf Main `5b11887d46c1e0c0a1a92fcd34a744405edf50a7` erforderlich; RC3 bleibt unverändert.

## RC2-Live-Gates: No-Go und Root-Setup-Fix (2026-12-06)

Der Pre-Release-Candidate [v0.2.0-rc.2](https://github.com/JossefMo1/Werftkern_Kubernetes/releases/tag/v0.2.0-rc.2) ist unveränderlich an den Tag-Commit `cd2fda5f00e02d348b861460c7c7c0b386763fb1` gebunden. Build/Attestation, Contracts, Publication-Audit und Real-etcd liefen erfolgreich. Die taggebundenen Ubuntu-Upgrade/Rollback- und Load/Soak-Läufe scheiterten jedoch beide beim Setup mit `PARENT_OWNER_UNTRUSTED`; deshalb wurde kein Production-Gate geschlossen und RC2 wird nicht nachqualifiziert.

[PR #763](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/763) wurde als `a1b514242b557c4a022d90a02c1adc37d71e77b6` gemergt. Root darf damit service-owned Setup-Eltern initialisieren; unprivilegierte Parent-Owner-/Writable-Grenzen bleiben fail-closed. Native-Test, Contracts, Publication-Audit und Real-etcd des PRs waren erfolgreich. Diese Härtung ist nur Preflight-Evidence und kein Production-Gate.

Der Tracker-Sync [PR #764](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/764) wurde als `e9800929199c67257ad193ced6575576ffb2fbe8` gemergt. Countdown bleibt **84/100**, `productionReady=false`, Entscheidung **no-go**. Für einen neuen RC ist ein neuer Tag auf dem aktuellen Main und ein vollständiger taggebundener Live-Lauf erforderlich; RC2 bleibt unverändert.

## QA-Vertrag für historische dev.3-Kompatibilität nach PR #761 (2026-12-06)

[PR #761](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/761) ergänzt einen Contract-Test für den historischen Native-Kompatibilitätspfad. Der Test bindet den exakten dev.3-Commit, verlangt bei fehlender Historie den fail-closed-Status `previousAgentCompatibilityVerified=false` und stellt sicher, dass der echte Vorgänger-Test nur bei `WERFT_COMPAT_BASE_AVAILABLE=true` läuft. Externe Bundles bleiben an Manifest und SHA-256 gebunden; Mock-Fallbacks sind ausgeschlossen.

Die PR- und Post-Merge-Checks waren erfolgreich: [PR Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47664029422), [PR Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47664029395), [PR Publication Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47664029382), [Post-Merge Native inkl. Real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47664415986), [Post-Merge Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47664415945) und [Post-Merge Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47664415941).

Dies ist QA-/CI-Vertragsevidence und kein Live-Production-Gate. Issue #8 bleibt offen; Countdown **84/100**, `productionReady=false`, die RC1-No-Go-Entscheidung und die offenen Punkte 10–13, 57–58 sowie 91–100 bleiben unverändert.

## RC1-Attestation-Prüfung nach PR #749/#750 (2026-12-06)

Die Prüfung des unveränderten Pre-Release-Candidates `v0.2.0-rc.1` auf `db27ffd49965aea952e13826e0899960b4a5898a` fand im ausgelieferten Workflow-Artefakt einen echten Integritätsfehler: `ATTESTATION_SHA256SUMS` enthielt `release-assets/attestations/*`, obwohl das extrahierte Artefakt `attestations/*` als Root enthält. Die Basis-`SHA256SUMS` war erfolgreich; die selbständige Attestation-Prüfung schlug fehl.

RC1 wurde nicht verändert und nicht nachqualifiziert. [PR #749](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/749) erzeugt und prüft die Attestation-Prüfsummen künftig relativ zum Upload-Root; [PR #750](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/750) dokumentiert Befund und erforderliche Neubewertung. Die PR-/Post-Merge-Checks waren erfolgreich, einschließlich Real-etcd im Native-Workflow. Die lokale relative Nachprüfung bestand, ist aber keine Live- oder RC1-Evidence.

Ein neuer unveränderlicher RC muss aus dem korrigierten Workflow gebaut und vollständig verifiziert werden. Countdown bleibt **84/100**, `productionReady=false`; kein Production-Gate wird dadurch geschlossen.

## Native-Datenwurzel auf 0750 nach PR #743 (2026-12-06)

[PR #743](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/743) begrenzt die Native-Datenwurzel `/var/lib/werftkern` auf Modus `0750` und `root:wk-runtime`. Debian-Postinst und `ensureDataRoot` setzen dieselbe Parent-Grenze; die darunterliegenden Secret-/Volume-Pfade bleiben privat. Package-Layout- und Setup-Regressionen sichern die Grenze.

Die automatisierten PR- und Post-Merge-Prüfungen liefen erfolgreich: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47590591448), [Kubernetes/Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47590591367), [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47590591359) sowie [Post-Merge Native inklusive Real-etcd-Job](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47590820143). Privilegierte Ubuntu-E2E-, Upgrade/Rollback-, Load/Soak- und PITR-Läufe wurden dabei nicht ausgeführt.

Dies ist automatisierte Security-/Runtime-Preflight-Evidence und kein Live-Production-Gate. RC1 `v0.2.0-rc.1` bleibt am unveränderten Commit `db27ffd49965aea952e13826e0899960b4a5898a`, der Countdown bleibt `84/100`, `productionReady=false` und die Go-/No-Go-Entscheidung bleibt offen.

## CoreDNS-Ausführung ohne Root nach PR #739 (2026-12-06)

[PR #739](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/739) führt das separat verifizierte CoreDNS-Binary im systemd-Dienst jetzt als `wk-runtime` statt als root aus. Für den DNS-Listener wird ausschließlich `CAP_NET_BIND_SERVICE` über `AmbientCapabilities`/ `CapabilityBoundingSet` gewährt; Corefile und private DNS-Zone sind für den Dienst explizit read-only. Die Package-Layout-Regression prüft Benutzer-/Gruppenbindung, Capability- und Pfadgrenze.

Die PR-Prüfungen [Native 47585151864](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47585151864), [Kubernetes/Contracts 47585151871](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47585151871) und [Source/Privacy 47585151848](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47585151848) sowie die Post-Merge-Prüfungen [Native 47585404265](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47585404265), [Kubernetes/Contracts 47585404500](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47585404500) und [Source/Privacy 47585404339](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47585404339) waren erfolgreich; der Native-Lauf enthielt den erfolgreichen Real-etcd-Job [145879147362](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47585404265/job/145879147362).

Diese Änderung ist automatisierte Security-/Runtime-Preflight-Evidence für künftige Kandidaten. Der unveränderte RC1 bleibt auf `db27ffd49965aea952e13826e0899960b4a5898a`, Countdown **84/100**, `productionReady=false`, Entscheidung **no-go**; kein Production-Gate wurde geschlossen.

## Discovery-Zonen-Härtung nach PR #735 (2026-12-05)

[PR #735](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/735) schreibt die dynamische CoreDNS-Zone aus `werft discovery` jetzt atomar mit Dateimodus `0600` statt `0644`. Die Zone enthält Live-Workload-Endpunkte und bleibt damit auf den bereits unprivilegierten Service-Pfad begrenzt. Der neue Go-Test `TestDiscoveryZoneIsPrivate` prüft den effektiven Modus.

PR-Native [47579821516](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47579821516), PR-Contracts [47579821451](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47579821451), PR-Source/Privacy [47579821461](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47579821461) sowie die Post-Merge-Prüfungen Native [47580803448](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47580803448), Contracts [47580803408](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47580803408) und Source/Privacy [47580803418](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47580803418) waren erfolgreich; der Native-Lauf enthielt einen erfolgreichen Real-etcd-Job.

Diese Änderung ist automatisierte Security-/Runtime-Preflight-Evidence für künftige Kandidaten. Der unveränderte RC1 bleibt auf `db27ffd49965aea952e13826e0899960b4a5898a`, Countdown **84/100**, `productionReady=false`, Entscheidung **no-go**; kein Production-Gate wurde geschlossen.

## Compatibility-Input-Härtung nach PR #729 (2026-12-05)

[PR #729](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/729) bindet externe dev.3-Kompatibilitätsbundles vor dem Entpacken an ein Sidecar-Manifest. Die Prüfung erzwingt den historischen Commit `67f5617188a8536d0ce915267a27ed552e55687e`, Paket `0.2.0~dev3`, Architektur `amd64`, den genehmigten Bundle-SHA-256 `ae14dd172a8286876b0f6d8f1b2806d4d1da5012ca633b48cf1eecad5a9b7fd8` und `productionReady=false`; doppelte JSON-Schlüssel, Symlinks sowie Commit-, Versions-, Architektur- und Digest-Abweichungen werden fail-closed abgewiesen.

Die PR-Prüfungen [Native 47568135550](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47568135550), [Kubernetes 47568135608](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47568135608) und [Source/Privacy 47568135514](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47568135514) sowie die Post-Merge-Prüfungen [Native 47568406874](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47568406874), [Kubernetes 47568406898](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47568406898) und [Source/Privacy 47568406876](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47568406876) waren erfolgreich.

Dies ist ausschließlich Release-Input-/Security-Preflight. Die autorisierte historische Bundle-Lieferung fehlt weiterhin (Issue [#8](https://github.com/JossefMo1/Werftkern_Kubernetes/issues/8)); kein Single-Host-Production-Gate wird dadurch geschlossen. RC1, Countdown **84/100**, `productionReady=false` und die No-Go-Entscheidung bleiben unverändert. Funktionaler Main-Pointer: [a7a31018](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/a7a310186f0c2673f8cce08943bdf5dea03bb537).

## Release-/Security-Preflight nach PR #719–#725 (2026-12-05)

Der letzte funktionale Main-Tip vor diesem Dokumentations-Commit ist [34b4a705](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/34b4a705e5c98fef7d6a84f4383fa172b138979d); der aktuelle Branch-Tip enthält zusätzlich diese Dokumentationsänderung. Die nach dem RC-Freeze integrierten Änderungen sind Preflight-Härtungen für einen künftigen Kandidaten:

- [PR #719](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/719) bindet RC-Asset-Publikation an Release-Tag, Candidate-Commit und Main-Ancestor.
- [PR #720](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/720) weist malformed RC-Trigger-Tags fail-closed ab.
- [PR #722](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/722) weist normalisierte Asset-Namenskollisionen bei abweichendem SHA-256-Digest ab.
- [PR #723](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/723) prüft PKI-Bundle- und Credential-Parent-Grenzen vor Rotation und Lock-Erzeugung.
- [PR #725](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/725) synchronisiert den Tracker mit den gemergten PRs.

PR- und Post-Merge-Checks waren erfolgreich, einschließlich Real-etcd im Native-Workflow:
[Native 47564116856](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47564116856),
[Kubernetes 47564116850](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47564116850),
[Source/Privacy 47564116803](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47564116803).

Diese Nachweise schließen kein Production-Gate und requalifizieren den RC nicht rückwirkend. Der unveränderte RC1 bleibt auf `db27ffd49965aea952e13826e0899960b4a5898a`, Paket-SHA-256 `82207bd40148343416eb159b8a9ec9acc0e952a6b51b9777cdeb4bee56246746`, Evidence-Digest `sha256:e0583290a7fead9ff20108cb75d74a96561c8b4d4f4226fbe79cfe72fac29a63`, `productionReady=false`, Countdown **84/100** und Entscheidung **no-go**.

Offen bleiben insbesondere die Punkte 10–13, 57–58 und 91–100 sowie unabhängige Maintainer-Prüfung, Nutzerfeedback und unveränderliche Release-Assets. HA/Multi-Host und Kubernetes-Production bleiben außerhalb des ersten Scopes.

# Aktueller Produktionsstand — 2026-12-05

> Dieser Abschnitt ist der maßgebliche Stand für den ersten Native-Single-Host-Release. Ältere Laufberichte und Handoffs weiter unten bleiben historische Evidence und dürfen nicht als aktueller Status interpretiert werden.

## Roadmap-/Release-Stand

## Runtime-Verzeichnisgrenze nach PR #713

PR [#713](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/713) wurde als Merge [758313fd4da2242a387c5f9429105f690386f95b](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/758313fd4da2242a387c5f9429105f690386f95b) übernommen. Der Docker-Adapter validiert bestehende Parent-Verzeichnisse vor `MkdirAll` und weist Symlinks, fremde Eigentümer sowie unzulässige Schreibrechte fail-closed ab. Secret-/Volume-Roots werden zusätzlich auf `0700` und Eigentümer des effektiven Service-Users gebunden. Regressionen beweisen, dass keine Root-Erstellung über symlinked Parents umgeleitet wird.

Die PR-Prüfungen [Native 47475814039](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47475814039), [Kubernetes/Contracts 47475813988](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47475813988) und [Source/Privacy 47475813958](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47475813958) bestanden; Native-Test und Real-etcd waren erfolgreich. Privilegierte Live-Jobs wurden planmäßig übersprungen. Diese nach dem RC-Freeze gemergte Härtung ist Preflight-Evidence und schließt kein Production-Gate. RC1, Countdown **84/100**, `productionReady=false` und No-Go bleiben unverändert.

## mTLS-Credential-Parent-Grenze nach PR #710

PR [#710](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/710) wurde als Merge [7bf3634e4f4036772d565f88f749d57dc63019ab](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/7bf3634e4f4036772d565f88f749d57dc63019ab) übernommen. Die Credential-Lesegrenze weist group/other-writable oder untrusted Parent-Verzeichnisse vor dem Öffnen von CA-, Zertifikats- und Key-Dateien ab; root-owned sticky Temp-Parents bleiben für isolierte Testpfade erlaubt. Der Regressionstest TestClientFilesRejectsWritableCredentialParent und die Checks [Native 47470712120](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47470712120), [Kubernetes/Contracts 47470712124](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47470712124), [Source/Privacy 47470712109](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47470712109) sowie Real-etcd waren erfolgreich; privilegierte Live-Jobs wurden planmäßig übersprungen. RC1, Countdown **84/100**, productionReady=false und No-Go bleiben unverändert. Diese nach dem RC-Freeze gemergte Härtung ist Preflight-Evidence, keine Production-Gate-Schließung.

## Restore-Zielzustand gegen stale Receipts gehärtet nach PR #707

PR [#707](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/707) wurde als Merge [`e95c2e2017495e0ad8928a262297c0ea4bdcca73`](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e95c2e2017495e0ad8928a262297c0ea4bdcca73) übernommen. Restore-Ziele mit vorhandenen Idempotency-Receipts werden fail-closed abgewiesen, damit verworfene Workloads nicht über alte Wiederholungs-Receipts wieder als erfolgreich erscheinen. Der Regressionstest und die PR-Checks [Native 47464328650](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47464328650), [Kubernetes/Contracts 47464328643](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47464328643) und [Source/Privacy 47464328619](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47464328619) waren erfolgreich; privilegierte Live-Jobs wurden planmäßig übersprungen. RC1 bleibt `db27ffd49965aea952e13826e0899960b4a5898a`, Countdown **84/100**, `productionReady=false`.

## Primär-Endpunkt-Reihenfolge nach PR #704

PR [#704](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/704) wurde als Merge [`d5e297ef4933f26a1e0c94cb2801529a7d35e87b`](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/d5e297ef4933f26a1e0c94cb2801529a7d35e87b) übernommen. Die Client-Failover-Reihenfolge bewahrt `server` als primären Endpunkt, dedupliziert `servers` und begrenzt die Konfiguration auf fünf eindeutige Endpunkte. Regressionen sowie die PR-Checks [Native 47457911775](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47457911775), [Kubernetes/Contracts 47457911764](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47457911764) und [Source/Privacy 47457911785](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47457911785) waren erfolgreich. Die privilegierten Live-Jobs wurden planmäßig übersprungen; die nach dem RC-Freeze gemergte Änderung schließt kein RC-/Production-Gate. Main ist `d5e297ef4933f26a1e0c94cb2801529a7d35e87b`, RC1 bleibt `db27ffd49965aea952e13826e0899960b4a5898a`, Countdown **84/100**, `productionReady=false`.

## Join-/Endpoint-Härtung nach PR #702

- [PR #702](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/702) prüft beim Worker-Join jetzt primäre und Failover-Control-Plane-Endpunkte vor jeder lokalen Agent-State-Persistierung. Ungültige oder nicht TLS-geschützte `servers`-Einträge werden fail-closed verworfen.
- Verifiziert durch Regressionstest `TestValidateJoinClientRejectsUntrustedFailoverEndpoint`, erfolgreiche PR-/Post-Merge-Checks und einen erfolgreichen real-etcd-Job ([Native 47455183239](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47455183239)). Privilegierte Live-Jobs bleiben übersprungen.
- Main steht auf `83d7264bc45b568192e400516bcd29bdff36c086`; RC1 und alle RC-Digests bleiben unverändert. Countdown **84/100**, `productionReady=false`. Kein Production-Gate wird durch diese Härtung geschlossen.

## Runtime-/Security-Härtung nach PR #696

[PR #696](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/696) ist als [`da1db8c8fbddc63c5293415dfe2819320c188cf0`](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/da1db8c8fbddc63c5293415dfe2819320c188cf0) gemergt. Digest-gepinnte Docker-Images werden vor der Container-Erstellung gegen die vom Daemon gemeldete Identität geprüft; Abweichungen werden fail-closed abgewiesen. Native-, Kubernetes/Contracts- und Source/Privacy-Post-Merge-Prüfungen waren erfolgreich. Die Änderung ist für künftige Kandidaten bestimmt, ändert weder RC1 noch die Production-Gates; Countdown **84/100**, `productionReady=false`, **no-go**.

### Scope und Entscheidung

Der erste Production-Zielumfang bleibt Ubuntu 24.04 LTS amd64 auf **einem Host** mit einem Controller, lokalem Worker, Docker Engine, etcd, mTLS, CLI und lokalem Dashboard. HA/Multi-Host, Quorum-/Partitionstoleranz, produktiver Kubernetes-/k0s-Lifecycle, Cloud-/Site-Recovery, Datenbank-HA, GPU, Air-Gap und hostile Multi-Tenancy bleiben Erweiterungspfade außerhalb dieses Releases. Die Entscheidung ist **no-go**; `productionReady=false`.

## Release Candidate v0.2.0-rc.1

- Tag: [`v0.2.0-rc.1`](https://github.com/JossefMo1/Werftkern_Kubernetes/releases/tag/v0.2.0-rc.1), exakt auf [`db27ffd49965aea952e13826e0899960b4a5898a`](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/db27ffd49965aea952e13826e0899960b4a5898a).
- Der GitHub-Release ist ein Pre-Release; die Release-Metadaten melden derzeit `immutable=false` und **keine Assets**. Deshalb ist die RC-Unveränderlichkeits-/Artefaktprüfung nicht geschlossen.
- Taggebundener Build: [Workflow 47334875813](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47334875813), Evidence-Digest `sha256:e0583290a7fead9ff20108cb75d74a96561c8b4d4f4226fbe79cfe72fac29a63`.
- Paket `werftkern_0.2.0~rc1_amd64.deb`, SHA-256 `82207bd40148343416eb159b8a9ec9acc0e952a6b51b9777cdeb4bee56246746`.
- Der taggebundene Native-Lauf [47334875776](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47334875776) bestand die damals ausgeführten Jobs; PITR wurde übersprungen. Diese Daten werden nicht als vollständiger Production-Nachweis ausgegeben.

## Manuelle RC-Asset-Publikation (2026-12-04)

Der gemergte Workflow [`native-release-publish.yml`](https://github.com/JossefMo1/Werftkern_Kubernetes/blob/1b323b1ef60b430e97627335cd191a441896d279/.github/workflows/native-release-publish.yml) ist ausschließlich manuell und append-only. Er akzeptiert nur ein bereits vorhandenes `v0.2.0-rc.N`-Pre-Release mit leerer Asset-Liste, prüft den exakten Tag-Commit, lädt ausschließlich den erfolgreichen passenden [`native-rc.yml`](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/workflows/native-rc.yml)-Lauf herunter und verifiziert Identitäts-, Supply-Chain-, `SHA256SUMS`- und Attestierungsnachweise.

Die Assets werden ohne `--clobber` hochgeladen und anschließend fail-closed auf exakte Asset-Anzahl, eindeutige Basenames und den GitHub-Release-API-SHA-256-Digest jedes Assets gegen die lokale `sha256sum` geprüft. Der Receipt `native-release-publication.json` bleibt ausdrücklich `assetsUploaded=false`, `productionReady=false` und `release-asset-publication-only; not production evidence`, bis der autorisierte Workflow tatsächlich ausgeführt wurde. Der aktuelle Main-Stand [`6a1eef6`](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/6a1eef62d3821b269680435cda7b1af8f681fea1) ändert keine RC-Evidence.

Der Workflow wurde in diesem Lauf nicht dispatcht. Für `v0.2.0-rc.1` bleiben daher `immutable=false` und **keine Assets** der belegte GitHub-Stand; Countdown und `productionReady=false` bleiben unverändert. Es wird kein weiterer Tag-/Dispatch-Versuch wiederholt.

## Aktueller Main-Harness (nicht RC-Evidence)

- Funktionaler Main-Commit: [`08ad4c81139e6dca1fb9d142b23f0979c201ce16`](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/08ad4c81139e6dca1fb9d142b23f0979c201ce16).
- Tracker-Synchronisierung auf Main: [`f86312388c521e5e16e0f2569ee00ff479870dba`](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/f86312388c521e5e16e0f2569ee00ff479870dba).
- Main-Lauf [47377220899](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47377220899), Ubuntu-VM-Job [145196789394](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47377220899/job/145196789394).
- Main-Artefakt [15861493211](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47377220899/artifacts/15861493211), Digest `sha256:4a2753003136f30d1a2fd52e99222e1ea7b829b5832cb78fd0ea3fab5722f98b`; Paket `werftkern_0.2.0~dev4_amd64.deb`, SHA-256 `a2c928afb5909a8b59f71b2b30e13b70751ed9112174e5f2ba0efd9599645394`.
- Negativtest: ungültiges Image-Referenz-Manifest wurde mit Exit-Code 1 und Marker `IMAGE_DIGEST_REQUIRED` abgewiesen; `stateUnchanged=true`.
- Fehlerjournal: 113 Zeilen, 5 Fehlerzeilen, 2 informative, 3 erwartete, 0 unerwartete Marker, 0 Leaks; Review bestanden.
- Diese Main-Evidence ist ausdrücklich `unqualified-lab-mechanics-only; not production evidence` und **requalifiziert den RC1 nicht**. Main-Pakete und Main-Artefakte dürfen nicht als RC-Artefakte ausgegeben werden.

## Tracker und offene Gates

Der Tracker steht auf **84/100** geschlossenen Punkten. Offen sind `10, 11, 12, 13, 57, 58, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100`. Besonders offen bleiben die unveränderte RC-Evidence-Konsolidierung, Paket-/Artefaktabgleich, Einschränkungs- und Troubleshooting-Dokumentation, Maintainer-Feedback, Go/No-Go und die Veröffentlichung. Issue [#16](https://github.com/JossefMo1/Werftkern_Kubernetes/issues/16) und die PRs [#676](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/676) bis [#680](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/680) enthalten die zugehörigen Handoffs.

Die historische Kompatibilitätsbasis in Issue [#8](https://github.com/JossefMo1/Werftkern_Kubernetes/issues/8) bleibt ohne owner-authorisierten, digestgebundenen dev.3-Nachweis unverifiziert. Die gewünschte Branch-Protection aus Issue [#7](https://github.com/JossefMo1/Werftkern_Kubernetes/issues/7) bleibt wegen fehlender GitHub-Administration offen. Es werden keine weiteren Tag-/Dispatch-Versuche wiederholt, solange die dafür nötige Autorisierung bzw. Release-Immutability nicht nachgewiesen ist.


## RC1-Evidence-Handoff und unveränderliche Release-Grenze (2026-12-04)

Der erste Native-Kandidat ist als **v0.2.0-rc.1** auf
[db27ffd49965aea952e13826e0899960b4a5898a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/db27ffd49965aea952e13826e0899960b4a5898a)
eingefroren und als [GitHub-Pre-Release](https://github.com/JossefMo1/Werftkern_Kubernetes/releases/tag/v0.2.0-rc.1)
veröffentlicht. Der taggebundene RC-Lauf
([47334875813](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47334875813))
bestand reproduzierbaren Doppel-Build, Paket-/Manifestbindung, SPDX-SBOM und
verifizierte OIDC-Provenienz/Signaturen. Der Native-Lauf
([47334875776](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47334875776))
bestand die verfügbaren Ubuntu-24.04-, Docker-/etcd-, Workload-, Neustart-,
Backup/Restore-, Upgrade/Rollback- und begrenzten Load-/Soak-Mechaniken.

RC-Paket-SHA-256:
`82207bd40148343416eb159b8a9ec9acc0e952a6b51b9777cdeb4bee56246746`.
RC-Evidence-Artefakt-Digest:
`sha256:e0583290a7fead9ff20108cb75d74a96561c8b4d4f4226fbe79cfe72fac29a63`.
Die Evidence ist ausdrücklich **unqualified-lab-mechanics-only**; `productionReady=false`.
Der PITR-Schritt wurde übersprungen und ist kein Nachweis. Die aktuelle Main-Linie
liegt mit `ea3be7c1709f78396075814d5abd60b78b0804ad` nach dem RC-Freeze und
wird nicht rückwirkend dem RC zugerechnet.

Countdown: **84/100**. Offen: Maintainer-Definition/Feedback (`10, 96–98`),
RC-Identität/Tag-Handoff-Dokumentation (`11–13`), negative Zustands-/Journal-
Reviews (`57–58`), Evidence-Konsolidierung/Dokumentation (`91–95`) und
Veröffentlichungsentscheidung (`99–100`). Der nächste sinnvolle Schritt ist
eine unabhängige Maintainer-Prüfung desselben RC; kein neues Runtime-Artefakt
und keine Änderung am RC-Tag.

## Docker-API-Transport gegen Umgebungsproxy gehärtet (2026-12-04)

PR [#664](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/664) ist als Main [bc3d967d](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/bc3d967dd6c76ad3bbc8e6762169ed0987aea1a4) gemergt. Der privilegierte Docker-API-Client setzt im Unix-Socket-Transport jetzt explizit Proxy: nil; ein Regressionstest verhindert, dass HTTP(S)_PROXY die Control-Plane-Aufrufe umleitet. Der native Security-Source-Contract bindet die Constructor-Stelle fail-closed. Die PR-Checks [Native 47319822956](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47319822956), [Kubernetes 47319823089](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47319823089) und [Source/Privacy 47319822975](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47319822975) sowie die Post-Merge-Checks [Native 47320325392](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47320325392), [Kubernetes 47320325428](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47320325428) und [Source/Privacy 47320325390](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47320325390) bestanden.

Diese Härtung ist nach dem RC-Freeze erfolgt und schließt kein Production-Gate. Der unveränderte RC-Kandidat bleibt db27ffd4, v0.2.0-rc.1 ist nicht vorhanden, Countdown 64/100, productionReady=false, No-Go. HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.

## Tracker nach Merge #661 auf aktuellem Main (2026-12-04)

Der Tracker- und Dokumentations-PR [#661](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/661) wurde als [db27ffd4](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/db27ffd49965aea952e13826e0899960b4a5898a) in `main` übernommen. Die PR-Checks [Native 47295705407](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47295705407), [Kubernetes 47295705245](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47295705245) und [Source/Privacy 47295705222](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47295705222) bestanden; die privilegierten Live-Jobs wurden planmäßig übersprungen.

Der aktuelle Kandidat ist `db27ffd4`, Countdown **64/100**, `productionReady=false`, No-Go. Erst ein autorisierter `v0.2.0-rc.1`-Tag auf diesem unveränderten Main-Commit kann die offenen RC-/Supply-Chain- und Live-Gates prüfen.

## RC-Live-Gates an unveränderliches Paket gebunden (2026-12-04)

PR [#660](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/660) ist als Main [bc37712d](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/bc37712d9f1b75719f9157337ddb22c84e96728f) gemergt. Die reale VM-, Upgrade/Rollback- und Load/Soak-Prüfung akzeptiert bei einem positiven `v0.2.0-rc.N`-Tag jetzt ausschließlich das im selben Tag-Lauf gebaute `native-rc-package`; Tag, Debian-Version, BUILD-INFO und erwartete Runtime-Version werden an den jeweiligen Harness gebunden. Das verhindert, dass ein altes `dev4`-Paket als RC-Evidence erscheint.

Die PR-Checks [Native/runtime 47294032349](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47294032349), [Kubernetes 47294032153](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47294032153) und [Source/Privacy 47294032218](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47294032218) sind erfolgreich. Privilegierte Runner wurden auf dem PR-Push planmäßig nicht gestartet; deshalb bleibt Countdown **64/100**, `productionReady=false` und No-Go. Der nächste echte Nachweis ist weiterhin ein autorisierter `v0.2.0-rc.1`-Tag auf dem aktuellen Main-Stand `bc37712d`; kein weiterer Tag-Versuch aus dieser Umgebung.

## RC-Tag-Berechtigung fehlt — Pipeline bereit, Signierung wartet auf autorisierten Tag (2026-12-04)

Der damalige Main-Stand [9659f0c9](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/9659f0c92a490b6205738ab989dd4b8029c40d6d) war nach dem Tracker-Merge geprüft; [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47232465938), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47232465978) und [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47232465992) waren erfolgreich. Der aktuelle Main-Stand ist nach PR #660 `bc37712d`.

Die taggebundene Pipeline ist funktionsbereit, aber die verfügbare Schreibverbindung konnte den geplanten Tag `v0.2.0-rc.1` nicht erstellen, weil für den GitHub-Push keine Anmeldedaten verfügbar sind. Der Blocker wurde einmalig dokumentiert; kein Tag und kein Ersatz-Branch wurden erzeugt. Ohne diesen exakten Tag-Lauf bleiben Gates 11–30 und 88–90 sowie 91–100 offen. Countdown **64/100**, `productionReady=false`, No-Go.

## Native RC: taggebundene Build-, SBOM- und Attestierungspipeline bereit (2026-12-03)

PR [#657](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/657) ist als Main [04f962e8](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/04f962e88db596d07c0f356bd6c439a8967f81ad) gemergt. Der neue, ausschließlich durch `v0.2.0-rc.N` auslösbare Workflow bindet Tag und Commit, prüft zwei reproduzierbare Paket-Builds, erzeugt SPDX-SBOM und Release-Manifest, erstellt GitHub-OIDC-Attestierungen und verifiziert sie fail-closed gegen den exakten Source-Commit, die Tag-Ref und den Signer-Workflow. PR- und Main-Checks sind erfolgreich ([PR-Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47214268592), [Main-Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47214876080), [Main-Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47214875780), [Main-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47214879298)).

Der geplante `v0.2.0-rc.1` wurde noch nicht erstellt. Deshalb bleiben RC-spezifische Security-/Dependency-Evidence, SBOM, Signierung/Provenienz und alle Konsolidierungs-/Freigabegates offen; Countdown **64/100**, `productionReady=false`, Entscheidung `no-go`. Der nächste Tag muss exakt auf dem unveränderten aktuellen Main-Commit `bc37712d` liegen. Erst ein vollständig erfolgreicher Tag-Lauf darf die Punkte 11–30 und 88–90 anhand seiner tatsächlichen Evidence bewerten; Veröffentlichung und Maintainer-Go/No-Go bleiben separat.

## Native-RC-Identität: Tag-/Commit-Bindung fail-closed (2026-12-01)

PR [#649](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/649) ist als Main [9e4c9503](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/9e4c95035c314df086817645c7cec4a79d4876d9) gemergt. Der neue Preflight-Contract akzeptiert nur explizite RC-Tags im Muster `vX.Y.Z-rc.N`, die exakt auf `refs/tags/<tag>` zeigen, `immutable=true` markieren und denselben Source-Commit wie das Release-Manifest verwenden. Mutable/experimentelle Tags und Manifest-Commit-Abweichungen werden getestet und blockiert.

Die automatischen Main-Checks [46698599467](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46698599467), [46698599145](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46698599145) und [46698599513](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46698599513) sind erfolgreich. Dies ist keine Live-Qualifikation und schließt keine Signatur-, Provenienz- oder Maintainer-Gates. Countdown **64/100**, `productionReady=false`.

## Supply-Chain-Evidence: beide Rebuild-Digests gebunden (2026-12-01)

PR [#646](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/646) ist in Main [06e0cabb](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/06e0cabb4829cf993cc79a547085293b9a1b8dbc) gemergt. Die native CI dokumentiert nun beide deterministischen Paket-Builds; der Contract bindet `firstSha256` und `secondSha256` aneinander, an `packageSha256` und an den Source-Commit. Ein Regressionstest beweist, dass ein abweichender zweiter Digest fail-closed blockiert.

Post-Merge-[Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46688921291), [Real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46688921291/job/142790570615), [Vertragslauf](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46688922559) und [Source-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46688921367) sind erfolgreich. Diese Härtung ist Preflight-only: Sie erzeugt weder einen unveränderlichen RC noch Signaturen, Provenienz oder qualifizierte Production-Evidence. Countdown **64/100**, `productionReady=false`; Gates 88–90 und 91–100 bleiben offen.

## Native Single-Host Roadmap-Handoff — Dashboard/CLI nach Restore bestanden (2026-11-29)

Der einmalige [Marker-PR #575](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/575) führte den Lauf [46213713374](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46213713374) auf dem unveränderten Kandidaten [0901cbefef9d2450e97360a8d85894ad0375cb27](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/0901cbefef9d2450e97360a8d85894ad0375cb27) bestand auf Ubuntu 24.04.5 LTS amd64 bis `stage=complete`. Der Lauf installierte das Paket, startete Docker/etcd/mTLS, führte einen Datenverlust-Restore auf eine neue Cluster-Identität aus, prüfte den pausierten Zustand, Resume/Readiness und zwei bereite Allocations. Der neu gestartete Dashboard-Prozess wurde frisch authentifiziert; [`dashboard-state-after-restore.json`](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46213713374/artifacts/15291006702) zeigt die Ziel-Cluster-ID `da3b3468573c507b51da4c2c92e4316d`, Workload `demo` und beide Allocations mit `phase=ready`.

Das Evidence-Artefakt [15291006702](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46213713374/artifacts/15291006702) hat Digest `sha256:0e5d77d4749b4e6db10b392b2e6b054878212c34bf0dd3b892c8d76b6699c006`; Paketdigest `1bdad2a9db09373f22b0b51567e3d1f08d72ef90b5189ec5791565ab817463c3`, Backupdigest `2758f8657f63c71b0cd3b57cc78c7929dcfc173ce3194d74b15393e94bf8d114`. Der zugehörige [Real-VM-Job 141193449957](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46213713374/job/141193449957), [Test-Job 141192898168](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46213713374/job/141192898168) und [Real-etcd-Job 141192898005](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46213713374/job/141192898005) waren erfolgreich; Real-PITR blieb planmäßig übersprungen.

Damit ist im Countdown ausschließlich Punkt 69 (Dashboard-/CLI-Nachweis nach Restore) geschlossen: **46/100**. Das Restore-Runbook, Upgrade/Rollback, Load/Soak, SBOM, Signierung/Provenienz, Maintainer-Prüfung und Go-/No-Go bleiben offen; `productionReady=false`, Entscheidung `no-go`. HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfad.

## Native Single-Host Roadmap-Handoff — Dashboard-503 nach Restore (2026-11-29)

Der markierte Lauf [46212202229](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46212202229) auf dem Kandidaten [214b2f60cdcd4ff2361711706c560039ff9cdca0](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/214b2f60cdcd4ff2361711706c560039ff9cdca0) erreichte auf Ubuntu 24.04.5 amd64 den echten Restore auf neuer Cluster-Identität, den pausierten Zustand, Resume/Readiness und zwei bereite Allocations. Danach antwortete die Dashboard-State-Anfrage mit dem vor dem Identitätswechsel gestarteten Prozess mit HTTP 503; `dashboard-state-after-restore.json` blieb leer und der Job [141188728337](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46212202229/job/141188728337) ist deshalb fehlgeschlagen.

Das Evidence-Artefakt [15289279789](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46212202229/artifacts/15289279789) hat Digest `sha256:162e9439862cd4607e5c87b9d2c435a4f4c40b551f7b5ccded0b29919d66a5c0`; Paketdigest `5207f5c8e6a3dc43b6dc3ec75849b9773878bb7628ec1de8cc12ce0753abb5a4`, Backupdigest `c9519eccf44c36eddc7380c895e2bd62f3b7fdbde191849f89da78122ecbe2c5`.

PR [#573](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/573) wurde als [e6d94a67c16936e428cc42088d5b3a2cfb3b92ce](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e6d94a67c16936e428cc42088d5b3a2cfb3b92ce) gemergt. Der Harness beendet den alten Dashboard-Prozess nach dem Restore, startet ihn auf einem neuen Port neu und authentifiziert eine frische lokale Session. Nur ein neuer unveränderter Live-Lauf kann Punkt 69 schließen. Countdown bleibt **45/100**, `productionReady=false`, Go/No-Go `no-go`; HA/Multi-Host und Kubernetes-Production bleiben zurückgestellt.

## Native Single-Host Handoff — Dashboard-State nach Restore (2026-11-29)

PR [#571](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/571) wurde als [5dac5d22f656a1385ebe08375834f860a6e11cb2](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/5dac5d22f656a1385ebe08375834f860a6e11cb2) gemergt. Der Harness prüft jetzt nach dem erfolgreichen Restore/Resume zusätzlich den authentifizierten lokalen Dashboard-State: neue Ziel-Cluster-ID, bereites `demo`-Workload und zwei bereite Allocations; `dashboard-state-after-restore.json` wird über die nicht-geheime Allowlist veröffentlicht.

Diese Änderung ist automatisiert verifiziert, aber noch nicht live qualifiziert. Der nächste einzelne Marker-Lauf muss auf dem daraus gebauten Kandidaten vollständig durchlaufen, bevor Punkt 69 geschlossen wird. `productionReady=false`, Countdown bleibt **45/100**, Produktionsentscheidung bleibt `no-go`; HA/Multi-Host und Kubernetes-Production bleiben zurückgestellt.

## Native Single-Host Roadmap-Handoff — Restore vollständig bestanden (2026-11-29)

Der einmalige Marker-PR [#569](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/569) wurde als [ea5378ed4d5ad6a73fd85e0cc6152174d83bb7f6](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/ea5378ed4d5ad6a73fd85e0cc6152174d83bb7f6) gemergt und startete [Run 46210299853](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46210299853) auf dem vorhandenen Ubuntu-24.04-Runner. Der [Real-VM-Job 141182844439](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46210299853/job/141182844439) meldet `stage=complete`, `exitCode=0`, Ubuntu 24.04.5 LTS amd64 und identische Source-/Checkout-Commits `ea5378ed4d5ad6a73fd85e0cc6152174d83bb7f6`.

Die Evidence [15290021220](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46210299853/artifacts/15290021220) hat Digest `sha256:f2cc80a5914e3b8bf074eafa139609d65e130b2232d5e364c2053056c929a204`; der Debian-Paketdigest ist `7c4c33719e2ac93e621345073e91c8980320b33a03a5c12874cba3cfa92ffa4e`, der verschlüsselte Backupdigest `4df54e951866a7f97ca2f9b2f396babd86657bdd48d723aca3ffe7da242bb43c`. Die Artefakte enthalten `restore-new-identity.json`, `restore-status-paused.json`, `restore-status-after-resume.json`, zwei bereite Allocations, Pause/Resume/Delete- und Doctor-Nachweise. Damit sind im konservativen Countdown nur die Punkte **64–68** zusätzlich geschlossen; Countdown **45/100**.

Weiter offen: Dashboard-/CLI-Nachweis nach dem Restore, Restore-Runbook, Punkte 57–58 und 69–70 sowie Upgrade/Rollback, Load/Soak, SBOM, signierte Artefakte/Provenienz, Nutzerfeedback, Maintainer-Prüfung und Go-/No-Go. `productionReady=false`, Produktionsentscheidung bleibt `no-go`; HA/Multi-Host und Kubernetes-Production bleiben zurückgestellt.

## Nächster Native-Single-Host-Handoff — optionales paused-Feld (2026-11-29)

PR [#567](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/567) wurde als [338abaf23b05e7e6e949752c3207c6c5091a24db](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/338abaf23b05e7e6e949752c3207c6c5091a24db) in `main` übernommen. Der Fix behandelt die im echten Restore-Lauf ausgelöste falsche Harness-Annahme, dass ein nicht pausiertes Workload-Objekt zwingend das optionale Feld `paused: false` enthalten muss.

Der sechste markierte Ubuntu-Lauf [46208743998](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46208743998) auf [Real-VM-Job 141177951274](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46208743998/job/141177951274) lief auf dem unveränderten Main-Commit [18d9a769](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/18d9a7691e130a02d965426660b2eba0e0f0782a) bis in den echten Datenverlust-/Restore-Pfad: neue Cluster-Identität, pausierter Restore, Resume und zwei bereite Allocations wurden beobachtet. Das Evidence-Artefakt [15287954884](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46208743998/artifacts/15287954884) hat Digest `sha256:0b2362cd7565b360254fcc4f7b636dd7b3a0eb79086ec5d5860fac185faacf2f`; Paketdigest `b92cf2e61cb193d50e9b0f35f592211a4468f0906148f56bb270287988780ad4`, Backupdigest `1202c456801530b6cff99df1f3f87f692a203a6fc2274cc5eedf98d5454d57e5`.

Der Lauf ist dennoch **fehlgeschlagen**: Die nachgelagerte Identitätsprüfung griff auf `workload["paused"]` zu, obwohl die API das Feld bei `false` auslassen darf (`KeyError: 'paused'`). Deshalb wurden `restore-new-identity.json` und der vollständige nachgelagerte Cleanup nicht erzeugt. Die partielle Restore-/Resume-Evidenz schließt kein vollständiges Production-Gate. Ein neuer unveränderter Kandidat aus PR #567 muss den gesamten Pfad wiederholen. `productionReady=false`, Countdown bleibt konservativ **40/100**, Produktionsentscheidung bleibt **no-go**; HA/Multi-Host und Kubernetes-Production bleiben zurückgestellt.

## 2026-11-29 — Restore-Harnessfehler nach erfolgreicher Worker-Readiness (Main 86ae14ee)

Der fünfte echte Ubuntu-24.04-Lauf [46207672508](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46207672508) bestätigte nach dem kontrollierten Datenverlust einen aktiven etcd-Leader, laufendes Control und einen authentifizierten, bereiten lokalen Worker. Die Zielinitialisierung erzeugte bereits eine neue Cluster-ID und den leeren Zielzustand. Danach stoppte die E2E-Prüfung jedoch vor dem eigentlichen Restore mit `KeyError: 'secrets'`: Eine leere Secretsammlung wird im Statusobjekt korrekt ausgelassen, die Prüfung griff fälschlich per Index darauf zu. Der [Real-vm-Job 141174436432](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46207672508/job/141174436432) ist daher korrekt fehlgeschlagen; kein positiver Restore-/Resume-Gate wurde geschlossen. [Artifact 15288845869](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46207672508/artifacts/15288845869) trägt Digest `sha256:caaa1885445bba704c065c6896425ce151c52e057c7bcf08fc20ab358cddc055`; Paketdigest: `sha256:ea2e9d31dc6daf748898e7b67fa4525fadbf6bb81fdce2ab24ca5a3200dcad10`; Backupdigest: `sha256:be70a9b6d3a0d026a89b5a2b3e3a0d49de5ba50c1f60a0b1b1d36f3adb2bc939`.

[PR #565](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/565) wurde als `86ae14eed5f587ae060d5c093286d7ea512541cd` gemergt. Die E2E-Prüfung verwendet nun `state.get("secrets", {})` und testet diese Regression; der Harness-Fix ist noch nicht live qualifiziert.

`productionReady=false`, Go-/No-Go bleibt `no-go`, HA/Multi-Host und Kubernetes-Production werden nicht behauptet; der Countdown bleibt **40/100**.

Nächster Handoff: den Dokumentationshandoff auf Main `86ae14ee` mit genau einem `[run-real-vm-e2e]`-Marker ausführen. Dieser unveränderte Kandidat muss erstmals die pausierte Restore-Evidenz, Resume/Readiness und die neue Cluster-Identität erzeugen.

## 2026-11-29 — Restore-Worker-Fehler als systemd 226/NAMESPACE konkretisiert (Main 9e02aa8d)

Der vierte echte Ubuntu-24.04-Lauf [46206142139](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46206142139) erreichte nach dem kontrollierten Datenverlust einen aktiven etcd-Leader und einen laufenden `werftkern-control.service`. Der Restore scheiterte danach reproduzierbar an `NODE_NOT_READY`: `werftkern-agent.service` beendete sich mit `226/NAMESPACE`, weil `/var/lib/werftkern/volumes` nach dem destruktiven State-Move fehlte, obwohl systemd diesen Pfad über `ReadWritePaths` benötigt. Der [Real-vm-Job 141169692466](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46206142139/job/141169692466) wurde daher korrekt als fehlgeschlagen gewertet. [Artifact 15288275856](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46206142139/artifacts/15288275856) trägt Digest `sha256:acd61f7a4b7699ece51de9224cce654bf85c054b194ba0abe42afbc8f605b838`; Paketdigest: `sha256:bbb8df7509d36f55c7ae8f3f2b68ab9e974151b9277eae2d1223848c360b9cbe`; Backupdigest: `sha256:21774d0f450062f0e12e957b72da3b895aa94a03cdd8ee7191a0b6bd3f35cc9a`.

[PR #563](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/563) wurde als `9e02aa8d8760f355abf75031a367beb99cd7aa15` gemergt. Der Setup-Fix rekonstruiert `<data>/volumes` mit privatem `0700`, weist Symlinks/Nicht-Verzeichnisse fail-closed zurück und enthält Regressionstests. Dieser Fix ist noch nicht live qualifiziert; der positive Restore-Gate bleibt offen.

`productionReady=false`, Go-/No-Go bleibt `no-go`, HA/Multi-Host und Kubernetes-Production werden nicht behauptet; der Countdown bleibt **40/100**.

Nächster Handoff: den Dokumentationshandoff auf Main `9e02aa8d` mit genau einem `[run-real-vm-e2e]`-Marker ausführen und den unveränderten Kandidaten erneut prüfen. Keine Fixture- oder Parser-Evidenz schließt das Gate.

## 2026-11-29 — Daten-Root live behoben; Restore scheitert jetzt an Worker-Readiness (Main 2e8051e6)

Der dritte echte Ubuntu-24.04-Lauf [46204678619](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46204678619) erreichte nach dem kontrollierten Datenverlust den frisch erzeugten etcd-Store erfolgreich: Der Dienst war aktiv, wählte einen Leader und der vorherige STORE_UNAVAILABLE-Fehler trat nicht mehr auf. Danach scheiterte der Befehl werft setup --name restored-e2e mit NODE_NOT_READY, bevor eine neue Cluster-Identität oder ein positiver Restore/Resume-Nachweis erstellt werden konnte. Der [Real-vm-Job 141165076825](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46204678619/job/141165076825) ist daher fehlgeschlagen; [Artifact 15287192603](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46204678619/artifacts/15287192603) trägt Digest sha256:a3d1b423b6b36d0a33b56c0935ea3c53a0a77783b4433ec2af918ed1052be847. Paketdigest: sha256:e61d43b87de935c19052cb88e4fbe56dc8dbfb53a589e9f2f8b708a47ea0ba0c; Backupdigest dieses Laufes: sha256:99d241378158ef68ad42a9ff7246720703363ac56c9508a46ce04a73f8dbe65d.

[PR #559](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/559) ist damit teilweise live bestätigt: Die Daten-Root-Erzeugung ist traversierbar und etcd startet. Der Worker-Readiness-Fehler ist ein eigenständiger offener Blocker. [PR #561](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/561), gemergt als 76116d6b5c859b9cd34ddad6050676fc38ead342, erweitert den nächsten echten Lauf um redigierte Agent-/Control-/Docker-Diagnosen. Kein Restore-Gate wird künstlich geschlossen.

productionReady=false, Go/No-Go bleibt no-go, HA/Multi-Host und Kubernetes-Production werden nicht behauptet; der Countdown bleibt **40/100**.

Nächster Handoff: den einmaligen [run-real-vm-e2e]-Marker auf dem aktualisierten Kandidaten mergen und die Worker-Readiness-Ursache anhand des neuen Evidence-Artefakts beheben oder verifizieren.

## 2026-11-29 — Zweiter positiver Restore-Lauf scheitert am Daten-Root; Runtime-Fix queued (Main 43dd0044)

Der zweite echte Ubuntu-24.04-Lauf [46203233307](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46203233307) erreichte erneut den kontrollierten Datenverlust, bestand aber den positiven Restore nicht. Nach dem Verschieben von `/var/lib/werftkern` erzeugte die Zielinitialisierung den fehlenden Elternpfad durch `MkdirAll(..., 0700)`; der `wk-runtime`-Dienst konnte deshalb den neuen etcd-Datenpfad nicht traversieren. Die Diagnose blieb als [actual-ubuntu-vm-evidence, Artifact 15286577208](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46203233307/artifacts/15286577208) mit Digest `sha256:dacd041d279daa3ad574fabcd8beb250910e58340e4df16d22a62ce02d196aab` erhalten. Der [Real-vm-Job 141160510894](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46203233307/job/141160510894) ist fehlgeschlagen; Paketdigest dieses Versuchs: `sha256:7d0878ae9a5042b4aa396a5b3ca6dafd55e5525594ac1976a2d76b80935ed3f1`; Backupdigest: `sha256:d86791629c963a9c817034a6734b4dff7869b65eeb15e2d4712642d37e82923c`.

[PR #559](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/559) wurde als `43dd0044498ab65320df4352f491a163961fbb78` übernommen. Der Runtime-Fix stellt den Daten-Root vor den etcd/control-Kindverzeichnissen mit traversierbarem `0755` und root:root her und weist Symlinks/Nicht-Verzeichnisse fail-closed ab. Die Regressionstests sowie Test-, Real-etcd-, Vertrags- und Source-Prüfungen waren grün; der Live-Nachweis dieses Fixes steht noch aus.

Dies ist die zweite echte Restore-Blockade nach dem vorherigen Listener-Fix in [PR #557](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/557). Kein Restore-Gate wird künstlich geschlossen. `productionReady=false`, Go/No-Go bleibt `no-go`, HA/Multi-Host und Kubernetes-Production werden nicht behauptet; der Countdown bleibt **40/100**.

Nächster Handoff: den einmaligen `[run-real-vm-e2e]`-Marker auf dem unveränderten Post-Fix-Kandidaten mergen und das Ergebnis mit neuer Paket-/Artifact-Bindung dokumentieren.

## 2026-11-29 — Positiver Restore-Lauf am etcd-Restart-Grenzpunkt fehlgeschlagen; Post-Fix-Lauf queued (Main 3517f0ac)

Der markierte Live-Lauf [46201693233](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46201693233) auf dem unveränderten Kandidaten [1f6006c74d623edcf800722eb9dfea99403776b7](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/1f6006c74d623edcf800722eb9dfea99403776b7) bestand die vorherigen Installations-, Runtime-, Restart-, Dashboard-, Prozess-Recovery- und Backup-Stufen. Beim anschließenden kontrollierten Datenverlust schlug jedoch `werft setup --name restored-e2e` für die neue Zielidentität mit `STORE_UNAVAILABLE` fehl, nachdem Quellservices, alte Container sowie `/etc/werftkern` und `/var/lib/werftkern` entfernt worden waren. Der [Real-vm-Job 141155777350](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46201693233/job/141155777350) wurde deshalb korrekt als fehlgeschlagen gewertet; [Artifact 15286665399](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46201693233/artifacts/15286665399) trägt Digest `sha256:f07bf1b7520f3c52cee0d32914900bcc9875a152580cd79398c4b4dc0e2afcf6`. Paketdigest dieses Versuchs: `sha256:971097a4395135ce223223769ef93caaeb1f457ad7794d70b697dd06e2c709a9`; der veröffentlichte Backupdigest lautet `sha256:d86791629c963a9c817034a6734b4dff7869b65eeb15e2d4712642d37e82923c`.

[PR #557](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/557) wurde als `3517f0ac1db877a43eec4a0e2e2f6548cd41121f` übernommen. Der Fix stoppt und verifiziert den etcd-Listener nach dem Dienststopp, beseitigt stale Listener-Prozesse und legt bei erneutem Setup-Fehler ein redigiertes Diagnoseartefakt ab. Ein neuer `[run-real-vm-e2e]`-Marker wird jetzt vorbereitet; sein Ergebnis ist offen. Der Fehler schließt kein Production-Gate.

`productionReady=false`, Go/No-Go bleibt `no-go`, HA/Multi-Host und Kubernetes-Production werden nicht behauptet. Der Countdown bleibt konservativ **40/100**.

Nächster Handoff: den einmaligen Post-Fix-Lauf auf frischem Ubuntu abwarten; bei Erfolg Restore-Evidenz binden, bei Fehlern das redigierte Diagnoseartefakt auswerten.

## 2026-11-29 — Positiver Restore-Lauf für neue Cluster-Identität queued (Main b7a26651)

[PR #555](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/555) ist als `b7a2665178f3d422e8357143676af8dd3e4084a8` in Main übernommen. Die reale Ubuntu-Qualifikation des unveränderten Kandidaten führt jetzt erstmals einen kontrollierten Datenverlust durch: Services, alte Container sowie `/etc/werftkern` und `/var/lib/werftkern` werden auf dem ausschließlich ephemeren Runner entfernt, danach wird eine neue lokale Cluster-Identität angelegt und der verschlüsselte logische Backup-Datensatz in den pausierten Zielzustand eingespielt.

Der anschließende Marker-Merge startet den vorhandenen Ubuntu-24.04-Runner mit `[run-real-vm-e2e]`; live bestanden ist dieser neue Lauf zum Zeitpunkt dieses Eintrags noch nicht. Die erwartete Evidenz bleibt nicht geheim: nur Quell-/Ziel-Cluster-ID, pausierter Restore-Status, bereiter Status nach Resume und ein Identitätsmanifest werden veröffentlicht; Backup und Schlüssel verbleiben privat.

`productionReady=false`, Go/No-Go bleibt `no-go`, HA/Multi-Host und Kubernetes-Production werden nicht behauptet. Der Countdown bleibt bis zum tatsächlichen Live-Nachweis **40/100**.

Nächster Handoff: den exakten Marker-Lauf abwarten, bei Erfolg Tracker und Issue #16 mit den Digest-gebundenen Restore-Nachweisen synchronisieren; bei Fehlern den konkreten Live-Blocker beheben.

## 2026-11-28 — Dashboard, Prozess-Recovery und Backup-Digest live bestanden (Main 0e9df26f)

[PR #553](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/553) wurde mit dem einmaligen `[run-real-vm-e2e]`-Marker in Main übernommen. Der unveränderte Kandidat `0e9df26fcb96d16bb35519762cae461b8142ab62` lief auf einem frischen Ubuntu 24.04.5 amd64-Runner.

- [Workflow 46199046786](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46199046786), [Real-vm-Job 141147599319](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46199046786/job/141147599319): bestanden.
- [Live-Evidenzartefakt](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46199046786/artifacts/15285226133), Digest `sha256:ec47331ff7640689699fdc117b53171cbb1cf321fc16302226f8fef0f15b7a00`.
- Paket-Digest: `sha256:f534c94e57772994652a0c92587bb2c7ba408d090ca946b11c2b07213f62fc57`.
- Verschlüsselter Backup-Digest: `sha256:74a51a1c892fb4f5cf0ff1bfc6d2d70124b97c2e8031e06e1debc515f3415df6`; nur der Digest, nicht Backup oder Schlüssel, wurde veröffentlicht.
- Zusätzlich zu den vorherigen Installations-/Runtime-Stufen wurden Dashboard-Login und State-Anzeige, negative Authorization-/Host-Prüfung sowie Prozessfehler-Recovery mit Container-Ersatz live geprüft.

Der Build ist weiterhin ausdrücklich **unsigned/unqualified**. Positiver Restore nach Datenverlust auf neuer Cluster-Identität, Upgrade/Rollback, Load/Soak, SBOM, Signierung/Provenienz, Maintainer-Feedback und Go/No-Go bleiben offen. `productionReady=false`, Entscheidung `no-go`, Countdown **40/100**. HA/Multi-Host und Kubernetes-Production werden nicht behauptet.

Nächster Handoff: positiver Restore auf neuer Cluster-Identität, danach Upgrade/Rollback und begrenzter Load-/Soak-Test auf demselben Kandidaten.

## 2026-11-28 — Echter Ubuntu-24.04-Single-Host-Lauf bestanden: Installations- und Runtime-Stufen (Main 0c476715554ebcd9056b2c25ac8ec749da8a455c)

Der explizit markierte Main-Merge von [PR #551](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/551) startete [Workflow 46196419946](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46196419946) mit dem unveränderten Kandidatenpfad auf einem frischen Ubuntu 24.04.5 amd64-Runner. Der [Real-vm-Job 141139106381](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46196419946/job/141139106381) bestand vollständig; die maschinenlesbare Evidenz ist als [actual-ubuntu-vm-evidence](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46196419946/artifacts/15283642854) mit Digest `sha256:c5370a01c9fe5d570ab77de1494dfbe69ec564ae49483c02dcac088ab7e76ab7` hinterlegt.

Live nachgewiesen wurden: Ubuntu-Voraussetzungen, Debian-Installation, Docker Engine, etcd-Installation/Neustart, mTLS-Bootstrap, Controller und lokaler Worker, CLI-Verbindung, echter Docker-Workload, Container-Sicherheitsdefaults, Dienst-/Docker-/etcd-Neustarts mit Recovery und Zustandskontinuität, Secret-Mount, verschlüsseltes Backup mit Inhaltsprüfung, fail-closed Same-Cluster-Restore sowie Cleanup. Die automatisierten Test-, Real-etcd-, Vertrags- und Source/Privacy-Prüfungen waren ebenfalls erfolgreich ([Test 141138514925](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46196419946/job/141138514925), [Real-etcd 141138514737](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46196419946/job/141138514737), [Contracts 141138515773](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46196420218/job/141138515773), [Publication audit 141138514555](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46196419921/job/141138514555)).

Dies ist echte Live-Evidenz, aber noch kein Production-Release: Dashboard-UI-Prüfung, Prozessfehler-Simulation, Backup-Digest, positiver Datenverlust-/Restore-Lauf, Upgrade/Rollback, Load/Soak, signierte Artefakte/Provenienz, Maintainer-Prüfung und Go-/No-Go fehlen. Der Build ist ausdrücklich unsigned/unqualified. `productionReady=false`, Go-/No-Go bleibt `no-go`. Der konservative Countdown steigt von 9 auf **36/100**: 27 zusätzliche Punkte sind durch die oben verlinkte Live-Evidenz belegt; alle übrigen Punkte bleiben offen. HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.

Nächster Handoff: auf demselben unveränderten Commit den positiven lokalen Backup/Restore-Lauf mit Digest-Bindung und danach Upgrade/Rollback vorbereiten; anschließend Load/Soak und signierte unveränderliche Artefakte/Provenienz.

## 2026-11-28 — Verifier-Antworten am Upgrade-Grenzpunkt fail-closed (PR #536)

[PR #536](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/536) wurde als [8e4d505d0aea1af59e7375666aa6a43b5cd1154a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/8e4d505d0aea1af59e7375666aa6a43b5cd1154a) in `main` übernommen. Der Python-Upgrade-Orchestrator validiert signaturverifizierte Release-Metadaten jetzt vor jeder weiteren Upgrade-/Recovery-Orchestrierung. Malformedes JSON, falsche Typen, ungültige Versionen/Quellen, SHA-256, Architektur oder State-Schema werden mit `RELEASE_VERIFICATION_INVALID` fail-closed abgewiesen.

Die automatisierten Native-, Real-etcd-, Kubernetes- und Source/Privacy-Prüfungen bestanden; Real-vm und Real-PITR wurden übersprungen. Kein Live-Single-Host-Gate ist geschlossen. `productionReady=false`, Go-/No-Go `no-go`, Countdown **9/100**. Der nächste Schritt bleibt die Qualifikation eines unveränderlichen Kandidaten aus diesem Main-Commit auf Ubuntu 24.04.

## 2026-11-28 — Worker-Identität vor Upgrade fail-closed validieren (PR #533)

[PR #533](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/533) wurde als [9df90eb01eb8e41c444d342ceec4331f0fdd0a70](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/9df90eb01eb8e41c444d342ceec4331f0fdd0a70) in `main` übernommen. Vor der Native-Worker-Installation validiert `worker_upgrade.py` jetzt die lokale `agent.json`-Identität vollständig: Cluster-/Node-Bindung, hexadezimale Instance-ID und kanonische private/Loopback-IPv4-Adresse. Trunkierte oder manipulierte Identitäten werden mit `WORKER_CONFIG_INVALID` abgewiesen, bevor Paketverifikation, Docker, systemd oder dpkg erreicht werden.

Die gezielten Regressionen stellen sicher, dass bei fehlender Instance-ID oder öffentlicher Worker-Adresse kein externer Befehl ausgeführt wird. Vier Worker-Upgrade-Tests und 112 Operations-Tests bestanden lokal; Native/runtime, Real-etcd, Kubernetes-Verträge und Source/Privacy waren in GitHub erfolgreich. Real-vm und Real-PITR wurden übersprungen. Das ist ein Runtime-/Security-Handoff, kein Live-Production-Gate; `productionReady=false`, No-Go und Countdown **9/100** bleiben bestehen. Für die nächste Produktionsphase muss ein neuer unveränderlicher Kandidat aus `9df90eb01eb8e41c444d342ceec4331f0fdd0a70` gebaut und auf Ubuntu 24.04 mit `run_real_vm_e2e=true` qualifiziert werden.

## 2026-11-28 — Recovery-Journale gegen malformed Targets fail-closed (PR #530)

[PR #530](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/530) wurde als [e13c33ccaa5c12983f481ef2e1a5993266fa4fc0](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e13c33ccaa5c12983f481ef2e1a5993266fa4fc0) in `main` übernommen. Recovery- und Finish-Journale validieren Operation-ID sowie `target`/`recoveryTarget` jetzt vor externer Verifikation und Zustandsmutation. Fehlende oder beschädigte Target-Metadaten werden mit `RECOVERY_TARGET_INVALID` fail-closed abgewiesen, statt in einen ungeordneten `KeyError`-/Type-Abbruch zu laufen.

Lokal bestanden 11 Upgrade-Tests, 110 Operations-Tests, Compile- und Diff-Prüfungen sowie Source-/Privacy-, Tracker- und Scope-Checks. Die finalen GitHub-Prüfungen für den PR-Head [3c9796560f5dfb7040c8ad7c8300ad22609c8569](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/3c9796560f5dfb7040c8ad7c8300ad22609c8569) bestanden: Native [Run 46156688946](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46156688946) mit [Test 141014790338](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46156688946/job/141014790338) und [Real-etcd 141014790656](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46156688946/job/141014790656), Kubernetes [Run 46156688984](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46156688984) sowie Source/Privacy [Run 46156688952](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46156688952). Real-vm [Job 141015408938](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46156688946/job/141015408938) und real-PITR [Job 141015409167](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46156688946/job/141015409167) wurden übersprungen. Diese automatisierte Evidenz schließt kein Live-Single-Host-Production-Gate; the production decision remains no-go.

`productionReady=false`, Go-/No-Go bleibt `no-go`, Countdown **9/100**. Der nächste Handoff ist ein unveränderlicher Kandidat aus diesem Main-Stand mit anschließender autorisierter Ubuntu-24.04-Qualifikation auf exakt demselben Commit.

## 2026-11-28 — Upgrade-Recovery an Controller-Identität gebunden (PR #526)

[PR #526](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/526) wurde als [5ff7903fba44c95e64fd1a943873138d8a353e1e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/5ff7903fba44c95e64fd1a943873138d8a353e1e) gemergt. Der Recovery-Pfad akzeptiert ein unterbrochenes Host-Update-Journal nur noch, wenn dessen Cluster-ID exakt zur privaten lokalen Controller-Konfiguration `/etc/werftkern/admin.json` passt. Ungültige, fehlende oder fremde Identitäten werden vor externer Verifikation und Host-Mutation fail-closed abgewiesen.

Die finalen Checks für den unveränderten PR-Head [044abdec92153fa25cdc4b7e7e320248f5856d2](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/044abdec92153fa25cdc4b7e7e320248f5856d2) bestanden: Native [Run 46152080057](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46152080057) mit [Test 141000686509](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46152080057/job/141000686509) und [Real-etcd 141000686326](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46152080057/job/141000686326), Kubernetes [Run 46152080100](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46152080100) sowie Source/Privacy [Run 46152080068](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46152080068). Real-vm und real-PITR wurden übersprungen; the production decision remains no-go.

`productionReady=false`, Countdown **9/100**. Die Änderung verbessert Upgrade-/Recovery-Sicherheit, ersetzt aber keine Live-Qualifikation auf einem unveränderlichen Kandidaten.

## 2026-11-28 — Native-Mutationsgrenze zentralisiert (PR #524)

[PR #524](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/524) wurde als [948381049e3a8c781eb841d678fb012a7954b70e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/948381049e3a8c781eb841d678fb012a7954b70e) in `main` übernommen. Alle mutierenden Native-Control-API-Pfade validieren den resultierenden Zustand jetzt an einer gemeinsamen Grenze gegen das Single-Host-Profil; Heartbeat, Reconcile, Maintenance, Gateway-, Secret- und Volume-Mutationen können die Node-/Workload-Grenzen nicht mehr umgehen. Ein API-Regressionstest deckt den zuvor möglichen Bypass ab.

Die finalen GitHub-Prüfungen für den PR-Head bestanden: Native [Run 46145627998](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46145627998) mit [Test 140980936015](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46145627998/job/140980936015) und [Real-etcd 140980936215](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46145627998/job/140980936215), Kubernetes [Run 46145628010](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46145628010) sowie Source/Privacy [Run 46145628001](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46145628001). Real-vm [Job 140981600059](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46145627998/job/140981600059) und real-PITR [Job 140981600105](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46145627998/job/140981600105) wurden übersprungen. Diese automatisierte Evidenz schließt kein Live-Single-Host-Production-Gate.

`productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**. Der nächste Handoff ist ein unveränderlicher Kandidat aus dem aktuellen Main-Stand mit anschließender autorisierter Ubuntu-24.04-Qualifikation auf exakt demselben Commit; der veraltete `v0.2.0-dev.4-test.17`-Kandidat bleibt unqualifiziert.

## 2026-11-28 — Persistierte Events gegen Unicode-Steuerzeichen härten ([PR #518](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/518))

- **Architecture/Runtime/Security:** `Event.Validate` verwendet die zentrale `model.ValidReason`-Prüfung und weist damit sämtliche Unicode-Control-Characters in persistierten Event-Aktionen und -Zielen zurück. Das schließt ANSI-ESC- und U+0085-Injection vor operator-sichtbarer Ausgabe.
- **QA/SDET:** Native/runtime [Run 46142366611](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46142366611) bestand mit [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46142366611/job/140970916553) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46142366611/job/140970916301); Kubernetes [Run 46142366641](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46142366641) und Source/Privacy [Run 46142366642](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46142366642) bestanden. `real-vm` und `real-PITR` wurden übersprungen.
- **Release:** PR #518 [wurde als 96e0a901c4eab232bc15ba97278e8800f6af7ab9](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/96e0a901c4eab232bc15ba97278e8800f6af7ab9) gemergt. Kein Live-Single-Host-Gate ist geschlossen; `productionReady=false`, Go/No-Go `no-go`, Countdown **9/100**. Der aktuelle Main-Commit ersetzt nicht den alten Kandidaten `v0.2.0-dev.4-test.17`, dessen Paket-/Manifest-Digests veraltet, unsigniert und nicht unveränderlich bleiben.
- **Nächster Schritt:** Unveränderlichen Kandidaten aus dem aktuellen Main bauen und den autorisierten Ubuntu-24.04-Pfad mit `run_real_vm_e2e=true` auf genau diesem Kandidaten ausführen. HA/Multi-Host und Kubernetes-Production bleiben spätere Erweiterungspfade.

## 2026-11-28 — Heartbeat-/Persistenzgründe gegen Steuerzeichen härten (PR #515)

- **Architecture/Runtime/Security:** `model.ValidReason` zentralisiert die 100-Zeichen-/Control-Character-Grenze. Heartbeat-Reports sowie persistierte Workload-/Allocation-Reasons werden fail-closed validiert, bevor sie operator-sichtbar werden.
- **QA/SDET:** Modell-, Persistenz- und Endpoint-Regressionstests decken NUL, ESC, TAB, Newline, Überlänge und unveränderten Allocation-Zustand nach einer abgewiesenen Meldung ab. [PR #515](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/515) wurde als [ca2c8ca8230826708f76de4e0b6f634b2ed81f7a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/ca2c8ca8230826708f76de4e0b6f634b2ed81f7a) gemergt; Native/runtime, real-etcd, Kubernetes-Verträge und Source/Privacy bestanden.
- **Release:** Real-vm und real-PITR wurden in [Run 46137477003](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46137477003) übersprungen. Kein Live-Single-Host-Gate ist geschlossen; `productionReady=false`, Go/No-Go `no-go`, Countdown **9/100**.
- **Nächster Handoff:** Unveränderlichen Kandidaten exakt aus diesem Main-Commit bauen und die Ubuntu-24.04-Single-Host-Qualifikation mit `run_real_vm_e2e=true` auf demselben Kandidaten ausführen. Der erste Release bleibt Native Single-Host; HA/Multi-Host und Kubernetes-Production bleiben spätere Erweiterungspfade.

## 2026-11-28 — Persistierte Node-Kapazitäten fail-closed begrenzen (PR #513)

- **Architecture/Runtime/Security:** Gemeinsame `MaxNodeCPUMilli`-/`MaxNodeMemoryMiB`-Grenzen gelten jetzt für Heartbeat-Admission und persistierte Node-Validierung. Negative oder oberhalb liegende CPU-/RAM-Werte werden vor Scheduler-Entscheidungen abgewiesen; 0/0-Registrierung bleibt zulässig.
- **QA/SDET:** Regressionstest für negative Werte, Überschreitungen und beide gültigen Grenzwerte ergänzt. [PR #513](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/513) wurde als [f1d8bb41e4cc389b2e3fef9d194685b359fa7a95](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/f1d8bb41e4cc389b2e3fef9d194685b359fa7a95) gemergt; Native/runtime, real-etcd, Kubernetes-Verträge und Source/Privacy bestanden.
- **Release:** Real-vm und real-PITR wurden in [Run 46132790805](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46132790805) übersprungen. Kein Live-Single-Host-Gate ist geschlossen; `productionReady=false`, Go/No-Go `no-go`, Countdown **9/100**.
- **Nächster Handoff:** Unveränderlichen Kandidaten exakt aus diesem Main-Commit bauen und die Ubuntu-24.04-Single-Host-Qualifikation mit `run_real_vm_e2e=true` auf demselben Kandidaten ausführen. Der erste Release bleibt Native Single-Host; HA/Multi-Host und Kubernetes-Production bleiben spätere Erweiterungspfade.

## 2026-11-28 — Strict-JSON-Migrationsgrenze härten (PR #511)

- **Runtime/Architecture/Security:** `prepareMigration` validiert die vollständigen Quellbytes vor der typisierten Dekodierung. Doppelte und case-foldierte JSON-Mitglieder werden fail-closed zurückgewiesen.
- **QA/SDET:** Regressionstest für doppelte `clusterId`-Mitglieder ergänzt; Native `test` und `real-etcd`, Kubernetes-Verträge sowie Source/Privacy bestanden.
- **Release:** PR #511 ist als [268dee48c1d02f6a9481194ae91ba18a81438a1e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/268dee48c1d02f6a9481194ae91ba18a81438a1e) gemergt. Real-VM und real-PITR wurden übersprungen; kein Live-Gate geschlossen. `productionReady=false`, Go/No-Go `no-go`.
- **Nächster Handoff:** unveränderlichen Kandidaten aus diesem Main-Commit bauen und die autorisierte Ubuntu-24.04-Single-Host-Qualifikation auf demselben Kandidaten ausführen. Der erste Release bleibt Native Single-Host; HA/Kubernetes-Production bleiben spätere Erweiterungspfade.

## 2026-11-28 – Strictes Schema-Migrations-Replay fail-closed (PR #509)

[PR #509](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/509) wurde als [a92ad2141b36c7699a49d37ebb8e358599e6c165](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/a92ad2141b36c7699a49d37ebb8e358599e6c165) gemergt. Der Offline-Schema-Migrations-Replay verwendet für bereits migrierte Zustände jetzt denselben Strict-JSON-Vertrag wie der Etcd-Read-Pfad. Unbekannte oder eingeschleuste Persistenzfelder werden dadurch im Idempotenzpfad fail-closed zurückgewiesen, statt eine nicht mehr lesbare Persistenz als bereits erledigt zu bestätigen. Der Regressionstest injiziert ein unbekanntes Feld per Compare-and-Swap in das reale Etcd-Test-Setup und prüft zusätzlich, dass kein Migrations-Callback läuft.

Die finalen GitHub-Prüfungen bestanden: [Native/runtime](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46125251718) mit [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46125251718/job/140918313165) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46125251718/job/140918313281), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46125251703) sowie [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46125251681). [Real-vm](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46125251718/job/140918837810) und [real-PITR](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46125251718/job/140918837993) wurden übersprungen; dafür wird kein Live-Nachweis behauptet. Diese automatisierte Evidenz schließt kein Live-Single-Host-Production-Gate; `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**.

Der veröffentlichte Kandidat `v0.2.0-dev.4-test.17` bleibt veraltet, unsigniert und nicht unveränderlich. Der aktuelle Main-Code-Stand ist [a92ad2141b36c7699a49d37ebb8e358599e6c165](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/a92ad2141b36c7699a49d37ebb8e358599e6c165); die neuen automatisierten Nachweise dürfen nicht rückwirkend auf test.17 übertragen werden. Offen bleiben unveränderlicher RC und Paket-/Artefakt-Digests, frische Ubuntu-Installation, Docker-/etcd-Lifecycle mit Neustarts, positiver Backup/Restore, Upgrade/Rollback, Load/Soak, SBOM-/Vulnerability-Abschluss, Signierung/Provenienz sowie Maintainer-Go/No-Go.

Nächster Schritt: einen unveränderlichen Kandidaten aus diesem Main-Commit bauen und den autorisierten Ubuntu-24.04-Lauf mit `run_real_vm_e2e=true` auf genau diesem Kandidaten ausführen. HA/Multi-Host, Quorum/Partition, Kubernetes-Production, Cloud-/Site-Recovery, DB-HA, GPU, Air-Gap und hostile Multi-Tenancy bleiben Erweiterungspfade außerhalb des ersten Releases.

## 2026-11-28 – Volume-Restore-Maintenance-Bindung fail-closed (PR #507)

[PR #507](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/507) wurde als [3e5c2e45ec2400f6e49005e69560c108e407862e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/3e5c2e45ec2400f6e49005e69560c108e407862e) gemergt. Eine reservierte Volume-Wiederherstellung speichert jetzt dauerhaft die Maintenance-ID, die das Volume quiesziert hat. Replay oder administrative Bestätigung unter einer späteren Maintenance-Übergabe wird fail-closed mit `VOLUME_RESTORE_MAINTENANCE_MISMATCH` abgewiesen. Legacy-Snapshots bleiben lesbar; ungebundene alte Restore-Reservierungen dürfen jedoch nicht erneut bestätigt werden. Der Regressionstest deckt genau diese Übergabegrenze ab.

Die finalen GitHub-Prüfungen bestanden: [Native/runtime](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46123654516) mit [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46123654516/job/140913373907) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46123654516/job/140913374156), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46123654515) sowie [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46123654506). Real-vm und real-PITR wurden übersprungen; dafür wird kein Live-Nachweis behauptet. Diese automatisierte Evidenz schließt kein Live-Single-Host-Production-Gate; `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**.

Der veröffentlichte Kandidat `v0.2.0-dev.4-test.17` bleibt veraltet, unsigniert und nicht unveränderlich. Der nächste Kandidatenstand ist der unveränderte Main-Commit [3e5c2e45ec2400f6e49005e69560c108e407862e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/3e5c2e45ec2400f6e49005e69560c108e407862e). Offen bleiben frische Ubuntu-Installation, Docker-/etcd-Lifecycle, positiver Backup/Restore, Upgrade/Rollback, Load/Soak, SBOM-/Vulnerability-Abschluss, Signierung/Provenienz und Maintainer-Go/No-Go.

Nächster Schritt: einen unveränderlichen Kandidaten aus diesem Main-Commit bauen und den autorisierten Ubuntu-24.04-Lauf mit `run_real_vm_e2e=true` auf genau diesem Kandidaten ausführen. HA/Multi-Host, Quorum/Partition, Kubernetes-Production, Cloud-/Site-Recovery, DB-HA, GPU, Air-Gap und hostile Multi-Tenancy bleiben Erweiterungspfade außerhalb des ersten Releases.

## 2026-11-28 – SBOM-Identität an den Immutable-Contract gebunden (PR #498)

PR #498 wurde als [8f2f8dfed8073e449b7c9076f9a7d5e7a0e8d2fd](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/8f2f8dfed8073e449b7c9076f9a7d5e7a0e8d2fd) gemergt. Der Native-SBOM-Pfad akzeptiert nur noch vollständige 40-stellige Source-Commit-SHAs und reguläre Debian-Paketdateien; verkürzte Identitäten und Symlink-Eingaben werden durch Regressionstests zurückgewiesen.

Native/runtime, real-etcd, Kubernetes-Verträge und Source/Privacy bestanden. real-vm und real-PITR wurden übersprungen. Das verbessert Source-/Supply-Chain-Härtung, schließt aber kein Live-Single-Host-Gate. Countdown **9/100**, `productionReady=false`, Go/No-Go `no-go`.

Nächster Handoff: aus `e6602a54f1f0efdc8a6b6a6840d92904f2078601` einen unveränderlichen Kandidaten mit Paket-/Manifest-/SBOM-Digests, Signierung und Provenienz bauen und anschließend den autorisierten Ubuntu-24.04-`run_real_vm_e2e=true`-Lauf auf genau diesem Kandidaten durchführen. HA/Multi-Host und Kubernetes-Production bleiben spätere Erweiterungspfade.

## 2026-11-28 – Native-Upgrade-Abschluss: negative Regressionen (PR #496)

PR #496 wurde als [90d60ffb13e20c8e283fc13c601006291ecf981b](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/90d60ffb13e20c8e283fc13c601006291ecf981b) gemergt. Die neue Abdeckung stellt sicher, dass gemischte Controller-Versionen und ein zwischen Beobachtungen wechselnder Maintenance-Owner den nativen Upgrade-Abschluss fail-closed stoppen; weder Unlock noch Journal-Abschluss darf erfolgen.

Native/runtime, real-etcd, Kubernetes-Verträge und Source/Privacy bestanden. real-vm und real-PITR wurden übersprungen. Damit bleibt die automatisierte QA-Abdeckung verbessert, aber kein Live-Single-Host-Gate geschlossen. Countdown **9/100**, `productionReady=false`, Go/No-Go `no-go`.

Nächster Handoff: aus dem eingefrorenen candidate-bearing Quellstand `e6602a54f1f0efdc8a6b6a6840d92904f2078601` einen unveränderlichen Kandidaten bauen, Digests/Manifest/SBOM/Signierung und Provenienz vorbereiten und anschließend den autorisierten Ubuntu-24.04-`run_real_vm_e2e=true`-Lauf auf genau diesem Kandidaten durchführen. HA/Multi-Host und Kubernetes-Production bleiben spätere Erweiterungspfade.

## 2026-11-28 – PITR-Backup-Zeitfenster fail-closed (PR #494)

[PR #494](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/494) wurde als [1e3c51352db7a753e3d6fbdc05bedb1993df35d0](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/1e3c51352db7a753e3d6fbdc05bedb1993df35d0) gemergt. `backup_identity` akzeptiert jetzt nur Katalogeinträge mit positivem Startzeitpunkt und einem strikt späteren Stopzeitpunkt. Regressionen in `tests/ops/test_pitr.py` weisen fehlende/ungültige Startzeiten sowie ein leeres Zeitfenster zurück. Dadurch kann eine manipulierte pgBackRest-Katalogantwort keine intern widersprüchliche PITR-Identität erzeugen.

Die automatisierten PR-Prüfungen bestanden: [Native/runtime + Package-Smoke](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46090637138) mit [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46090637138/job/140810469597) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46090637138/job/140810469383), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46090637151) sowie [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46090637159). [real-vm](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46090637138/job/140811096036) und [real-PITR](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46090637138/job/140811095923) wurden übersprungen. Diese Evidenz ist automatisiert und schließt kein Live-Single-Host-Production-Gate; `productionReady=false`, Go/No-Go bleibt `no-go`.

Der Kandidaten-Quellstand bleibt `e6602a54f1f0efdc8a6b6a6840d92904f2078601`; `v0.2.0-dev.4-test.17` bleibt veraltet, unsigniert und nicht unveränderlich. Offen bleiben gleichkandidater RC-Digest, frische Ubuntu-Installation, Docker-/etcd-Lifecycle, positiver Backup/Restore, Upgrade/Rollback, Load/Soak, SBOM, Signierung/Provenienz und Maintainer-Go/No-Go.

## 2026-11-28 – Worker-Upgrade-Scope-Fail-Closed (PR #492)

[PR #492](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/492) wurde als [21550cc71af767b0ea0090ca2c9e809efd8797bc](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/21550cc71af767b0ea0090ca2c9e809efd8797bc) gemergt. Die neuen Regressionen in `tests/ops/test_worker_upgrade.py` schützen zwei Single-Host-Betriebsinvarianten: Nach dem Stop eines Workers blockiert eine geänderte Maintenance-Identität die Installation und den Neustart mit `OWNED_DRAINED_EMPTY_NODE_REQUIRED`; ein bereits persistiertes, passendes Installations-Replay-Receipt führt weder erneut `dpkg` noch einen Dienststart aus. Die Tests prüfen damit den fail-closed Upgrade-/Rollback-Rand und vermeiden doppelte Paket- oder Dienstmutationen.

Die automatisierten PR-Prüfungen bestanden: [Native/runtime + Package-Smoke](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46084794744) mit [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46084794744/job/140791735638) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46084794744/job/140791735953), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46084794743) sowie [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46084794740). [real-vm](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46084794744/job/140792330276) und [real-PITR](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46084794744/job/140792330039) wurden übersprungen. Das ist belastbare automatisierte Regressionsevidenz, aber kein Live-Single-Host-Production-Gate; `productionReady=false` und Go/No-Go bleibt `no-go`.

Der eingefrorene Kandidaten-Quellstand bleibt `e6602a54f1f0efdc8a6b6a6840d92904f2078601`; der veröffentlichte `v0.2.0-dev.4-test.17` bleibt veraltet, unsigniert und nicht unveränderlich. Offen bleiben unveränderlicher Build/Digest, Ubuntu-Installation, Docker-/etcd-Lifecycle mit Neustarts, positiver Backup/Restore, Upgrade/Rollback auf demselben Kandidaten, Load/Soak, SBOM, Signierung/Provenienz und Maintainer-Go/No-Go.

Nächster Schritt: aus dem eingefrorenen Quellstand einen unveränderlichen Kandidaten bauen und den autorisierten Ubuntu-24.04-Lauf mit `run_real_vm_e2e=true` ausführen. HA/Multi-Host, Quorum/Partition, Kubernetes-Production, Cloud-/Site-Recovery, DB-HA, GPU, Air-Gap und hostile Multi-Tenancy bleiben Erweiterungspfade außerhalb des ersten Releases.

## 2026-11-27 – Upgrade-/Rollback-Fail-Closed-Regression (PR #488)

- The Native recovery path now has explicit regression coverage for Debian package identity mismatch after the maintenance lock is persisted.
- The journal remains in `explicit-recovery`; no service stop/start, `dpkg` install or automatic unlock is allowed before identity verification.
- CI passed for Native/runtime, real-etcd, Kubernetes contracts and Source/Privacy. Real-vm and real-PITR remain skipped, so live upgrade/rollback qualification is still open.
- Next handoff: build an immutable candidate from Main `b81c30530662d8190d0ebe78018c32cf9d2dee74` and run the authorized Ubuntu 24.04 single-host workflow.

## 2026-11-27 — Negativer Same-Cluster-Restore im Native-E2E (PR #486)

[PR #486](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/486) wurde als [8b57afb5fb113a713ec2cd25ec088218971765a9](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/8b57afb5fb113a713ec2cd25ec088218971765a9) gemergt. Der echte Ubuntu-E2E-Harness erstellt und inspiziert nun ein verschlüsseltes logisches Backup und versucht anschließend bewusst eine Wiederherstellung in dieselbe Cluster-Identität. Der Versuch muss mit `RESTORE_REQUIRES_A_NEW_CLUSTER_IDENTITY` fail-closed scheitern; Generation, Phase und Pausenstatus des laufenden Workloads werden vor und nach dem Fehlversuch verglichen. Dadurch wird kein Restore in den Quellzustand als scheinbar sichere Aktion akzeptiert.

Die finalen PR-Prüfungen bestanden: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46073921187) mit [Test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46073921187/job/140757086611) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46073921187/job/140757086160), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46073921697) sowie [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46073921258). Real-VM und real-PITR wurden übersprungen; dadurch ist kein Live-Single-Host-Production-Gate geschlossen.

`productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**. Der alte Kandidat `v0.2.0-dev.4-test.17` bleibt veraltet, unsigniert und nicht unveränderlich. Offen bleiben unveränderlicher Kandidaten-Build/Digest-Abgleich, frische Ubuntu-Installation, positiver Backup/Restore-Nachweis, Upgrade/Rollback, Load/Soak, Signierung/Provenienz, Maintainer-Feedback und finale Entscheidung.

Nächster Schritt: einen unveränderlichen Kandidaten aus Main **8b57afb5fb113a713ec2cd25ec088218971765a9** bauen und den autorisierten Ubuntu-24.04-Pfad mit `run_real_vm_e2e=true` ausführen. Der dokumentierte Tag-/`workflow_dispatch`-Berechtigungsblocker wird nicht wiederholt; HA/Multi-Host, Quorum und Kubernetes-Production bleiben Erweiterungspfade außerhalb des ersten Releases.

## 2026-11-27 — Digest-gebundenes Native-Kandidatenmanifest (PR #482)

[PR #482](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/482) ergänzt den reproduzierbaren Supply-Chain-Schritt zwischen Paketbau und späterer Kandidatenqualifikation. Ein neues Manifest bindet exakten Source-Commit, SOURCE_DATE_EPOCH, Debian-Paket- und SPDX-SBOM-Digest sowie Paketmetadaten. Es ist ausdrücklich `qualified=false` und `signed=false`; Ubuntu-VM, Recovery, Upgrade/Rollback, Load/Soak, Signierung und Maintainer-Entscheidung bleiben unabhängige Gates.

[PR #483](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/483) synchronisiert den Production-Tracker auf Main [497dcb89633b6cf3797ee443d56d8e4a7a811ac2](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/497dcb89633b6cf3797ee443d56d8e4a7a811ac2). Countdown bleibt **9/100**, `productionReady=false`, Go/No-Go `no-go`. Der erste Release bleibt Native Single-Host; HA/Multi-Host und Kubernetes-Production bleiben spätere Erweiterungspfade.

Nächster Handoff: aus Main einen unveränderlichen RC mit Manifest, Paket-/SBOM-Digests, Signierung und Provenienz erzeugen und erst danach den autorisierten Ubuntu-24.04-`run_real_vm_e2e=true`-Lauf auf genau diesem Kandidaten ausführen.

## 2026-11-27 — Docker-Engine-Neustart als kandidatengebundener E2E-Schritt (PR #479)

[PR #479](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/479) ergänzt im Native-Ubuntu-E2E einen echten Docker-Dienstneustart nach dem Workload-Lifecycle. Nach `systemctl restart docker.service` werden Workload-Zustand, Endpunkte und Container-Identitäten erneut verglichen. Die Standardprüfungen bestanden; real-vm und real-PITR waren übersprungen, daher bleibt dieser Schritt Vorbereitung und keine Live-Production-Evidenz.

[PR #480](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/480) synchronisierte den Tracker auf Main [05365d711f1e7a0b3a09ed8407aa0749b78e7488](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/05365d711f1e7a0b3a09ed8407aa0749b78e7488). Für die Kandidatenbindung ist der runtime-relevante Stand [ba2b820d735c71a2681fc7b0636fecac5800890e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/ba2b820d735c71a2681fc7b0636fecac5800890e) maßgeblich. Countdown bleibt **9/100**, `productionReady=false`; Backup/Restore, Upgrade/Rollback, Load/Soak, SBOM, Signierung/Provenienz und Maintainer-Go/No-Go bleiben offen. Der erste Release bleibt auf Native Single-Host begrenzt; HA/Multi-Host und Kubernetes-Production sind später.

Nächster Handoff: unveränderlichen Kandidaten aus dem runtime-relevanten Commit bauen, Digests/Manifest/SBOM/Signierung vorbereiten und anschließend den autorisierten Ubuntu-24.04-Lauf mit `run_real_vm_e2e=true` durchführen.

## 2026-11-27 — Native-Inventur und redigierte State-Antworten fail-closed (PR #474)

[PR #474](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/474) wurde als [d6d730d6f9e4825023a5bbf47cc9ffde62911340](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/d6d730d6f9e4825023a5bbf47cc9ffde62911340) gemergt. Native-State-Antworten validieren jetzt die vollständige Workload-/Node-/Allocation-Inventur; der Go-Client behandelt redigierte Secret-Projektionen separat und weist exponierten Ciphertext zurück. Damit sind Architecture, Backend/Runtime, Security und QA gegen manipulierte Inventur außerhalb des etcd-CAS-Pfads abgesichert.

Die finalen PR-Prüfungen bestanden: [Native/runtime + Package-Smoke](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46052876961), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46052876993), [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46052876906) und Real-etcd im Native-Lauf. Real-VM und real-PITR wurden übersprungen; kein Live-Single-Host-Production-Gate ist geschlossen. Countdown bleibt **9/100**, `productionReady=false`, Go/No-Go `no-go`.

Nächster Schritt: unveränderlichen Kandidaten aus Main **d6d730d6f9e4825023a5bbf47cc9ffde62911340** bauen und auf demselben Kandidaten Ubuntu-Installation, Docker/etcd-Lifecycle, Backup/Restore, Upgrade/Rollback, Load/Soak, SBOM sowie Signierung/Provenienz belegen. HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.

## 2026-11-27 — Persistierte Event-Records fail-closed (PR #471)

[PR #471](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/471) wurde als [bea5189499275880d66c3c486d1ebc0f98232945](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/bea5189499275880d66c3c486d1ebc0f98232945) gemergt. Persistierte Events werden jetzt vor Status-/Backup-/Reconciliation-Pfaden auf gültige IDs, Zeitstempel, begrenzte Längen und control-freie Texte geprüft; Regressionen decken ungültige IDs, Zeitstempel, Steuerzeichen, leere und überlange Felder ab. Kein Live-Single-Host-Production-Gate ist geschlossen.

Exakte Checks: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46046079313), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46046079314), [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46046079372); Real-VM und real-PITR wurden übersprungen. `productionReady=false`, Go/No-Go `no-go`, Countdown **9/100**.

Nächster Schritt: unveränderlichen Kandidaten aus `bea5189499275880d66c3c486d1ebc0f98232945` bauen und anschließend die autorisierte Ubuntu-24.04-Qualifikation einschließlich Docker/etcd, Recovery, Upgrade/Rollback, Load/Soak und Supply-Chain-Nachweisen durchführen. HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.

## 2026-11-27 — Überlappende persistierte Node-PodCIDRs fail-closed (PR #468)

[PR #468](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/468) wurde als [f2c13bd](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/f2c13bd3360308ab516b553ae46f0f8a4ac5e857) gemergt. Die Runtime übernimmt die bestehende Registrierungsinvariante für PodCIDR-Überschneidungen jetzt auch in `ValidateInventory`: Überlappende gültige Node-Netze werden vor Reconciliation, Backup-Import oder Commit fail-closed abgelehnt; leere PodCIDRs bleiben für zurückgestellte Profile zulässig.

Die exakten PR-Prüfungen bestanden: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46037810984), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46037810956) und [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46037810943). Real-VM und real-PITR wurden übersprungen; diese Härtung schließt kein Live-Single-Host-Production-Gate. Der nächste Release-Schritt bleibt ein unveränderlicher Kandidat aus `f2c13bd3360308ab516b553ae46f0f8a4ac5e857` mit autorisiertem Ubuntu-24.04-Lauf. Backup/Restore, Upgrade/Rollback, Load/Soak, SBOM, Signierung/Provenienz und Maintainer-Go/No-Go bleiben offen.

## 2026-11-27 — Persistierte Allocation-Kollisionen fail-closed (PR #465)

[PR #465](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/465) wurde als [e49ffb3](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e49ffb3910f2359c81fc0e4aef24165d6d061d88) gemergt. Die persistierte Inventur weist jetzt doppelte nicht-null HostPorts auf demselben Node sowie doppelte Container-IPs fail-closed zurück. HostPort 0 bleibt ein expliziter, nicht veröffentlichter Legacy-Zustand; HostPorts werden pro Node bewertet. Regressionen liegen in [internal/model/model_test.go](https://github.com/JossefMo1/Werftkern_Kubernetes/blob/e49ffb3910f2359c81fc0e4aef24165d6d061d88/internal/model/model_test.go). Damit sind Architektur, Backend/Runtime, Security und QA gegen persistierte Endpoint-Kollisionen abgesichert.

Die exakten Prüfungen bestanden: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46029185204) mit [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46029185204/job/140608304585) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46029185204/job/140608305158), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46029185179) sowie [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46029185171). Real-VM und real-PITR wurden übersprungen; kein Live-Single-Host-Production-Gate ist geschlossen. productionReady=false, Go/No-Go bleibt no-go, Countdown **9/100**. Der veröffentlichte Kandidat v0.2.0-dev.4-test.17 bleibt veraltet, unsigniert und nicht unveränderlich.

Nächster Schritt: einen unveränderlichen Kandidaten aus Main e49ffb3910f2359c81fc0e4aef24165d6d061d88 bauen und den autorisierten Ubuntu-24.04-Pfad mit run_real_vm_e2e=true ausführen; danach Installation, Docker/etcd-Lifecycle, Backup/Restore, Upgrade/Rollback, Load/Soak sowie SBOM, Signatur und Provenienz auf demselben Kandidaten belegen. Der Tag-/workflow_dispatch-Berechtigungsblocker bleibt dokumentiert und wird nicht wiederholt. HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.

## 2026-11-27 — Persistierte Allocation-Endpunkte fail-closed (PR #462)

[PR #462](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/462) wurde als [72d4006](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/72d40068e212bc16097e1e01c238bed35fb95173) gemergt. Die persistierte Inventur weist nicht aufgelöste, aber nicht veröffentlichte HostPort-Werte (0) weiterhin als Legacy-Zustand aus und lehnt jeden nicht-null HostPort außerhalb des Scheduler-Bereichs **22000–22999** sowie jede Container-IP außerhalb des PodCIDR des eingeschriebenen Nodes fail-closed ab. Der Regressionstest liegt in [internal/model/model_test.go](https://github.com/JossefMo1/Werftkern_Kubernetes/blob/72d40068e212bc16097e1e01c238bed35fb95173/internal/model/model_test.go). Damit sind Architecture, Backend/Runtime, Security und QA für diesen Persistenzrand synchronisiert.

Die exakten Prüfungen bestanden: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46020683219) mit [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46020683219/job/140579238073) und [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46020683219/job/140579238447), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46020683085) sowie [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46020683070). Real-VM und real-PITR wurden übersprungen; kein Live-Single-Host-Production-Gate ist geschlossen. productionReady=false, Go/No-Go bleibt no-go, Countdown **9/100**. Der veröffentlichte Kandidat v0.2.0-dev.4-test.17 bleibt veraltet, unsigniert und nicht unveränderlich.

Nächster Schritt: einen unveränderlichen Kandidaten aus Main 72d40068e212bc16097e1e01c238bed35fb95173 bauen und den autorisierten Ubuntu-24.04-Pfad mit run_real_vm_e2e=true ausführen; anschließend Installation, Docker/etcd-Lifecycle, Backup/Restore, Upgrade/Rollback, begrenzten Load/Soak und Signatur/Provenienz auf demselben Kandidaten belegen. Der Tag-/workflow_dispatch-Berechtigungsblocker bleibt dokumentiert und wird nicht wiederholt. HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.

## 2026-11-27 — Discovery-Endpoints fail-closed (PR #458)

[PR #458](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/458) wurde als [8e44af0](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/8e44af05417c39a73610890f474180b040b3d980) gemergt. Host-geroutete Discovery-Endpunkte werden jetzt nur im Scheduler-Portbereich **22000–22999** veröffentlicht; Port 0, privilegierte Ports und Bereichsüberschreitungen werden vor CLI-/Dashboard-Ausgabe verworfen. Die Regressionen liegen in `internal/discovery/zone_test.go`.

Die finalen PR-Prüfungen bestanden: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46011079766), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46011079783) und [Source/Privacy-Audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46011079925). Real-VM und real-PITR wurden übersprungen; damit ist **kein** Live-Single-Host-Production-Gate geschlossen. `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**. Der alte Kandidat `v0.2.0-dev.4-test.17` bleibt veraltet, unsigniert und nicht unveränderlich.

Nächster Schritt: unveränderlichen Kandidaten aus Native Main `8e44af05417c39a73610890f474180b040b3d980` bauen und den autorisierten Ubuntu-24.04-`run_real_vm_e2e=true`-Pfad ausführen. Der Tag-/`workflow_dispatch`-Berechtigungsblocker bleibt dokumentiert und wird nicht wiederholt; HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfad.

## 2026-11-27 — Discovery-CLI-Eingaben fail-closed (PR #455)

- [PR #455](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/455) wurde als [9411d9a421b7161348338e7a773e3e564d772cb5](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/9411d9a421b7161348338e7a773e3e564d772cb5) gemergt. Der Native-CLI-Befehl `discovery` weist unerwartete Positionsargumente jetzt vor dem Laden der Agent-Konfiguration mit `DISCOVERY_ARGUMENTS_INVALID` zurück. Der Regressionstest liegt in `internal/cli/cli_test.go`.
- Der finale PR-Stand [2d285db9d1144d2a4a7cd067d923e9a03820fb08](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/2d285db9d1144d2a4a7cd067d923e9a03820fb08) bestand [Native/runtime inklusive real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46001736642) mit [real-etcd-Job](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46001736642/job/140514823272), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46001736915) und [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46001736530). real-vm und real-PITR wurden übersprungen.
- Kein Live-Single-Host-Production-Gate wurde geschlossen. `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**. Der veröffentlichte Kandidat `v0.2.0-dev.4-test.17` bleibt veraltet, unsigniert und nicht unveränderlich; HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfad.
- Nächster Schritt: unveränderlichen Kandidaten aus Native-Main [9411d9a421b7161348338e7a773e3e564d772cb5](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/9411d9a421b7161348338e7a773e3e564d772cb5) bauen und den autorisierten Ubuntu-24.04-Lauf mit `run_real_vm_e2e=true` ausführen. Der Tag-/`workflow_dispatch`-Berechtigungsblocker bleibt dokumentiert und wird nicht wiederholt.

## 2026-11-27 — Volume-CLI-Eingaben fail-closed (PR #452)

- [PR #452](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/452) wurde als [89cd8c352d1d9d72bc3201462ac9e5a868c487fb](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/89cd8c352d1d9d72bc3201462ac9e5a868c487fb) gemergt. Der Native-CLI-Pfad `volume list/create/release` weist unerwartete Positionsargumente ab und validiert Volume-Namen, Node-/Identitäts-IDs sowie UID/GID-Grenzen, bevor Konfiguration geladen oder das Netzwerk angesprochen wird. Regressionen stehen in `internal/cli/cli_test.go`.
- Der finale PR-Stand [96b3c1f2eb96b8f48e65cb138152e570a0dd5798](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/96b3c1f2eb96b8f48e65cb138152e570a0dd5798) bestand [Native/runtime inklusive real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45994517282; real-etcd-Job https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45994517282/job/140490427375), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45994517512) und [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45994517362); real-vm und real-PITR wurden übersprungen. Ein früherer PR-Stand scheiterte am Compile-Check und wurde vor dem erfolgreichen finalen Lauf korrigiert.
- Dies schließt kein Live-Single-Host-Production-Gate. `productionReady=false`, Go/No-Go bleibt `no-go`, Countdown **9/100**. Der veröffentlichte Kandidat `v0.2.0-dev.4-test.17` bleibt für diesen Code veraltet, unsigniert und nicht unveränderlich; HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfad.
- Nächster Schritt: unveränderlichen Kandidaten aus Main `89cd8c352d1d9d72bc3201462ac9e5a868c487fb` bauen und anschließend den autorisierten Ubuntu-24.04-Lauf mit `run_real_vm_e2e=true` ausführen. Der Tag/\`workflow_dispatch\`-Berechtigungsblocker bleibt dokumentiert und wird nicht wiederholt.

## 2026-11-27 — Maintenance-CLI-Argumente fail-closed (PR #449)

[PR #449](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/449) wurde als [5e5f1fd93d4618bd9e187615fffdb08fbee0a9e1](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/5e5f1fd93d4618bd9e187615fffdb08fbee0a9e1) gemergt. Der Native-CLI-Befehl `maintenance` validiert Positionsargumente, Operation-ID und Reason vor Konfigurations-/Netzwerkzugriff. Native/runtime inklusive real-etcd, Kubernetes-Contracts und Source/Privacy liefen erfolgreich ([45986242284](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45986242284), [45986242341](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45986242341), [45986242331](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45986242331)); real-vm und real-PITR waren übersprungen. Damit wird kein Live-Single-Host-Gate geschlossen. Countdown bleibt **9/100**, `productionReady=false`, Go/No-Go bleibt No-Go. Als nächstes muss ein unveränderlicher Kandidat aus `5e5f1fd93d4618bd9e187615fffdb08fbee0a9e1` gebaut und der autorisierte Ubuntu-24.04-`run_real_vm_e2e=true`-Lauf ausgeführt werden. HA, Multi-Host und Kubernetes-Production bleiben Erweiterungspfad.

## 2026-11-27 — Recovery-Seal nil-State fail-closed (PR #446)

[PR #446](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/446) wurde als [cdfc82d970eef770157ae9c41d9bafa142d90707](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/cdfc82d970eef770157ae9c41d9bafa142d90707) gemergt. `internal/recovery.Seal` weist nil-Zustände vor der Inventarprüfung mit `BACKUP_STATE_INVALID` zurück; der Regressionstest stellt den fail-closed-Vertrag sicher. Native/runtime inklusive real-etcd, Kubernetes-Contracts und Source/Privacy liefen erfolgreich ([45977295315](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45977295315), [45977295203](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45977295203), [45977295206](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45977295206)); real-vm und real-PITR waren übersprungen. Damit wird kein Live-Single-Host-Gate geschlossen. Countdown bleibt **9/100**, `productionReady=false`, Go/No-Go bleibt No-Go. Als nächstes muss ein unveränderlicher Kandidat aus `cdfc82d970eef770157ae9c41d9bafa142d90707` gebaut und der autorisierte Ubuntu-24.04-`run_real_vm_e2e=true`-Lauf ausgeführt werden. HA, Multi-Host und Kubernetes-Production bleiben Erweiterungspfad.

## 2026-11-27 — Native-Backup-Profil fail-closed (PR #443)

- [PR #443](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/443) ist als [551162dd598d1860ec9537a8cdb3bca365b56bb4](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/551162dd598d1860ec9537a8cdb3bca365b56bb4) gemergt. Der Native-CLI-Backup-/Restore-Pfad validiert Quell-, Ziel- und Folgezustand gegen `ValidateNativeSingleHost`; mehrknotige oder ungültige Zustände werden vor Persistenz bzw. CAS-Übernahme abgewiesen.
- Die PR-Läufe [Native/runtime inklusive real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45969482513), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45969482599) und [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45969482748) waren erfolgreich. real-vm und real-PITR wurden übersprungen; dies ist keine Live-Gate-Evidenz.
- Countdown bleibt **9/100**, `productionReady=false`, Entscheidung `no-go`. Der alte Kandidat `v0.2.0-dev.4-test.17` ist für diesen Code veraltet, unsigniert und nicht unveränderlich. Nächster Roadmap-Schritt ist ein neuer unveränderlicher Kandidat aus Main `551162dd598d1860ec9537a8cdb3bca365b56bb4`, danach der autorisierte Ubuntu-24.04-Lauf.

## Native Single-Host startup-state boundary — PR #441 (2026-11-27)

[PR #441](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/441) merged as [52dff842451a1bf3c4709acf1c1651c02cd9c2d7](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/52dff842451a1bf3c4709acf1c1651c02cd9c2d7). The Native control process now validates persisted state against the single-host profile before serving traffic, and setup resume performs the same fail-closed check. Exact checks passed: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45961609946), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45961610067) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45961610025). Real-vm and real-PITR were skipped, so no live production gate closed. The published test.17 candidate remains stale, unsigned and non-immutable; `productionReady=false`, countdown **9/100**. Next: build one immutable candidate from current Main and run the authorized Ubuntu 24.04 `run_real_vm_e2e=true` path; backup/restore, upgrade/rollback, bounded soak and signed provenance remain open. HA, quorum and Kubernetes-production remain deferred.

## Native Single-Host admission profile — PR #439 (2026-11-27)

[PR #439](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/439) merged as [5d848c585aa24b065bd1807aeab550482dd6ff6c](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/5d848c585aa24b065bd1807aeab550482dd6ff6c). The actual Native control process now opts into explicit single-host admission limits (NativeMaxNodes=1, NativeMaxWorkloads=20, NativeMaxAllocations=50), while generic model bounds remain available for deferred multi-host expansion tests. Exact Native/runtime + real-etcd, Kubernetes contract and source/privacy checks passed: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45955910147), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45955915226), [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45955915225). Real-vm and real-PITR were skipped; no live Single-Host gate closed. The stale test.17 candidate remains out of date. Next: build one immutable candidate from current Main and run the authorized Ubuntu 24.04 real-vm path with run_real_vm_e2e=true; backup/restore, upgrade/rollback, bounded soak and signed provenance remain open. HA, multi-host and Kubernetes-production remain deferred.

## Native Single-Host Release-Handoff — PR #437 (2026-11-27)

Die persistierte Allocation-Kapazität entspricht jetzt dem verbindlichen Native-Single-Host-Limit von 50. Ein Regressionstest belegt, dass die Runtime den 51. Eintrag ablehnt. [PR #437](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/437) wurde als [0ce8e8254a073464081211ad4920262d47b68cf0](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/0ce8e8254a073464081211ad4920262d47b68cf0) gemergt; Native/runtime + real-etcd, Kubernetes-Contracts und Source/Privacy liefen erfolgreich (Runs [45949044127](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45949044127), [45949044133](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45949044133), [45949044189](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45949044189)). real-vm und real-PITR wurden übersprungen; kein Live-Production-Gate ist geschlossen.

Der nächste Release-Schritt ist ein frischer unveränderlicher Kandidat aus Main **0ce8e8254a073464081211ad4920262d47b68cf0**, anschließend Ubuntu-24.04-Installation/E2E, Backup/Restore, Upgrade/Rollback, begrenzter Load/Soak und signierte Artefakte/Provenienz auf demselben Commit. `productionReady=false`, Countdown **9/100**. HA/Multi-Host, Quorum und Kubernetes-Production bleiben Erweiterungspfade außerhalb des ersten Releases; der Connector kann den autorisierten Tag bzw. `workflow_dispatch` nicht ausführen und wiederholt diesen Blocker nicht.

## Release-Handoff 2026-11-27 — PR #426

Die Native-Restore-Integritätsprüfung begrenzt jetzt Bytes, Einträge und Tiefe auf dieselben Grenzen wie das Volume-Archiv. Dadurch bleibt ein ACK-Replay bei manipulierten oder lokal vergrößerten Restore-Daten fail-closed. [PR #426](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/426) wurde als [124a176fd9a6897ae9931c32070e1b7a74fdfb43](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/124a176fd9a6897ae9931c32070e1b7a74fdfb43) gemergt; der exakte Head [8dd7bfd74d3b455c7a5a2adf6da9eb9bb5ff7687](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/8dd7bfd74d3b455c7a5a2adf6da9eb9bb5ff7687) lief durch [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45919510060), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45919510070) und [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45919510172) erfolgreich; real-vm und real-PITR wurden übersprungen.

Die Änderung verbessert Recovery, Backend/Runtime und Security, ist aber keine Live-Qualifikation. Der nächste Release-Schritt bleibt ein unveränderlicher Kandidat aus Main **124a176fd9a6897ae9931c32070e1b7a74fdfb43** mit autorisiertem Ubuntu-24.04-Lauf (`run_real_vm_e2e=true`), anschließend separat belegtem Backup/Restore, Upgrade/Rollback, Load/Soak und signierten Artefakten/Provenienz. Der Connector kann Tag und `workflow_dispatch` nicht ausführen; dieser Blocker ist dokumentiert und wird nicht wiederholt. Countdown: **9/100**.

## Release-Handoff 2026-11-27 — PR #424

Docker-Antwortgrenzen im Native-Runtime-Adapter sind jetzt fail-closed: Image-Pull- und Image-Load-Streams werden auf feste Größen begrenzt, strict JSON validiert und auf Fehler-/Mehrdeutigkeitsereignisse geprüft; Container-Logs werden ebenfalls begrenzt. [PR #424](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/424) wurde als [7e07433ca88a8c00dba699260a2f97f2394deb4a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/7e07433ca88a8c00dba699260a2f97f2394deb4a) gemergt; der exakte Head [ee2f90a166760369a89d64cb8ce46850bc7f6963](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/ee2f90a166760369a89d64cb8ce46850bc7f6963) lief durch [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45913630095), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45913630058) und [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45913630098) erfolgreich; real-vm und real-PITR wurden übersprungen.

Die Änderung verbessert Backend/Runtime und Security, ist aber keine Live-Qualifikation. Der nächste Release-Schritt bleibt ein unveränderlicher Kandidat aus Main **7e07433ca88a8c00dba699260a2f97f2394deb4a** mit autorisiertem Ubuntu-24.04-Lauf (`run_real_vm_e2e=true`), anschließend separat belegtem Backup/Restore, Upgrade/Rollback, Load/Soak und signierten Artefakten/Provenienz. Der Connector kann Tag und `workflow_dispatch` nicht ausführen; dieser Blocker ist dokumentiert und wird nicht wiederholt. Countdown: **9/100**.

## Release-Handoff 2026-11-26 — PR #422

PostgreSQL-Operationspfade behandeln jetzt ungültige Endpunkte, WireGuard-Routen und Client-Ausgaben fail-closed. [PR #422](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/422) wurde als [796f26e2ddcf754b02c007af4ce0f025d4a87da9](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/796f26e2ddcf754b02c007af4ce0f025d4a87da9) gemergt; der exakte Head [318f46820542aa05c0f91b199e2ec3ceae1052c7](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/318f46820542aa05c0f91b199e2ec3ceae1052c7) lief durch Native/runtime + real-etcd, Kubernetes-Contracts und Source/Privacy erfolgreich. real-vm und real-PITR wurden übersprungen.

Diese Härtung ist kein Production-Gate. Der nächste priorisierte Schritt bleibt ein unveränderlicher Kandidat aus Main [796f26e2ddcf754b02c007af4ce0f025d4a87da9](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/796f26e2ddcf754b02c007af4ce0f025d4a87da9) mit kandidatengebundener Ubuntu-Installation, Docker-/etcd-Lifecycle, Backup/Restore, Upgrade/Rollback, Load/Soak sowie signierten Artefakten und Provenienz. Der Connector kann den autorisierten Tag bzw. `workflow_dispatch` nicht ausführen; der Blocker wird nicht wiederholt. HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.

## Release-Handoff 2026-11-26 — PR #420

PITR-Konfigurationsfehler werden im aktuellen Main fail-closed behandelt: ungültiges UTF-8 im privaten Cipher-Secret und nicht numerische Ports erhalten stabile Blocked-Codes. [PR #420](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/420) ist als [15ceb4ec891387268e816a79366dec1768917c0e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/15ceb4ec891387268e816a79366dec1768917c0e) gemergt; Native/runtime + real-etcd, Kubernetes-Contracts und Source/Privacy liefen erfolgreich, real-vm und real-PITR waren übersprungen.

Diese Härtung ist kein Production-Gate. Der nächste priorisierte Schritt bleibt ein unveränderlicher Kandidat aus diesem Main-Commit mit kandidatengebundener Ubuntu-Installation, Docker-/etcd-Lifecycle, Backup/Restore, Upgrade/Rollback, Load/Soak sowie signierten Artefakten und Provenienz. Der Connector kann den autorisierten Tag bzw. `workflow_dispatch` nicht ausführen; der Blocker ist dokumentiert und wird nicht wiederholt. HA/Multi-Host und Kubernetes-Production bleiben Erweiterungspfade.

# Native Single-Host Release-Handoff — PR #418 (2026-11-26)

[PR #418](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/418) wurde als [4224039d0addb0a541785a94b3dd3e3983a4b61e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/4224039d0addb0a541785a94b3dd3e3983a4b61e) gemergt. Native Bootstrap weist ungültiges UTF-8 in lokalen Hosts-/Known-Hosts-Dateien und Remote-Preflight-Ausgaben fail-closed zurück; Regressionen verwenden echte ungültige Bytes.

Die exakten Prüfungen [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45893968020), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45893968015) und [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45893968183) waren erfolgreich. `real-vm` und `real-PITR` waren übersprungen. Dies ist Operations-/CI-Härtung und schließt kein Single-Host-Production-Gate. Der Kandidat `v0.2.0-dev.4-test.17` bleibt stale, unsigniert und nicht unveränderlich; `productionReady=false`, Entscheidung `no-go`.

Nächster Schritt: neuen unveränderlichen Kandidaten aus Main 4224039d0addb0a541785a94b3dd3e3983a4b61e bauen und alle kandidatengebundenen Ubuntu-, Backup/Restore-, Upgrade/Rollback-, Load/Soak- und Signatur-/Provenance-Gates ausführen. HA/Multi-Host/Quorum und Kubernetes-Production bleiben späterer Erweiterungspfad.

# Native Single-Host Release-Handoff — PR #416 (2026-11-26)

[PR #416](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/416) wurde als [2627e37201db7ebfdbc31b0a05c9f331d9eef6df](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/2627e37201db7ebfdbc31b0a05c9f331d9eef6df) gemergt. Persistierte Allocation-Phasen werden jetzt vor Inventory-Validierung und Reconciliation gegen die explizite State-Machine geprüft; leere oder unbekannte Werte failen geschlossen. Regressionstests decken die ungültigen Phasen ab und aktualisieren die State-Fixtures.

Die exakten Prüfungen [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45887037586), [Kubernetes-Contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45887037581) und [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45887037638) waren erfolgreich; `real-vm` und `real-PITR` waren übersprungen. Das ist CI-/Code-Härtung und schließt kein Single-Host-Production-Gate. Der Kandidat `v0.2.0-dev.4-test.17` bleibt stale, unsigniert und nicht unveränderlich; `productionReady=false`, Entscheidung `no-go`.

Nächster Schritt: einen neuen unveränderlichen Kandidaten aus Main 2627e37201db7ebfdbc31b0a05c9f331d9eef6df bauen und alle kandidatengebundenen Ubuntu-, Backup/Restore-, Upgrade/Rollback-, Load/Soak- und Signatur-/Provenance-Gates ausführen. HA/Multi-Host/Quorum und Kubernetes-Production bleiben späterer Erweiterungspfad.

# Native single-host release handoff — PR #330 (2026-11-25)

[PR #330](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/330) merged as [545cf797](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/545cf797b30958d1d60e8cf5177ee13c37566e00). The release path now treats reproducibility as a build property: `scripts/build-deb.sh` accepts a validated `SOURCE_DATE_EPOCH`, uses deterministic metadata and `-buildvcs=false`, normalizes package mtimes and passes the epoch to `dpkg-deb`. CI performs two clean package builds and compares their SHA-256 digests before writing reproducible-build evidence.

This improves the Release/Supply Chain and Operations layers without overstating qualification. Main evidence: [Native test and real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45530071813) passed; [real-vm](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45530071813/job/138923825870) and [real-PITR](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45530071813/job/138923826982) were skipped. [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45530071723) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45530071869) passed. The next product step is to build an immutable candidate from `545cf797b30958d1d60e8cf5177ee13c37566e00` and run the existing Ubuntu 24.04 real-vm workflow with the exact candidate identity.

No Single-Host gate is closed by this handoff: installation, workload/restart, backup/restore, upgrade/rollback, bounded load/soak, signing/provenance, maintainer approval and user feedback remain open. HA, multi-host, quorum and Kubernetes-production stay on the later roadmap.

# Native single-host release handoff — PR #326 (2026-11-25)

[PR #326](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/326) merged as [204f5de](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/204f5de445c275efab544ebe1e5c21f900ca1e68). Dashboard errors are now bounded to API codes and presented with German operator guidance; status/error/update announcements are accessible live regions, successful mutations clear stale alerts, and Werftkern branding is consistent.

PR and post-merge Main Native/real-etcd, Kubernetes contract and Source/Privacy checks passed. Real-vm and real-PITR were skipped, and local Chromium could not start; these results do not close a Single-Host production gate. The mutable test.17 candidate remains unsigned/non-immutable and `productionReady=false`. Build the next immutable candidate from [204f5de](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/204f5de445c275efab544ebe1e5c21f900ca1e68) before live installation, backup/restore, upgrade/rollback, bounded soak and signing evidence. HA, multi-host and Kubernetes-production remain deferred.

# Native single-host release handoff — PR #324 (2026-11-25)

[PR #324](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/324) merged as [9671c64](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/9671c64edbe67f02ca18a21244abdd0833c55c5b). State/journal writes and operation locks now fail closed on symlinked parent components, preventing redirected local state creation.

PR and post-merge Main checks passed for Native, real-etcd, Kubernetes contracts and Source/Privacy; real-vm and real-PITR remain skipped, so no Single-Host production gate closed. Rebuild an immutable candidate from [9671c64edbe67f02ca18a21244abdd0833c55c5b](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/9671c64edbe67f02ca18a21244abdd0833c55c5b) before installation, backup/restore, upgrade/rollback, bounded load/soak and signing evidence. HA, multi-host and Kubernetes-production remain deferred.

# Native single-host release handoff — PR #322 (2026-11-24)

[PR #322](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/322) merged as [80c091e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/80c091e03d1c7687c46a7ca4543f55b34d281bfe). Secret staging and cleanup now fail closed when the configured SecretRoot or any parent is a symlink; the default root is applied consistently and a regression test covers operator-provided redirection.

PR and post-merge Main checks passed for Native, real-etcd, Kubernetes contracts and Source/Privacy. Real-vm and real-PITR remain skipped, so no Single-Host production gate closed. Rebuild an immutable candidate from [80c091e03d1c7687c46a7ca4543f55b34d281bfe](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/80c091e03d1c7687c46a7ca4543f55b34d281bfe) before installation, backup/restore, upgrade/rollback, bounded load/soak and signing evidence. HA, multi-host and Kubernetes-production remain deferred.

# Native single-host release handoff — PR #308 (2026-11-24)

PR [#308](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/308) merged as [c0e7b30](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/c0e7b30320f46562177b837f1a0afaf01bf7de17). Volume archive backup now fails closed before key creation when the archive parent is missing, non-directory or symlinked. Regression tests cover missing and symlinked parents.

The Native code checks and real-etcd passed in [run 45454133889](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45454133889), contracts passed in [run 45454133869](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45454133869), and source/publication audit passed in [run 45454133920](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45454133920). Real-vm and real-PITR were skipped; no Single-Host production gate closed.

The next release step is an exact immutable candidate from c0e7b30320f46562177b837f1a0afaf01bf7de17 and candidate-bound Ubuntu 24.04 qualification. Backup/restore, upgrade/rollback, bounded load/soak, signed provenance and maintainer approval remain open. HA/multi-host and Kubernetes Production remain deferred outside the first scope.

# Native single-host release handoff — PR #305 (2026-11-24)

PR [#305](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/305) merged as [ea980c4](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/ea980c46e04b7939251d9e787f8635b69d2d29d5). Backup creation and schema migration now fail closed before key creation when the output aliases the key by absolute path or when its parent is missing or symlinked. The regression tests cover backup, schema and trusted-file parent validation.

The Native code checks and real-etcd passed in [run 45443014723](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45443014723), contracts passed in [run 45443013024](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45443013024), and source/publication audit passed in [run 45443013302](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45443013302). Real-vm and real-PITR were skipped; no Single-Host production gate closed.

The next release step is an exact immutable candidate from ea980c46e04b7939251d9e787f8635b69d2d29d5 and candidate-bound Ubuntu 24.04 qualification. Backup/restore, upgrade/rollback, bounded load/soak, signed provenance and maintainer approval remain open. HA/multi-host and Kubernetes Production remain deferred outside the first scope.

# Current main handoff — PR #297 (2026-11-24)

The Native failover transport now fails closed for unkeyed etcd transaction retries after a lost acknowledgement; keyed requests remain replayable through the existing idempotency contract. The regression test is tracked in [PR #297](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/297), merged as [70c97f3](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/70c97f3d48bf785a697f01fdf35e0896b3ae68bf).

This is runtime/reliability hardening only. Native/Kubernetes/source checks passed, but real-vm, backup/restore, upgrade/rollback, bounded load/soak, signed provenance and maintainer approval remain open. The next release step is an exact immutable candidate from `70c97f3d48bf785a697f01fdf35e0896b3ae68bf` and candidate-bound Ubuntu 24.04 qualification; HA/multi-host and Kubernetes Production remain deferred outside the first scope.

# Production qualification evidence review (2026-11-24, Run #1662)

GitHub Actions [Run #1662](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45372806861) was manually dispatched with `run_real_vm_e2e=true` from Main commit `7f1a81ae8eba7042c3c1440ba4151a5a84acd903`. The `actual-ubuntu-vm-evidence` artifact (workflow artifact `14909024562`) contains `ubuntu-vm-result.json` with `status=passed`, exit code 0, Ubuntu 24.04 amd64, Docker Engine 28.0.4, etcd 3.4.30 and package SHA-256 `05042f7c02465c012a34a230a00185b77f014f778de874ed10937e457deb3623`.

This is genuine single-host installation/runtime evidence for that unchanged commit; it does not certify HA or multi-node networking. Main now contains PR #292 recovery hardening and is at [18c0c3d](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/18c0c3dd74d263ab155f8988d3a432a44887fdc6), so the run cannot close the current exact-candidate gate. The stale evidence is recorded for traceability only; `productionReady=false` and the decision remains `no-go`.

Next handoff: build an immutable candidate from [479f4be](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/479f4beaecb919b7b376300927282262a7213530), rerun the same Ubuntu path against that exact candidate, then complete backup/restore, upgrade/rollback, bounded load/soak, signing/provenance and Go/No-Go.

# Latest code handoff (2026-11-24, PR #292)

PR [#292](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/292) merged as [479f4be](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/479f4beaecb919b7b376300927282262a7213530). Native restore mapping now fails closed for every workload with an explicit source node selector unless a target-node mapping is provided, including workloads without volumes. This prevents a paused restore from retaining a stale source-node reference. Regression coverage is in `internal/recovery/mapping_test.go`.

Exact PR checks passed: [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45379013283) — compile/race/static/package checks and real-etcd **success**; [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45379013752) — **success**; [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45379013761) — **success**. Native real-vm and real-PITR were explicitly skipped. No Single-Host production gate closed.

The mutable, unsigned `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296` and cannot evidence this Main commit. `productionReady=false` and the decision remains `no-go`. Fresh Ubuntu installation/reinstallation, Docker/etcd lifecycle and restart, backup/restore, upgrade/rollback, bounded load/soak, signed SBOM/provenance, release-candidate feedback and maintainer approval remain open. HA/multi-host and Kubernetes Production remain deferred outside the first Native scope.

Next handoff: build a new immutable candidate from [479f4be](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/479f4beaecb919b7b376300927282262a7213530) and dispatch `ci.yml` with `run_real_vm_e2e=true` when workflow-dispatch access is available; do not claim skipped jobs or the private alpha workflow as live qualification evidence.

# Latest code handoff (2026-11-24, PR #289)

PR [#289](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/289) merged as [2d5b982](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/2d5b9828f0cd696380259b93ac586ad2d14b31cb). Native release verification now bounds package hashing to 256 MiB before digest verification and rejects oversized regular files with stable `PACKAGE_TOO_LARGE` handling. The sparse-file regression test `TestVerifyRejectsOversizedPackageBeforeHashing` protects this fail-closed resource boundary.

Exact PR checks passed: [Native runtime/package](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45315680883) with [real-etcd success](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45315680883), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45315680853) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45315680843). Native real-vm and real-PITR were explicitly skipped.

No Single-Host qualification gate closed. The mutable, unsigned `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false` and the decision remains `no-go`. Fresh Ubuntu installation/reinstallation, Docker/etcd lifecycle and restart, backup/restore, upgrade/rollback, bounded load/soak, signed SBOM/provenance, release-candidate feedback and maintainer approval remain open. HA/multi-host and Kubernetes Production remain deferred outside the first Native scope.

Next handoff: build a new immutable candidate from [2d5b9828f0cd696380259b93ac586ad2d14b31cb](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/2d5b9828f0cd696380259b93ac586ad2d14b31cb) and dispatch `ci.yml` with `run_real_vm_e2e=true` when workflow-dispatch access is available. Do not claim skipped jobs or the private alpha workflow as live qualification evidence.

# Latest code handoff (2026-11-24, PR #287)

PR [#287](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/287) merged as [d286279a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/d286279a8e9a1728910204293380c6dcf3953f10). Native `werft release verify` now validates all required manifest, signature, public-key and package paths plus positional arguments before reading any file, returning stable `RELEASE_ARGUMENTS_INVALID` for incomplete input. The regression test `TestReleaseCommandRejectsIncompleteInputBeforeReadingFiles` covers the fail-closed path.

PR checks: [Native runtime/package](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45308382126) **success** with real-etcd **success** and real-vm/PITR **skipped**; [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45308382080) **success**; [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45308382109) **success**. Post-merge Main checks also passed: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45308989520), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45308989479) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45308989539).

No Single-Host qualification gate closed. The unchanged `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, reports `immutable=false` and unsigned assets, and cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd workload lifecycle, service/etcd restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. HA/multi-host and Kubernetes Production remain deferred outside the first Native scope.

Next handoff: build a new immutable candidate from [d286279a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/d286279a8e9a1728910204293380c6dcf3953f10) and use the existing ephemeral Ubuntu path with `run_real_vm_e2e=true` when workflow-dispatch access is available; do not start a seven-VM HA or Kubernetes lab for this first release.

# Latest code handoff (2026-11-24, PR #285)

PR [#285](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/285) merged as [e564148b](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e564148b89a883190aa116ea5848540ebd48c922). Native certificate dispatch now rejects unknown operations before reading the configured CA certificate. The regression test `TestCertificateUnknownOperationFailsBeforeCARead` proves malformed input returns `UNKNOWN_CERTIFICATE_OPERATION` even when the CA path is unavailable.

PR checks: [Native runtime/package](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45292645090) **success** with real-etcd **success** and real-vm/PITR **skipped**; [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45292645074) **success**; [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45292645094) **success**. Post-merge Main checks also passed: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45293062402), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45293062401) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45293062474).

No Single-Host qualification gate closed. The unchanged `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, reports `immutable=false` and unsigned assets, and cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd workload lifecycle, service/etcd restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. HA/multi-host and Kubernetes Production remain deferred outside the first Native scope.

Next handoff: build a new immutable candidate from [e564148b](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e564148b89a883190aa116ea5848540ebd48c922) and use the existing ephemeral Ubuntu path with `run_real_vm_e2e=true` when workflow-dispatch access is available; do not start a seven-VM HA or Kubernetes lab for this first release.

# Latest code handoff (2026-11-23, PR #282)

PR [#282](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/282) merged as [8800325a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/8800325ab64dd701a69d65a39f332e6153c9da0d). Native `volume`, `secret` and `gateway` dispatch now rejects unknown actions before loading admin configuration or attempting controller access. A regression table uses an unavailable configuration path and verifies stable fail-closed errors for all three command families. This removes an unnecessary configuration/control-plane side effect from malformed CLI input.

PR checks: [Native runtime/package](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45284152469) **success** with real-etcd **success** and real-vm/PITR **skipped**; [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45284152601) **success**; [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45284152514) **success**. The documented second self-review was recorded on the PR; GitHub correctly disallows self-approval.

This defensive CLI change closes no Single-Host qualification gate. The unchanged `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, reports `immutable=false` and unsigned assets, and cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd workload lifecycle, restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. HA/multi-host and Kubernetes Production remain deferred outside the first Native scope. Next handoff: build a new immutable candidate from [8800325a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/8800325ab64dd701a69d65a39f332e6153c9da0d) and use the existing ephemeral Ubuntu path when dispatch access is available. Do not start a seven-VM HA or Kubernetes lab for this first release.

# Latest code handoff (2026-11-23, PR #279)

PR [#279](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/279) merged as [bfc74495](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/bfc74495a3248d98df9cfc770eac3a519811e2d0). Native node drain|uncordon|revoke NAME now validates the policy action before loading admin configuration or reading controller state. Malformed two-argument actions therefore fail closed without an unnecessary control-plane request. TestNodePolicyBody covers all supported bodies and the NODE_ACTION_UNKNOWN contract.

PR checks: [Native runtime/package](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45274712039) **success** with real-etcd **success** and real-vm/PITR **skipped**; [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45274712036) **success**; [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45274711955) **success**.

This defensive CLI change closes no Single-Host qualification gate. The unchanged v0.2.0-dev.4-test.17 candidate remains bound to 28efa7518e171a618d4dcf9ff3aba58cddaf3296, reports immutable=false and unsigned assets, and cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd workload lifecycle, restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. HA/multi-host and Kubernetes Production remain deferred outside the first Native scope. Next handoff: build a new immutable candidate from [bfc74495](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/bfc74495a3248d98df9cfc770eac3a519811e2d0) and use the existing ephemeral Ubuntu path when dispatch access is available. Do not start a seven-VM HA or Kubernetes lab for this first release.
# Latest code handoff (2026-11-23, PR #277)

PR [#277](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/277) merged as [2c4cbd4e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/2c4cbd4ec54e63b52e45dde557809dfa13d2b88e). Native gateway enrollment now reads controller state before creating the credential directory or writing mTLS files. A transient controller/API failure therefore leaves no incomplete directory that blocks a safe retry with the same gateway identity. The generated ingress example was extracted into a deterministic helper and regression-tested for stable CIDR de-duplication, scoped routes and gateway/client identity.

PR checks:
- Native runtime/package [45264880235](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45264880235) — **success**; compile, race/static checks, package smoke checks and reachable Go vulnerability check passed; real-etcd **success**, real-vm/PITR **skipped**.
- Kubernetes contracts [45264880291](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45264880291) — **success**.
- Source/Privacy audit [45264880241](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45264880241) — **success**.

The first PR attempt exposed a source-transfer error in the remote Go blob; the Native compile check failed, the exact blob was republished, and the corrected head passed all available PR workflows before merge. This is recorded as a corrected publication defect, not as a production qualification result. The connector exposed no post-merge Main workflow runs for [2c4cbd4e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/2c4cbd4ec54e63b52e45dde557809dfa13d2b88e) at handoff time.

No Single-Host qualification gate closed. The unchanged [v0.2.0-dev.4-test.17 candidate](https://github.com/JossefMo1/Werftkern_Kubernetes/releases/tag/v0.2.0-dev.4-test.17) remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, reports `immutable=false` and unsigned assets, and cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd workload lifecycle, service/etcd restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. HA/multi-host and Kubernetes Production remain deferred outside the first Native scope.

Next handoff: build a new immutable candidate from [2c4cbd4e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/2c4cbd4ec54e63b52e45dde557809dfa13d2b88e) and use the existing ephemeral Ubuntu path with `run_real_vm_e2e=true` when workflow-dispatch access is available; do not start a seven-VM lab for this first release.

# Latest code handoff (2026-11-23, PR #274)

PR [#274](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/274) merged as [960ddafc](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/960ddafc6ab99b883ebdb2c180be41e71d3a071f). Native volume archive CLI dispatch now rejects unknown actions before root, state, Docker or filesystem access; a regression test covers the fail-closed boundary. The initial blob transfer was truncated and caught by CI; the complete file was republished before merge.

PR checks: [Native runtime/package](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45253629415) **success** with real-etcd **success** and real-vm/PITR **skipped**; [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45253629612) **success**; [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45253629987) **success**. Post-merge Main checks also passed: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45254149973), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45254150050) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45254149998). The [alpha publication guard](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45254244539) passed and skipped source-only publication because no release was created.

This closes no Single-Host qualification gate. The unchanged `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, reports `immutable=false` and unsigned assets, and cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd lifecycle, restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. Next handoff: build a new immutable candidate from [960ddafc](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/960ddafc6ab99b883ebdb2c180be41e71d3a071f) and use the existing ephemeral Ubuntu path when dispatch access is available. Do not start a seven-VM HA or Kubernetes lab for this first release.

# Latest code handoff (2026-11-23, PR #272)

PR [#272](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/272) merged as [d92c922f](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/d92c922fa8f1d46fc98e9dd5580124dacfdba001). Native `CreateBundle` now validates the join-bundle output destination before loading PKI material or registering the worker through `POST /v1/nodes`. Empty paths, existing destinations, final symlinks and symlinked parents are rejected; regression coverage verifies safe missing paths and each rejection case. This prevents a deterministic remote registration without a materialized local bundle.

PR checks:
- Native runtime/package [45244001391](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45244001391) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- Kubernetes contracts [45244001496](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45244001496) — **success**.
- Source/Privacy audit [45244001445](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45244001445) — **success**.

Post-merge Main checks:
- Native runtime/package [45244598160](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45244598160) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- Kubernetes contracts [45244598234](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45244598234) — **success**.
- Source/Privacy audit [45244598089](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45244598089) — **success**.

The roadmap remains **No-Go**: no Single-Host qualification gate closed. The unchanged `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, reports `immutable=false` and unsigned assets, and cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd lifecycle, restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. HA/multi-host and Kubernetes Production remain deferred outside the first Native scope. Next handoff: build a new immutable candidate from [d92c922f](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/d92c922fa8f1d46fc98e9dd5580124dacfdba001) and use the existing ephemeral Ubuntu path when dispatch access is available.

# Latest code handoff (2026-11-23, PR #270)

PR [#270](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/270) merged as [f7ab7e5a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/f7ab7e5a0d3f10a6fa182222fb24c61c5dbb6b85). Native worker join-bundle input now uses no-follow safefile.OpenRead and bounded strict-JSON parsing from the opened descriptor. Final and parent symlink redirection, group-readable inputs and oversize bundles are rejected; regression coverage pins those cases and the exact 32 KiB boundary.

PR checks:
- Native runtime/package [45233988541](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45233988541) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- Kubernetes contracts [45233988578](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45233988578) — **success**.
- Source/Privacy audit [45233988580](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45233988580) — **success**.

Post-merge Main checks:
- Native runtime/package [45234652978](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45234652978) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- Kubernetes contracts [45234652991](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45234652991) — **success**.
- Source/Privacy audit [45234653067](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45234653067) — **success**.

This defensive change closes no Single-Host qualification gate. The unchanged v0.2.0-dev.4-test.17 candidate remains bound to 28efa7518e171a618d4dcf9ff3aba58cddaf3296, reports immutable=false and unsigned assets, and cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd lifecycle, restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. HA/multi-host and Kubernetes Production remain deferred outside the first Native scope.

# Latest code handoff (2026-11-23, PR #268)

PR [#268](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/268) merged as [f73662f4](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/f73662f4e957cf0489319d34445715d17c626cd4) with no-follow safefile directory locking, parent-chain validation, regular-file/0600/owner checks and a parent-symlink regression test. PR Native, Kubernetes and Source/Privacy checks passed ([Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45220888940), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45220888882), [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45220889258)). Post-merge Main checks also passed ([Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45221411990), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45221412038), [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45221412406)); Native real-etcd passed while real-vm/PITR remain skipped.

This handoff closes no production gate. The old v0.2.0-dev.4-test.17 release remains non-immutable and unsigned, so a new candidate must be built from f73662f4 before live qualification. HA/multi-host and Kubernetes Production remain deferred outside the first Native Single-Host scope.
# Latest code handoff (2026-11-23, PR #266)

PR [#266](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/266) merged as [cdc929e8](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/cdc929e8651bef08ee4744edc234fa4c52f9ff35) with no-follow local lock handling, parent-chain validation, regular-file/0600/owner checks and final/parent symlink regression coverage. PR Native, Kubernetes and Source/Privacy checks passed ([Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45211017062), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45211016964), [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45211016962)). Post-merge Main checks also passed ([Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45212279490), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45212279129), [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45212279244)); Native real-etcd passed while real-vm/PITR remain skipped.

This handoff closes no production gate. The old v0.2.0-dev.4-test.17 release remains non-immutable and unsigned, so a new candidate must be built from cdc929e8 before live qualification. HA/multi-host and Kubernetes Production remain deferred outside the first Native Single-Host scope.
# Latest code handoff (2026-11-23, PR #264)

PR [#264](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/264) merged as [1b24e6cd](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/1b24e6cd7b0f38c13797f2ab161a609e2641ca48) with no-follow admin-certificate input and regression coverage for final and parent symlink paths. PR Native, Kubernetes and Source/Privacy checks passed ([Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45198552808), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45198553068), [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45198552768)). Post-merge Main checks also passed ([Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45199052283), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45199052324), [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45199052375)); Native real-etcd passed while real-vm/PITR remain skipped.

This handoff closes no production gate. The old v0.2.0-dev.4-test.17 release remains non-immutable and unsigned, so a new candidate must be built from 1b24e6cd before live qualification. HA/multi-host and Kubernetes Production remain deferred outside the first Native Single-Host scope.

# Latest code handoff (2026-11-23, PR #262)

PR [#262](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/262) merged as [b99d5b8d](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/b99d5b8d25b839f94fc1ed1e3c82cc658c74f4fe) with no-follow demo-archive verification and regression coverage for final and parent symlink paths. PR Native, Kubernetes and Source/Privacy checks passed ([Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45189154392), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45189154412), [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45189154242)). Post-merge Main checks also passed ([Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45189685437), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45189685472), [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45189685479)); Native real-etcd passed while real-vm/PITR remain skipped.

This handoff closes no production gate. The old v0.2.0-dev.4-test.17 release remains non-immutable and unsigned, so a new candidate must be built from b99d5b8d before live qualification. HA/multi-host and Kubernetes Production remain deferred outside the first Native Single-Host scope.

# Latest code handoff (2026-11-23, PR #260)

PR [#260](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/260) merged as [5cfd4726](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/5cfd47267648840f57d947e2bc9f14443e2bf2b2). Native `werft assess` inventory inputs now use no-follow regular-file access, with regression coverage for valid, final-symlink and parent-symlink paths. Required PR and post-merge Main checks are green: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45180128482), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45180128580) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45180128505); real-vm/PITR remain skipped.

This defensive input hardening does not close a Single-Host gate. The next candidate must be rebuilt from [5cfd4726](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/5cfd47267648840f57d947e2bc9f14443e2bf2b2). Fresh Ubuntu install/reinstall, Docker/etcd lifecycle and restart, backup/restore, upgrade/rollback, bounded load/soak, signed provenance/immutability and final Go/No-Go evidence remain open. HA, multi-host and Kubernetes Production remain deferred outside the first Native scope.

# Latest code handoff (2026-11-23, PR #257)

PR [#257](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/257) merged as [bafbf1e9](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/bafbf1e98d93490282117b36a26a89eb3f51581b). Native secret-directory reuse now uses no-follow, bounded manifest reads and enforces the expected regular 0400 manifest. A regression test covers a symlinked manifest. Required PR and post-merge Main checks are green: [Native](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45170406716), [Kubernetes](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45170406949) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45170407002); real-vm/PITR remain skipped.

This defensive hardening does not close a Single-Host gate. The next candidate must be rebuilt from [bafbf1e9](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/bafbf1e98d93490282117b36a26a89eb3f51581b). Fresh Ubuntu install/reinstall, Docker/etcd lifecycle and restart, backup/restore, upgrade/rollback, bounded load/soak, signed provenance/immutability and final Go/No-Go evidence remain open. HA, multi-host and Kubernetes Production remain deferred outside the first Native scope.

# Latest code handoff (2026-11-23, PR #255)

PR [#255](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/255) merged as [e1586312](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e15863120152e08e280c65e8d00b00d27c06ea61). The Native `apply DATEI.json` path now opens manifest inputs through `safefile.OpenRead`, rejecting final and parent symlink traversal before a mutating manifest is parsed. Regression coverage verifies a valid file and both symlink forms. Stdin input (`-`), strict JSON, size limits, API contracts and state schema are unchanged.

Post-merge Main checks:
- [Native runtime/package 45160914694](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45160914694) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- [Kubernetes contracts 45160914910](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45160914910) — **success**.
- [Source/Privacy audit 45160914778](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45160914778) — **success**.

No Single-Host qualification gate closed. The existing `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, reports `immutable=false` and unsigned assets, and cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd workload lifecycle, restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. Next handoff: build a new candidate from [e1586312](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e15863120152e08e280c65e8d00b00d27c06ea61) and use the existing ephemeral Ubuntu path when dispatch access is available.

# Latest code handoff (2026-11-23, PR #253)

PR [#253](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/253) merged as [39965f40](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/39965f40c5103e64cfe563da4d4631df9032fb6a). Native volume restore archive inputs now use `safefile.OpenRead`, rejecting final and parent symlink traversal before archive bytes are consumed. A focused regression covers a valid archive and a parent-symlink path. Archive format, restore state and authorization policy are unchanged.

Post-merge Main checks:
- [Native runtime/package 45151283506](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45151283506) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- [Kubernetes contracts 45151283604](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45151283604) — **success**.
- [Source/Privacy audit 45151283665](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45151283665) — **success**.

No Single-Host qualification gate closed. The existing `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, reports `immutable=false` and unsigned assets, and cannot evidence this newer Main commit. Fresh Ubuntu installation/deinstallation/reinstallation, Docker/etcd workload lifecycle, restart, local backup/restore, upgrade/rollback, bounded load/soak, signed provenance and final Go/No-Go remain open. Next handoff: build a new candidate from [39965f40](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/39965f40c5103e64cfe563da4d4631df9032fb6a) and use the existing ephemeral Ubuntu path when dispatch access is available.

## Latest code handoff (2026-11-23, PR #244)

PR [#244](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/244) merged as [6faf2fbe](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/6faf2fbe819ae7a0775d27727986bc02be07228e). Native ingress gateway credentials now use no-follow certificate/private-key reads, while edge TLS PEM loading is bounded and refuses final and parent symlinks. Regression tests cover valid pairs and symlinked certificate/key paths. This is defensive PKI hardening; no production gate is closed.

Exact PR checks:
- [Native PR 45120310439](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45120310439) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- [Kubernetes PR 45120310428](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45120310428) — **success**.
- [Source/Privacy PR 45120310459](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45120310459) — **success**.

Exact post-merge Main checks:
- [Native Main 45120597182](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45120597182) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- [Kubernetes Main 45120597181](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45120597181) — **success**.
- [Source/Privacy Main 45120597194](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45120597194) — **success**.

The roadmap remains **No-Go** until a new immutable candidate is built from [6faf2fbe](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/6faf2fbe819ae7a0775d27727986bc02be07228e) and the scoped live gates (fresh Ubuntu install, Docker/etcd workload lifecycle, restart, local backup/restore, single-host upgrade/rollback, bounded load/soak, signed artifacts/provenance and final Go/No-Go) are evidenced for that unchanged candidate. HA, multi-host and Kubernetes Production remain deferred outside the first Native scope.

## Latest code handoff (2026-11-23, PR #242)

PR [#242](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/242) merged as [485fcfd2](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/485fcfd2b9f53abc857dfe19d66e8741981aa864). Native certificate bundle/renew/install now opens CA and leaf certificate inputs through `safefile.OpenRead`, refusing final and parent symlinks and enforcing a bounded 1 MiB read. Regression tests cover both symlink forms. This is a defensive input-hardening change; no production qualification gate is closed.

Exact PR checks:
- [Native PR 45115171200](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45115171200) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- [Kubernetes PR 45115171140](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45115171140) — **success**.
- [Source/Privacy PR 45115171174](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45115171174) — **success**.

Exact post-merge Main checks:
- [Native Main 45115468629](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45115468629) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- [Kubernetes Main 45115468670](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45115468670) — **success**.
- [Source/Privacy Main 45115468624](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45115468624) — **success**.

The roadmap remains **No-Go** until a new immutable candidate is built from [485fcfd2](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/485fcfd2b9f53abc857dfe19d66e8741981aa864) and the scoped live gates (fresh Ubuntu install, Docker/etcd workload lifecycle, restart, local backup/restore, single-host upgrade/rollback, bounded load/soak, signed artifacts/provenance and final Go/No-Go) are evidenced for that unchanged candidate. HA, multi-host and Kubernetes Production remain deferred outside the first Native scope.

## Latest code handoff (2026-11-23, PR #239)

PR [#239](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/239) merged as [43bcfb46](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/43bcfb468680d976b181a5ca8a745d55bd1d63ff). Native backup inspect/restore inputs now use `safefile.OpenRead`, refusing final and parent symlinks and enforcing the bounded read after opening; regression tests cover the boundary. The corrected head passed the Native, Kubernetes and Source/Privacy checks.

Exact Main checks:
- [Native runtime/package 45108824975](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45108824975) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- [Kubernetes contracts/package 45108825010](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45108825010) — **success**.
- [Source/Privacy audit 45108824979](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45108824979) — **success**.

No qualification gate was closed. The current `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, reports `immutable=false` and unsigned assets, and remains `productionReady=false`/No-Go. The next candidate must be built from `43bcfb468680d976b181a5ca8a745d55bd1d63ff`; live installation, backup/restore, upgrade/rollback, bounded load/soak, signed provenance/immutability and final Go/No-Go remain open. The connector cannot dispatch `ci.yml`, so no live gate is implied.

# Masterplan traceability

## Latest code handoff (2026-11-23, PR #237)

PR [#237](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/237) merged as [6463c29d](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/6463c29de2a1bfcb6c9e7dbcfbfeae26585d427d). Native `werft release verify` now uses `safefile.OpenRead` for manifest, signature and public-key inputs, rejecting final/parent symlinks and enforcing the size limit after opening. Regression coverage protects both symlink forms and the limit.

Exact Main checks:
- [Native runtime/package 45103114622](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45103114622) — **success**; real-etcd **success**, real-vm/PITR **skipped**.
- [Kubernetes contracts/package 45103114692](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45103114692) — **success**.
- [Source/Privacy audit 45103114649](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45103114649) — **success**.

No qualification gate was closed. The current `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, reports `immutable=false` and unsigned assets, and remains `productionReady=false`/No-Go. The next candidate must be built from `6463c29de2a1bfcb6c9e7dbcfbfeae26585d427d`; live installation, backup/restore, upgrade/rollback, bounded load/soak, signed provenance/immutability and final Go/No-Go remain open. The connector cannot dispatch `ci.yml`, so no live gate is implied.

## Previous code handoff (2026-11-23, PR #230)

PR [#230](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/230) merged as [397e0ff](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/397e0ff6de39404f631aab92c12ed9719108c617). Native release verification now opens candidate packages through `safefile.OpenRead`, rejecting final symlinks, symlinked parent paths and non-regular files before hashing. Regression coverage protects both symlink shapes.

Exact PR checks passed: [Native runtime/package](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45085446362), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45085446302) and [source/privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45085446373). Real-etcd passed; real-VM and real-PITR were skipped. The first attempt's self-introduced formatting error was corrected before the final green checks. This is release-artifact path hardening only: `v0.2.0-dev.4-test.17` remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, `immutable=false` and unsigned, and no qualification gate was closed. Build the next candidate from `397e0ff6de39404f631aab92c12ed9719108c617` before live evidence can cover this fix.

## K20-001 — Review-Baseline und Ausführungspfade verifizieren

**partial**. Separate Alpha neu gebaut/getestet; private C#-DI nicht erneut ausgeführt.

## K20-002 — ADRs, Invarianten und Threat Model festlegen

**partial**. Architektur-/Threat-Grenzen dokumentiert, kein unabhängiger Review.

## K20-003 — Management auf .NET 10 LTS migrieren

**not-implemented-or-not-executed**. Externe/private Managementintegration nicht Teil dieser eigenständigen Codebasis; ursprüngliches Ziel offen.

## K20-004 — Native-Modul und versionierte Buildgrenzen anlegen

**partial**. Eigenes Go-Modul und Paket/CI vorhanden, Managementintegration fehlt.

## K20-005 — Versioniertes Runtime-Ressourcenmodell definieren

**partial**. Schema2 adds gateway ACLs, ordered heartbeats and restore receipts; explicit offline migration. Bounded model, no full ecosystem parity.

## K20-006 — etcd-State-Adapter und revisionssicheren Watch implementieren

**partial**. etcd-CAS über ein Stateobjekt; kein revisionssicherer Watch.

## K20-007 — Admission, Autorisierung und Idempotenz sichern

**partial**. Admin/Node/Gateway mTLS ACL and negative tests; still no tenant/workspace IAM or independent security review.

## K20-008 — Native-CLI für Apply, Status und Delete liefern

**partial**. CLI Apply/Status/Delete vorhanden; kein echtes Ubuntu-Gate.

## K20-009 — Einmaliges Enrollment und mTLS-Nodeidentität umsetzen

**partial**. Node join credentials plus offline-CA leaf renewal, atomic combined PEM install and real local TLS reload tests. No online enrollment service, full CA or multi-host rotation qualification.

## K20-010 — Agentprotokoll mit Allocation- und Epoch-Verträgen umsetzen

**partial**. Explicit state-schema2 dev.3/dev.4 protocol edge, tested with actual old/new agent executables and real mTLS; Docker/etcd fixtures. No general version guarantee.

## K20-011 — Durables Agentjournal und Replay entwickeln

**partial**. Journal/sequence durable replay and terminal-report rejection; real Docker/host recovery not qualified.

## K20-012 — Echten Container-Lifecycle über containerd integrieren

**not-implemented-or-not-executed**. Nicht implementiert bzw. nicht durchgeführt.

## K20-013 — Nodeinventar und Ressourcenreservierung modellieren

**partial**. Nodekapazität und Reservierungen; keine umfassende Hostdruckmessung.

## K20-014 — Deterministischen Scheduler mit atomarem Binding implementieren

**partial**. Reproduced/fixed stale-readiness retirement defect; lock-owned selective drain and CAS/scope tests. Real Raft/VM qualification remains absent.

## K20-015 — Level-basierten Reconciler und Revisionsstatus implementieren

**partial**. Periodischer Soll-/Ist-Abgleich; kein Watch-/vollständiger Controllervertrag.

## K20-016 — Löschsemantik, Tombstones und Ressourcen-GC absichern

**partial**. Stop/Deletion/Journal; historische State-/Tombstone-GC begrenzt.

## K20-017 — Lokalen CNI-Vertrag und Attachment-Cleanup implementieren

**not-implemented-or-not-executed**. Nicht implementiert bzw. nicht durchgeführt.

## K20-018 — Nodeübergreifendes Netz, IPAM und WireGuard qualifizieren

**partial**. WireGuard/routed Docker bridge preparation/apply code; no live mesh/MTU/firewall tests.

## K20-019 — Default-deny-Policies und Quarantäne einführen

**not-implemented-or-not-executed**. Nicht implementiert bzw. nicht durchgeführt.

## K20-020 — CoreDNS-Service-Discovery ohne Kubernetes anbinden

**partial**. CoreDNS zone generator and authenticated discovery API; no live CoreDNS/multi-node proof.

## K20-021 — Envoy-Ingress, TLS und reale Verkehrsprüfung integrieren

**partial**. Scoped Go HTTPS ingress with actual local TLS/HTTP route tests. Deliberate alternative to Envoy; no public DNS/VM, ACME, HA edge or traffic qualification.

## K20-022 — Versionierte Secretbereitstellung auf Allocations begrenzen

**partial**. AES-GCM-Versionen, Allocation-ACL und tmpfs-Staging; echte Mountqualifikation fehlt.

## K20-023 — Startup-, Readiness- und Liveness-Semantik testen

**partial**. Readiness freshness unified, repeated observations keep original timestamp; full startup/liveness policy remains incomplete.

## K20-024 — Rolling Update, Drain und Image-Rollback liefern

**partial**. Rolling Update, Drain/Rollback, Pause; reale VM-Gates fehlen.

## K20-025 — Native-RuntimeTarget und Hetzner-Provisionierung integrieren

**partial**. Standalone Hetzner HTTP adapter and intent journal; no live calls or ClusterPilot connector.

## K20-026 — Management-Outbox und Runtime-Statusprojektion implementieren

**not-implemented-or-not-executed**. Externe/private Managementintegration nicht Teil dieser eigenständigen Codebasis; ursprüngliches Ziel offen.

## K20-027 — Native-Workload- und Diagnoseansichten entwickeln

**partial**. Eigenes minimales Dashboard, nicht vollständige Management-UI.

## K20-028 — Management- und Runtime-Berechtigungen negativ prüfen

**partial**. Negative Admin/Node- und Scope-Tests; keine Management-/Multi-Tenant-IAM.

## K20-029 — Drei-Controller-HA und unabhängiges Bootstrap liefern

**partial**. Three-controller kits and install path with TLS etcd peers; no actual quorum tests.

## K20-030 — Metriken, Korrelation und Supportbundle integrieren

**partial**. Gebundene Metriken/Ereignisse, kein vollständiger Support-/Tracepfad.

## K20-031 — Partition- und Quorumverlustverhalten qualifizieren

**partial**. Konservativer Unknown-Zustand; kein echtes Quorum-/Partition-Gate.

## K20-032 — Backup/Restore mit neuer Recovery-Epoch umsetzen

**partial**. Encrypted config/file backups and pgBackRest isolated PITR adapter; real WAL replay test blocked by absent binaries. No full-site DR.

## K20-033 — Signierte Native-Releases und Lieferkettenevidenz aufbauen

**partial**. Paket/Quellcodechecks/Releaseblockade; keine Signaturen/Provenancefreigabe.

## K20-034 — Ubuntu-, RHEL- und root/sudo-Installationsprofile qualifizieren

**partial**. Ubuntu-Setupcode, keine tatsächliche Ubuntu-/RHEL-Qualifikation.

## K20-035 — N/N−1-Protokoll, Canary-Updates und sichere Migration testen

**partial**. Sequential signed worker updater, owned drain, scoped host verification, local Docker/HTTP smoke code, persisted observation/recovery. Command fixtures pass; actual Ubuntu/SSH/Docker and controller-wave qualification NOT done.

## K20-036 — Airgap-Bundle und Offline-Recovery qualifizieren

**not-implemented-or-not-executed**. Nicht implementiert bzw. nicht durchgeführt.

## K20-037 — Deterministischen Zustands- und Nachrichtensimulator erstellen

**partial**. Reale Prozesstests mit Protokollfixtures; kein vollständiger Zustandsraum-Simulator.

## K20-038 — Fault-Injection-Suite auf echten VMs ausführen

**not-implemented-or-not-executed**. Nicht implementiert bzw. nicht durchgeführt.

## K20-039 — Kapazitäts-, Latenz- und Betriebsvergleich messen

**not-implemented-or-not-executed**. Nicht implementiert bzw. nicht durchgeführt.

## K20-040 — Externen Sicherheitsreview mit Remediation abschließen

**not-implemented-or-not-executed**. Externer Review, Kundenarbeit oder Freigabeentscheidung; nicht durch Code erzeugt.

## K20-041 — Read-only Kubernetes-Migrationsassessor entwickeln

**partial**. Offline-JSON-Assessor ohne Werte; kein automatischer Import.

## K20-042 — Parallele Migration und Routing-Rollback proben

**not-implemented-or-not-executed**. Nicht implementiert bzw. nicht durchgeführt.

## K20-043 — Zehn Problemgespräche und zwei Designpartner validieren

**not-implemented-or-not-executed**. Externer Review, Kundenarbeit oder Freigabeentscheidung; nicht durch Code erzeugt.

## K20-044 — Begrenzten bezahlten Designpartner-Pilot durchführen

**not-implemented-or-not-executed**. Externer Review, Kundenarbeit oder Freigabeentscheidung; nicht durch Code erzeugt.

## K20-045 — Nodegebundene persistente Volumes als eigene Klasse ergänzen

**partial**. Node-bound persistent directories plus encrypted physical file archive/restore, IO locks and lost-ACK receipts. Real container/host/data-loss qualification absent.

## K20-046 — Unabhängige Writer-Fencing-Capability implementieren

**partial**. Native Patroni profile requires a watchdog; no real watchdog/fencing validation and no general orchestrator fencer.

## K20-047 — Einen CSI-Treiber vollständig qualifizieren

**partial**. Hetzner hcloud-csi 2.24.2 ist als enger Kandidat mit festem Chart-Digest,
k0s-Kubelet-Pfad und konservativer `Retain`-StorageClass ausgewählt. Sechs OCI-Index-
Digests und ein reproduzierbarer, hashgebundener Helm-Render sind geprüft. Signaturen,
Vulnerability-Clearance sowie reale Provision/Attach/Mount/Expansion/Failure/Backup/
Restore-Qualifikation fehlen. Ein statischer Fail-closed-Audit bindet RBAC, einen dedizierten
Node-ServiceAccount ohne automatischen Token-Mount, privilegierten Node-Treiber, HostPaths
und MountPropagation. `RuntimeDefault` ist auf Pod-Ebene für die nicht privilegierten
Container gebunden; der privilegierte Node-Treiber bleibt eine explizite Ausnahme.
Die immutable linux/amd64 Manifest-/Config-Kette ist zusätzlich geprüft: Alle sechs
Images verwenden explizit oder implizit root, und das Upstream-Chart bietet keine
SecurityContext-Werte je Container. Pod-weites `runAsNonRoot` bleibt deshalb bewusst
blockiert. Ein Post-Renderer akzeptiert nur den exakten geprüften Eingangs-Hash, macht
alle Root-Identitäten explizit und erzwingt für die sieben nicht privilegierten
Containerinstanzen `allowPrivilegeEscalation: false`, den Drop aller Capabilities und
`RuntimeDefault` auf Container-Ebene. Der privilegierte Node-Treiber bleibt die eng
gebundene Ausnahme. Alle acht gerenderten Container-Instanzen besitzen fail-closed
geprüfte CPU-/Memory-Requests und -Limits als konservative Startbudgets. Deren Eignung
ist nicht gemessen; echte Last-, Soak- und Laufzeittests sowie non-root-fähige
Container-Identitäten bleiben offen. Keine Produktionsfreigabe.

## K20-048 — Ein Stateful-Profil mit Replikation und Restore freigeben

**partial**. Native PostgreSQL17/Patroni4 synchronous HA profile and pgBackRest PITR adapter implemented; no actual database/HA/replay qualification.

## K20-049 — Jobs und CronJobs mit expliziter Retry-Semantik entwickeln

**not-implemented-or-not-executed**. Nicht implementiert bzw. nicht durchgeführt.

## K20-050 — Regelbasiertes App- und Node-Autoscaling ergänzen

**not-implemented-or-not-executed**. Nicht implementiert bzw. nicht durchgeführt.

## K20-051 — Ein GPU-Workloadprofil qualifizieren

**not-implemented-or-not-executed**. Nicht implementiert bzw. nicht durchgeführt.

## K20-052 — Enge GA anhand der Freigabegates entscheiden

**not-implemented-or-not-executed**. Externer Review, Kundenarbeit oder Freigabeentscheidung; nicht durch Code erzeugt.



## Latest code handoff (2026-11-21)

PR #160 is merged at [a04b0b4](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/a04b0b4c9db7f4f0aa5e408446b45cb5fe25dd1a). It hardens the Kubernetes-manager plan parser against valid non-object JSON and adds a regression test for the stable fail-closed response. This does not alter either component version, the immutable test17 candidate, or any production gate. Post-merge required checks passed; the privileged live jobs remain skipped. The next evidence-bearing step is an expressly authorized disposable Ubuntu/k0s run, not another readiness claim.


## Latest code handoff (2026-11-21, PR #162)

PR #162 merged at [2ad8daeb](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/2ad8daebed99f8ea2b6735f9f626e500666cd694). It hardens Kubernetes-manager wrapper resolution against incomplete Python package trees and adds a regression test for a missing package marker. Required automated checks passed; privileged real-VM/PITR jobs remain skipped. This does not alter component versions, the immutable test17 candidate, or any production qualification gate. The next evidence-bearing step remains an expressly authorized disposable Ubuntu/k0s run.
## Latest code handoff (2026-11-21, PR #164)

PR #164 merged at [552a9aeb](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/552a9aeb46097d703300475ff21c87ecbffa282c). The Kubernetes conformance evidence parser now validates archived `serverversion.json` and `gitVersion` before comparison, returning stable blocked reasons for malformed evidence. Post-merge automated checks passed; real-VM/PITR remain skipped because no authorized disposable lab is configured. Test17 is unchanged and `productionReady=false` remains the honest status. The next evidence-bearing step is a new immutable candidate from this package-bearing main commit, followed by an expressly authorized disposable Ubuntu/k0s run.

## Code handoff — PR #166 (2026-11-21)

PR [#166](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/166) merged at [e88b667](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e88b6679829be356710cc88a35e090093054ec8b). The Kubernetes evidence verifier now fails closed for malformed top-level and nested SBOM, vulnerability-scan and provenance documents, with regression tests and green post-merge checks.

The next evidence step is a new immutable candidate built from `e88b667`. The existing `v0.2.0-dev.4-test.17` candidate remains unchanged and unqualified. Live Ubuntu/k0s, recovery, HA, load/soak, supply-chain signing/provenance and independent-review gates remain open until reproduced on authorized disposable infrastructure.

## Code handoff — PR #168 (2026-11-21)

PR [#168](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/168) merged at [7b1408a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/7b1408a38f830405af52da47143cffa6058068c9). The Kubernetes evidence verifier now fails closed when the trust-policy `keys` inventory is null, empty or not a list, with regression coverage for the stable `TRUST_KEYS_REQUIRED` result.

The next evidence step is a new immutable candidate built from `7b1408a`. The existing `v0.2.0-dev.4-test.17` candidate remains unchanged and unqualified. Live Ubuntu/k0s, recovery, HA, load/soak, signed supply-chain provenance and independent-review gates remain open until reproduced on authorized disposable infrastructure.

## Code handoff — PR #170 (2026-11-21)

PR [#170](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/170) merged at [289c0f2](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/289c0f2c37e4ce011e2c1c4827a2646915c3b340). The Kubernetes evidence verifier now fails closed when signed environment identities are not non-empty strings, with regression coverage for `EVIDENCE_IDENTITIES_INVALID`.

The next evidence step is a new immutable candidate built from `289c0f2`. The existing `v0.2.0-dev.4-test.17` candidate remains unchanged and unqualified. Live Ubuntu/k0s, recovery, HA, load/soak, signed supply-chain provenance and independent-review gates remain open until reproduced on authorized disposable infrastructure.


## Code handoff — PR #172 (2026-11-21)

[PR #172](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/172) merged as [77bdc1d](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/77bdc1d1af128f5c98fefec3f6720d74df01b3d7). The Kubernetes evidence verifier now fails closed when trust-policy key roles or organization metadata are not non-empty strings, preserving the stable `TRUST_KEY_INVALID` reason. Two regression tests cover malformed roles and organization values before gate authorization and trust-separation checks.

Exact post-merge checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44959520639), [Native runtime/package](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44959520655), [source/privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44959520708) and [private alpha audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44959717872). This is a code-quality/security-boundary handoff only: the immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, `productionReady=false`, and no live qualification gate was closed.


## Code handoff — PR #174 (2026-11-22)

[PR #174](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/174) merged as [0245997](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/0245997861b9eb663f261cf0d7bcc5623c4627e1). The Kubernetes supply-chain evidence verifier now rejects non-object entries in CycloneDX SBOM component arrays with stable `SBOM_COMPONENT_INVALID` handling and regression coverage.

Exact post-merge checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44964222806), [Native runtime/package](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44964222823), [source/privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44964222792) and [private alpha audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44964385448). This is a code-quality/security-boundary handoff only: the immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, `productionReady=false`, and no live qualification gate was closed.


## Code handoff — PR #176 (2026-11-22)

[PR #176](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/176) merged as [33d8780](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/33d87805b952fcfff1b98ff43e18a60cb041db32). The Kubernetes Trivy-v2 evidence verifier now fails closed for empty or whitespace-only result targets with stable `VULNERABILITY_RESULT_INVALID` handling and regression coverage. Nullable `Vulnerabilities` fields remain supported.

Exact post-merge checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44969159822), [Native runtime/package](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44969159864), [source/privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44969159804) and [private alpha audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44969356902). This is a code-quality/security-boundary handoff only: the immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, `productionReady=false`, and no live qualification gate was closed.

## Code handoff — PR #179 (2026-11-22)

[PR #179](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/179) merged as [6b44496](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/6b44496ed69a0feb25e11e2ba0ea358802dc8945). The Kubernetes Trivy-v2 evidence verifier now accepts only a list or explicit null for each `Vulnerabilities` inventory; boolean, numeric and other scalar values fail closed with stable `VULNERABILITY_RESULT_INVALID` handling. Regression coverage protects the boolean case while preserving nullable Trivy output.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44973221312), [Native runtime/package](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44973221342) and [source/privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44973221313); real-VM and real-PITR remained skipped. This is a code-quality/security-boundary handoff only: the immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, `productionReady=false`, and no live qualification gate was closed.



## Code handoff — PR #181 (2026-11-22)

[PR #181](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/181) merged at [f38d33c](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/f38d33c77394d321ec8229033dda5e48299d16cf). The Kubernetes CycloneDX evidence verifier now requires every component entry to contain a non-empty string `name`; empty or malformed entries fail closed with stable `SBOM_COMPONENT_INVALID` handling. A regression test protects the empty-object path.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44982393959), [Native runtime/package, including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44982393878) and [source/privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44982393890). Real-VM and real-PITR jobs were skipped because no authorized disposable lab is configured.

This is a code-quality/security-boundary handoff only. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false`, the decision remains `no-go`, and no live qualification gate was closed. A new immutable candidate is required before any live evidence can cover this merge.

## Code handoff — PR #183 (2026-11-22)

[PR #183](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/183) merged as [8c0bc4a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/8c0bc4aa21575891eb782ad6943bfe42c24cb4d6). The Kubernetes Trivy-v2 evidence verifier now requires each LOW/MEDIUM finding to carry a non-empty string `VulnerabilityID`; malformed findings fail closed with stable `VULNERABILITY_FINDING_INVALID` handling. A regression test protects a nameless LOW finding.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44986729213), [Native runtime/package, including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44986729235) and [source/privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44986729267). Real-VM and real-PITR jobs were skipped because no authorized disposable lab is configured.

This is a code-quality/security-boundary handoff only. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false`, the decision remains `no-go`, and no live qualification gate was closed. A new immutable candidate is required before live evidence can cover this merge.

## Code handoff — PR #185 (2026-11-22)

[PR #185](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/185) merged as [3cfe2e9](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/3cfe2e9f25b68cce70a8e9684d8dd4dd957c8fa8). The Kubernetes release-candidate verifier now requires `sourceRepository` to be a canonical public GitHub repository URL, with an optional `.git` suffix; truncated identities fail closed with stable `SOURCE_REPOSITORY_INVALID` handling. A regression test protects the malformed URL path.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44991036663), [Native runtime/package, including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44991036674) and [source/privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44991036662). Real-VM and real-PITR jobs were skipped because no authorized disposable lab is configured.

This is a code-quality/security-boundary handoff only. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false`, the decision remains `no-go`, and no live qualification gate was closed. A new immutable candidate is required before live evidence can cover this merge.

## Code handoff — PR #187 (2026-11-22)

[PR #187](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/187) merged at [1954916](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/19549167b5a18c1e741d1603aaa990a67e5bbb11). The Kubernetes SLSA-provenance parser now validates every `resolvedDependencies` material: URI must be a non-empty string, the digest object must be non-empty, and every digest value must be a non-empty string. Malformed materials fail closed with `PROVENANCE_DEPENDENCIES_INVALID`; a regression test covers empty URI/digest data.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44995447185), [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44995447134) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/44995447123). Real-VM and real-PITR were skipped because no authorized disposable lab is configured.

This is a fail-closed evidence-shape hardening only. It does not establish signed provenance, vulnerability clearance or production qualification. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false` and the decision remains `no-go`. Authorized disposable Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.


## Code handoff — PR #189 (2026-11-22)

[PR #189](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/189) merged at [93b0cb3](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/93b0cb3672cd6889114e2e6f7b5e358057979fdf). The Kubernetes evidence verifier now rejects whitespace-only `builderId` values with stable `BUILD_IDENTITY_REQUIRED` handling; a regression test protects the fail-closed identity boundary.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45000512976), [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45000512956) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45000512896). Real-VM and real-PITR were skipped because no authorized disposable lab is configured.

This is a narrow evidence-shape hardening only. It does not establish provenance, live qualification or production readiness. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false` and the decision remains `no-go`. Authorized disposable Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.


## Code handoff — PR #191 (2026-11-22)

[PR #191](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/191) merged at [94b5110](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/94b51103edeaf16e1e381e5acac4232bf2ac58cc). The Kubernetes SLSA-provenance parser now rejects empty or whitespace-only digest keys in `resolvedDependencies` entries with stable `PROVENANCE_DEPENDENCIES_INVALID` handling; a regression test covers the malformed digest-key shape.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45004517185), [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45004517149) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45004517249). Real-VM and real-PITR were skipped because no authorized disposable lab is configured.

This is a narrow evidence-shape hardening only. It does not establish signed provenance, live qualification or production readiness. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false` and the decision remains `no-go`. Authorized disposable Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.


## Code handoff — PR #193 (2026-11-22)

[PR #193](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/193) merged at [e660826](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e66082608f67f4f51d996f86afc1ce94652b455d). The Kubernetes evidence verifier now rejects candidate `builderId` values with leading or trailing whitespace using the stable `BUILD_IDENTITY_REQUIRED` contract; a regression test covers the non-canonical identity shape.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45009520825), [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45009520832) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45009520854). Real-VM and real-PITR were skipped because no authorized disposable lab is configured.

This is a narrow evidence-identity hardening only. It does not establish signed provenance, live qualification or production readiness. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false` and the decision remains `no-go`. Authorized disposable Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.


## Code handoff — PR #195 (2026-11-22)

[PR #195](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/195) merged at [c587354](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/c58735426626ee71dc9755fc3a38a6c7edb6c740). The Kubernetes evidence verifier now requires trust-policy `organization` identifiers to be non-empty and canonically free of leading or trailing whitespace; malformed identities fail closed with `TRUST_KEY_INVALID`. A regression test covers the boundary.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45014532273), [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45014532243) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45014532236). Real-VM and real-PITR were skipped because no authorized disposable lab is configured.

This is a narrow trust-identity hardening only. It does not establish signed provenance, live qualification or production readiness. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false` and the decision remains `no-go`. Authorized disposable Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.


## Code handoff — PR #197 (2026-11-22)

[PR #197](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/197) merged at [71f1dfd](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/71f1dfddc2be51ad6a1c54371cac4339c9910167). The production-tracker validator now requires non-empty string lists for `nextAction.blockers`, `nextAction.successCriteria` and every workstream's `requiredGateFamilies`; the previous empty-list `all([])` acceptance is closed with regression tests.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45019865245), [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45019865193) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45019865239). Real-VM and real-PITR were skipped because no authorized disposable lab is configured.

This is a narrow release-tracker validation hardening only. It does not establish live qualification or production readiness. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false` and the decision remains `no-go`. Authorized disposable Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.

## Code handoff — PR #199 (2026-11-22)

[PR #199](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/199) merged at [f532b26](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/f532b264a9f8bcc20ce26bfe2da6e4ab4debcc9d). The production-tracker validator now rejects empty or whitespace-only decision evidence lists, rollback contracts, next-action evidence strings and gate-family strings. Blocked workstreams also reject scalar, object or blank-entry blocker fields with stable `TRACKER_BLOCKERS_INVALID` handling; regression tests cover the malformed shapes.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45025092826), [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45025092830) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45025092833). Real-VM and real-PITR remain skipped because no authorized disposable lab is configured.

This is a narrow release-tracker validation hardening only. It does not establish live qualification or production readiness. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false` and the decision remains `no-go`. Authorized disposable Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.

## Code handoff — PR #201 (2026-11-22)

[PR #201](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/201) merged at [a768d0e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/a768d0e304bc7c28ca8f3da7732a179e504001e6). The production-tracker validator now requires non-empty `nextAction.summary` and `nextAction.nextStep` strings, with regression coverage for missing actionable text. This closes a fail-open shape where a blocked release handoff could omit the operator-facing next step.

Exact PR checks passed: [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45029736383), [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45029736359) and [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45029736350). Real-VM and real-PITR remain skipped because no authorized disposable lab is configured.

This is a narrow release-tracker validation hardening only. It does not establish live qualification or production readiness. The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`; `productionReady=false` and the decision remains `no-go`. Authorized disposable Ubuntu/k0s installation, upgrade/rollback, backup/restore, HA/partition, load/soak, signed provenance and independent review remain open.

## Code handoff — PR #209 (2026-11-22)

[PR #209](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/209) merged at [fe052af](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/fe052af52ab80509f325b9ebee8338649f49ecdd). The Native API mTLS identity boundary now uses the injected UTC clock for certificate validity, with regression coverage for an out-of-window certificate. Exact PR checks passed: [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45042904516), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45042904485) and [Source/Privacy publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45042904486); real-VM and real-PITR remain skipped. This is a code-quality/security-boundary handoff only; the immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, `productionReady=false`, and no live qualification gate was closed. The next evidence step is a new immutable candidate from `fe052af52ab80509f325b9ebee8338649f49ecdd`, followed by the scoped Ubuntu single-host run and remaining backup/restore, upgrade/rollback, bounded soak and signing gates.


## Code handoff — PR #211 (2026-11-22)

[PR #211](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/211) merged as [0a785a8](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/0a785a85435c6796a34cadd24d66e7c1256f553c). The ingress Gateway now evaluates edge TLS leaf validity through its injected clock, with regression coverage for an out-of-window certificate. Exact PR checks passed: [Native test and real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45046437255), [contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45046437247) and [publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45046437285); real-VM and real-PITR were skipped. This is a code-quality/security-boundary handoff only; the immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, `productionReady=false`, and no live qualification gate was closed. The next evidence step is a new immutable candidate from `0a785a85435c6796a34cadd24d66e7c1256f553c`, followed by the scoped Ubuntu single-host run and remaining backup/restore, upgrade/rollback, bounded soak and signing gates.


## Code handoff — PR #213 (2026-11-22)

[PR #213](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/213) merged as [ea83bb6](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/ea83bb618edd82586a269930f388a66e04ade566). The Native agent now restores the allocation ID when an engine returns a zero report on failure, with regression coverage for the strict heartbeat identity contract. Exact PR checks passed: [Native test and real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45051874344), [contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45051874104) and [publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45051874099); real-VM and real-PITR were skipped. This is a code-quality/reliability handoff only; the immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, `productionReady=false`, and no live qualification gate was closed. The next evidence step is a new immutable candidate from `ea83bb618edd82586a269930f388a66e04ade566`, followed by the scoped Ubuntu single-host run and remaining backup/restore, upgrade/rollback, bounded soak and signing gates.

## Latest code handoff — PR #246 (2026-11-23)

PR [#246](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/246) merged as [7154c11](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/7154c11c58ec2b77c839b0ec1dd8745c630756e2). The privileged Native `node bundle` path now reads the authority certificate and issuing private key through bounded, no-follow file handling. Private keys require a regular file with mode 0600; final and parent symlinks, oversized inputs and permissive key modes are rejected. Regression coverage is in `internal/setup/setup_test.go`.

Exact PR checks passed: [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45126994589), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45126994424) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45126994355). Post-merge Main checks also passed: [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45127397668), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45127397549) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45127397616). Real-VM and real-PITR remained skipped; no live qualification gate was closed.

The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, with `productionReady=false`; its release metadata is not immutable and its assets are unsigned. A new candidate must be built from [7154c11c58ec2b77c839b0ec1dd8745c630756e2](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/7154c11c58ec2b77c839b0ec1dd8745c630756e2) before these Native changes can be covered by live installation, backup/restore, upgrade/rollback or load/soak evidence. The decision remains `no-go`.


## Latest code handoff — PR #248 (2026-11-23)

PR [#248](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/248) merged as [5c564ac](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/5c564acb4972041bc3a9e3733404cc356594b4e7). Native vault key creation and logical/schema/volume backup outputs now use `safefile.CreateExclusive`: parent-chain validation, exclusive no-follow creation, regular-file verification and exact permissions prevent final or parent symlink redirection. Regression tests cover valid creation, existing destinations, final symlinks and parent symlinks.

Exact PR checks passed: [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45134771753), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45134771842) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45134771745). Post-merge Main checks passed: [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45135169259), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45135169243) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45135169232). Real-VM and real-PITR remain skipped; no live qualification gate was closed.

The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, with `productionReady=false`; its release metadata is not immutable and its assets are unsigned. A new candidate must be built from [5c564acb4972041bc3a9e3733404cc356594b4e7](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/5c564acb4972041bc3a9e3733404cc356594b4e7) before this hardening can be covered by live installation, backup/restore, upgrade/rollback or load/soak evidence. The decision remains `no-go`.


## Latest code handoff — PR #251 (2026-11-23)

PR [#251](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/251) merged as [e0bc69a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e0bc69abf0793b7fbae20301f09be97fc706ace6). Existing Native vault key reads now use `safefile.OpenRead`, so final and parent symlink traversal fails closed while the 32-byte/private-mode contract remains enforced. A regression test creates a valid key behind a symlinked parent and verifies rejection.

Exact PR checks passed: [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45142398350), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45142398485) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45142398600). Post-merge Main checks passed: [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45142835351), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45142834906) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45142834912). Real-VM and real-PITR remain skipped; no live qualification gate was closed.

The immutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, with `productionReady=false`; its release metadata is not immutable and its assets are unsigned. A new candidate must be built from [e0bc69a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e0bc69abf0793b7fbae20301f09be97fc706ace6) before this Native hardening can be covered by live installation, backup/restore, upgrade/rollback or load/soak evidence. The decision remains `no-go`.

## Code handoff — PR #299 (2026-11-24)

[PR #299](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/299) merged as [b6ad0aa](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/b6ad0aa1baf034407b15be7b194eed476b5a2195). The Native backup CLI now validates the destination before loading or creating the separate backup key. Invalid, colliding, or already-existing destinations therefore fail closed without leaving orphaned key material; regression coverage is in `internal/cli/backup_test.go`.

Exact PR checks passed: [Native runtime/package including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45408696336), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45408696528) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45408696330). Real-VM and real-PITR were skipped; no live single-host production gate closed.

The mutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, with `productionReady=false`; its release metadata is not immutable and its assets are unsigned. A new immutable candidate must be built from [b6ad0aa](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/b6ad0aa1baf034407b15be7b194eed476b5a2195) before live installation, backup/restore, upgrade/rollback or load/soak evidence can cover this hardening. The decision remains `no-go`.


## Native single-host release handoff — PR #301 (2026-11-24)

[PR #301](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/301) merged as [88daa16](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/88daa16106e73724a6c7b5ad51436aa123b932c). The Native `volume backup` command now performs a fail-closed output preflight before key creation, preventing orphan encryption keys when an operator reuses an existing or symlinked archive path. Regression coverage is in `internal/cli/volume_archive_test.go`.

The PR's Native/real-etcd, Kubernetes contract and Source/Privacy/publication checks passed; real-VM and real-PITR remained skipped. This is a reliability/security hardening handoff, not a production-gate closure. The next release step is to rebuild one immutable candidate from commit `88daa16106e73724a6c7b5ad51436aa123b932c6`, run the existing Ubuntu 24.04 real-vm job and collect same-candidate installation, backup/restore, upgrade/rollback, bounded load/soak and signed-provenance evidence. HA, multi-host and Kubernetes-production remain deferred.


## Native single-host release handoff — PR #303 (2026-11-24)

[PR #303](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/303) merged as [76f6656](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/76f6656ce4c21c67f203f50ad467417fa65835a1). The Native `schema migrate` command now performs a fail-closed destination preflight before key creation and migration, preventing orphan key material and non-persistable migration work when an operator reuses an existing or symlinked backup path. Regression coverage is in `internal/cli/schema_test.go`.

The PR's Native/real-etcd, Kubernetes contract and Source/Privacy/publication checks passed; real-VM and real-PITR remained skipped. This is a reliability/security hardening handoff, not a production-gate closure. The next release step is to rebuild one immutable candidate from commit `76f6656ce4c21c67f203f50ad467417fa65835a1`, run the existing Ubuntu 24.04 real-vm job and collect same-candidate installation, backup/restore, upgrade/rollback, bounded load/soak and signed-provenance evidence. HA, multi-host and Kubernetes-production remain deferred.


## Latest code handoff — PR #310 (2026-11-24)

[PR #310](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/310) merged as [6892578](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/689257882c58acb511d9e4be106e20ea88f18fe8). The privileged secret CLI now rejects extra arguments: `secret list` requires no operands, while `secret put` rejects positional leftovers before reading the private input or loading cluster configuration. Regression coverage is in [internal/cli/cli_test.go](https://github.com/JossefMo1/Werftkern_Kubernetes/blob/689257882c58acb511d9e4be106e20ea88f18fe8/internal/cli/cli_test.go).

Exact PR checks passed: [Native test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45464556202/job/138695864774), [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45464556202/job/138695864389), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45464555873/job/138695855480) and [Source/Privacy publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45464556095/job/138695854545). [real-vm](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45464556202/job/138697069149) and [real-PITR](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45464556202/job/138697277903) were skipped; no live Single-Host production gate closed.

The mutable [v0.2.0-dev.4-test.17 candidate](https://github.com/JossefMo1/Werftkern_Kubernetes/releases/tag/v0.2.0-dev.4-test.17) remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, with `immutable=false` and unsigned assets. A new immutable candidate must be built from `689257882c58acb511d9e4be106e20ea88f18fe8` before this hardening can be covered by live installation, backup/restore, upgrade/rollback or load/soak evidence. `productionReady=false`; the decision remains `no-go`. HA, multi-host and Kubernetes-production remain deferred.


## Native single-host release handoff — PR #313 (2026-11-24)

PR [#313](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/313) merged as [02307049](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/02307049c72fc07b0d96926a81a7ce54a6963559). The privileged `backup` command now rejects unexpected positional arguments before key loading, state access or output mutation; regression coverage was added. The corrected PR checks and post-merge Main checks passed for Native, real-etcd, contracts and Source/Privacy. Real-VM and real-PITR remained skipped, so no Single-Host production gate closed. Build the next immutable candidate from `02307049c72fc07b0d96926a81a7ce54a6963559` and keep the decision no-go until same-candidate installation, backup/restore, upgrade/rollback, bounded soak, signing and maintainer approval are evidenced.


## Native CLI release handoff — PR #315 (2026-11-24)

[PR #315](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/315) merged as [22aacc9](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/22aacc9082832c5debdfd6d4753af5e627a7f8c8). The privileged Native `control` and `agent` daemon entry points now reject unexpected positional arguments immediately after flag parsing, before configuration, lock, mTLS, etcd or Docker access. Regression coverage is in [internal/cli/cli_test.go](https://github.com/JossefMo1/Werftkern_Kubernetes/blob/22aacc9082832c5debdfd6d4753af5e627a7f8c8/internal/cli/cli_test.go).

PR checks passed: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45485407944/job/138769338557), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45485408137/job/138769338289) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45485407967/job/138769338136). Post-merge Main checks also passed: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45485924593/job/138771150701), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45485924592/job/138771153651) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45485924586/job/138771150000). Real-vm and real-PITR were skipped; no Single-Host production gate closed.

The mutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, with `immutable=false` and unsigned assets. Build the next immutable candidate from `22aacc9082832c5debdfd6d4753af5e627a7f8c8`; `productionReady=false` and the decision remains `no-go`. HA, multi-host and Kubernetes-production remain deferred.

## Native CLI argument hardening — PR #318 (2026-11-24)

[PR #318](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/318) merged as [dd94bb4](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/dd94bb41f4264b0b463d522d282050c646b52e5c). Native `wait`, `dashboard`, `status`, `tunnel`, `demo` and `node bundle` now reject unexpected positional arguments immediately after flag parsing, before configuration, metadata, network or workload access. Negative regression coverage is in [internal/cli/cli_test.go](https://github.com/JossefMo1/Werftkern_Kubernetes/blob/dd94bb41f4264b0b463d522d282050c646b52e5c/internal/cli/cli_test.go).

PR checks passed: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45495534346/job/138804884945), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45495534341/job/138804884632) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45495534555/job/138804889721). Post-merge Main checks passed: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45495995923/job/138806524918), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45495995874/job/138806524314) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45495995860/job/138806524987). Real-vm and real-PITR remained skipped; no Single-Host production gate closed.

The mutable `v0.2.0-dev.4-test.17` candidate remains bound to `28efa7518e171a618d4dcf9ff3aba58cddaf3296`, with `immutable=false` and unsigned assets. Build the next immutable candidate from `dd94bb41f4264b0b463d522d282050c646b52e5c`; `productionReady=false` and the decision remains `no-go`. HA, multi-host and Kubernetes-production remain deferred.

## Latest Native hardening handoff — PR #405 (2026-11-26)

PR [#405](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/405) merged as [6ce5423e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/6ce5423ef2a848e64a69387610f99d20ba4a607e). Worker setup readiness now requires an authenticated `/v1/health` response with the expected cluster identity, `ready` status and state schema; a local positive-revision journal is no longer sufficient. Regression tests cover wrong cluster, status and schema.

Exact PR checks passed: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45853993836), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45853993755) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45853993732). `real-vm` and `real-PITR` were skipped, so no Single-Host production gate was closed.

Next release work remains bound to a new immutable candidate built from the current Main handoff. The old `v0.2.0-dev.4-test.17` candidate is not immutable and its assets are unsigned. Backup/restore, upgrade/rollback, load/soak, signed provenance, maintainer feedback and Go/No-Go remain open. `productionReady=false`; the production decision remains `no-go`. HA, multi-host and Kubernetes-production remain deferred.


## Latest runtime hardening handoff — PR #408 (2026-11-26)

PR [#408](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/408) merged as [cc0c5b5e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/cc0c5b5e835712b819ec227c5d6ca4d7094467ee). Durable Native agent journal records are validated fail-closed before startup and before persistence, covering allocation identity, node ownership, desired/phase values, port bounds, timestamps, resource specification and map-key consistency.

Exact PR checks passed: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45856235848), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45856235446) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45856235860). real-vm and real-PITR were skipped; no Single-Host production gate closed.

The old v0.2.0-dev.4-test.17 candidate remains non-immutable and unsigned, so a new immutable candidate is required from [cc0c5b5e](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/cc0c5b5e835712b819ec227c5d6ca4d7094467ee) before live installation, backup/restore, upgrade/rollback or load/soak evidence can cover this hardening. productionReady remains false and Go/No-Go remains no-go. HA, multi-host and Kubernetes-production remain deferred.


## Latest persistence hardening handoff — PR #410 (2026-11-26)

PR [#410](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/410) merged as [247dd11a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/247dd11a32cfbedd7fb4f7f056b49f0f672e2144). Native etcd state reads now use the strict JSON contract and reject unknown persisted fields before inventory validation or reconciliation. The first fixture attempt failed compile because the JSON string was not escaped; corrected commit 998bef39 passed.

Corrected checks: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45863201801), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45863201851) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45863201751). real-vm and real-PITR were skipped; no Single-Host production gate closed.

The old v0.2.0-dev.4-test.17 candidate remains non-immutable and unsigned, so a new immutable candidate is required from [247dd11a](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/247dd11a32cfbedd7fb4f7f056b49f0f672e2144) before live installation, backup/restore, upgrade/rollback or load/soak evidence can cover this hardening. productionReady remains false and Go/No-Go remains no-go. HA, multi-host and Kubernetes-production remain deferred.



## Native single-host release handoff — PR #412 (2026-11-26)

PR [#412](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/412) merged as [`1f722497`](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/1f722497196366881136689d6dad30659abb22e8). Docker cluster identities are now validated before Docker API negotiation and before the name prefix slices the identifier; malformed values fail closed with `CLUSTER_ID_INVALID`, with a regression test proving no Docker adapter call occurs.

The exact PR checks passed: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45871614939), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45871614507) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45871614434). `real-vm` and `real-PITR` were skipped, so this handoff closes no live Single-Host production gate.

The next release step is to rebuild one immutable candidate from `1f722497196366881136689d6dad30659abb22e8` and run the authorized Ubuntu 24.04 real-vm path, then collect same-candidate installation, backup/restore, upgrade/rollback, bounded load/soak and signed-provenance evidence. HA, multi-host and Kubernetes-production remain deferred.


## Native single-host release handoff — PR #414 (2026-11-26)

PR [#414](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/414) merged as [`940682d8`](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/940682d868cce16e77bc4f6549c2bd14e6e25b3c). The selected node and an optional workload node selector must now agree in both the agent assignment boundary and persisted inventory validation; otherwise reconciliation fails closed. Regression coverage was added for each boundary.

The exact PR checks passed: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45879376876), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45879376935) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45879377042). `real-vm` and `real-PITR` were skipped, so this handoff closes no live Single-Host production gate.

The next release step is to rebuild one immutable candidate from `940682d868cce16e77bc4f6549c2bd14e6e25b3c` and run the authorized Ubuntu 24.04 real-vm path, then collect same-candidate installation, backup/restore, upgrade/rollback, bounded load/soak and signed-provenance evidence. HA, multi-host and Kubernetes-production remain deferred.


## Native single-host release handoff — PR #429 (2026-11-27)

[PR #429](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/429) merged as [6cb1436f](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/6cb1436fc5bf458defeb8260bc75901ae3e96599). The Native werft setup --bundle path now writes the private worker join bundle before control-plane node registration, preventing orphaned node records when local persistence fails. Regression tests verify ordering and fail-closed behavior.

Corrected checks passed: [Native/runtime including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45925849361), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45925849407) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45925849350). The first native attempt failed only because its write-failure fixture allowed parent creation; that fixture was corrected and the successful run is the evidence of record. Real-VM and real-PITR remain skipped; this hardening closes no live production gate.

The next step is to build a fresh immutable candidate from `6cb1436fc5bf458defeb8260bc75901ae3e96599`, run the authorized Ubuntu 24.04 real-vm path and collect same-candidate installation, backup/restore, upgrade/rollback, bounded load/soak and signed-provenance evidence. HA, multi-host and Kubernetes-production remain deferred.

## Native single-host release handoff — PR #431 (2026-11-27)

[PR #431](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/431) merged as [e42ee2a1](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e42ee2a1f9aff03abc6a7b23d130e4d74554f22c). The Native join-bundle path now creates the private output exclusively and refuses existing destinations or symlinks before node registration. This closes a concrete credential-overwrite/idempotency risk while keeping registration fail-closed.

Exact PR checks passed: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45931400751), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45931400814) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45931400747). Real-vm and real-PITR were skipped, so no live Single-Host qualification gate closed. The next release step is to build a fresh immutable candidate from `e42ee2a1f9aff03abc6a7b23d130e4d74554f22c` and run the authorized Ubuntu 24.04 real-vm path with `run_real_vm_e2e=true`; backup/restore, upgrade/rollback, bounded soak and signed provenance remain open. HA, multi-host and Kubernetes-production remain deferred.

## Native release-pipeline handoff — PR #433 (2026-11-27)

[PR #433](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/433) merged as [b97963a7](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/b97963a7a43349ef3c66e1f26a62af858129a3de). The post-APT Native package smoke step now executes one unambiguous `werft --help` command instead of a duplicated shell-line invocation. This removes a CI false-positive risk and keeps package verification deterministic.

Exact PR checks passed: [Native/runtime + real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45937156110), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45937156087) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45937156140). Real-vm and real-PITR were skipped, so no live Single-Host qualification gate closed. The next release step is still to build a fresh immutable candidate from `b97963a7a43349ef3c66e1f26a62af858129a3de` and run the authorized Ubuntu 24.04 real-vm path with `run_real_vm_e2e=true`; backup/restore, upgrade/rollback, bounded soak and signed provenance remain open. HA, multi-host and Kubernetes-production remain deferred.
## Native supply-chain release handoff — PR #435 (2026-11-27)

[PR #435](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/435) merged as [06f9850b](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/06f9850bbd97f74682b9d8d84af6d271dbc4e9d7). The Native SPDX SBOM now binds the root package entry to the exact Debian package SHA-256, while preserving the explicit statement that OS vulnerability, signing, provenance and production gates are separate. Regression coverage exercises checksum generation and metadata binding.

Exact PR checks passed: [Native/runtime including real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45942567592), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45942567598) and [Source/Privacy audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/45942567619). Real-vm and real-PITR were skipped, so no live Single-Host qualification gate closed. The next step is to build one fresh immutable candidate from `06f9850bbd97f74682b9d8d84af6d271dbc4e9d7` and run the authorized Ubuntu 24.04 real-vm path with `run_real_vm_e2e=true`; backup/restore, upgrade/rollback, bounded load/soak and signed provenance remain open. HA, multi-host and Kubernetes-production remain deferred.

## Native Docker-runtime hardening — PR #500 (2026-11-28)

[PR #500](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/500) merged as [3544da5b](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/3544da5bc9807f6fa6e7a5398e5417b0073e9d7e). Docker container-name path construction is now total for malformed short cluster IDs: the adapter returns the existing fail-closed `CLUSTER_ID_INVALID` error instead of panicking while slicing the identifier. Regression coverage proves that both `Ensure` and `Stop` reject the invalid configuration before any Docker adapter mutation.

Exact checks passed: [Native runtime/package workflow](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46105664413) with [test](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46105664413/job/140857719106) and [real-etcd](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46105664413/job/140857719332), [Kubernetes contracts](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46105664411/job/140857719214) and [Source/Privacy publication audit](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46105664373/job/140857719069). The Native `real-vm` and `real-PITR` jobs were skipped. These are automated reliability/security checks only; no live Single-Host production gate closed.

The published `v0.2.0-dev.4-test.17` candidate remains stale, non-immutable and unsigned. Build the next immutable candidate from [3544da5b](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/3544da5bc9807f6fa6e7a5398e5417b0073e9d7e) before live Ubuntu installation, backup/restore, upgrade/rollback or load/soak evidence can cover this hardening. `productionReady=false`; the production decision remains `no-go`. HA, multi-host and Kubernetes-production remain deferred.



## Native Docker log-read hardening — PR #502 (2026-11-28)

[PR #502](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/502) is merged in [7a0c7ca35ab9730c995de1aa811f05cd94a64608](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/7a0c7ca35ab9730c995de1aa811f05cd94a64608). The exported Docker runtime method `Logs` now validates allocation IDs before container-name/path construction. Empty, short, non-hex and path-like IDs fail closed with `ALLOCATION_ID_INVALID` without reaching the Docker adapter; regression coverage is in `internal/engine/docker_test.go`.

Automated evidence: Native [run 46109665119](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46109665119) passed (test [140870152506](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46109665119/job/140870152506), real-etcd [140870152325](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46109665119/job/140870152325)); real-vm [140870663493](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46109665119/job/140870663493) and real-PITR [140870663191](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46109665119/job/140870663191) were skipped. Kubernetes contracts [140870152159](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46109665047/job/140870152159) and Source/Privacy [140870152092](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46109665063/job/140870152092) passed.

This is runtime/security hardening only. It closes no live Single-Host Production gate. The historical v0.2.0-dev.4-test.17 candidate remains stale, unsigned and non-immutable; productionReady remains false/no-go. The next candidate must be built from the current Native runtime commit above. HA/Multi-Host and Kubernetes-Production remain deferred.


## 2026-11-28 – Runtime-Härtung vor dem nächsten Release-Kandidaten (PR #504)

[PR #504](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/504) wurde als [bdd0e5496272874b61c4ab6d8a107674397ff54c](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/bdd0e5496272874b61c4ab6d8a107674397ff54c) gemergt. Der Docker-PostgreSQL-Readiness-Pfad validiert Exec-Response-IDs jetzt streng als exakt 64-stellige Kleinbuchstaben-Hexwerte, bevor sie in Docker-API-Pfade eingesetzt werden; negative Regressionstests decken ungültige ID-Formen ab.

Automatisierte Checks: [Native/runtime](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46119034851) mit Test [140899229674](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46119034851/job/140899229674) und real-etcd [140899229518](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46119034851/job/140899229518), [Kubernetes-Verträge](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46119034856/job/140899229400), [Source/Privacy](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46119034849). Real-vm und real-PITR blieben übersprungen. Diese Änderung verbessert die Runtime-Sicherheitsbasis, schließt aber kein Live-Production-Gate. Der nächste Roadmap-Schritt bleibt ein unveränderlicher Kandidat aus dem aktuellen Main-Commit mit anschließender autorisierter Ubuntu-24.04-Single-Host-Qualifikation; \`productionReady=false\`/No-Go bleibt bestehen.



## Nächster Native-Release-Handoff — PR #538 (2026-11-28)

Der aktuelle code-tragende Main-Commit ist [1b97a12d343019868361415bdb9689d135b47732](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/1b97a12d343019868361415bdb9689d135b47732). PR #538 schließt eine konkrete Recovery-Lücke an der Prozess-JSON-Grenze: Upgrade-Status, Controller-Health und Worker-Status werden bounded und objekt-strikt geprüft; eine beschädigte Statusantwort kann kein unjournaled Staging mehr erzeugen. Die automatisierten Checks und Real-etcd sind grün, Real-vm/Real-PITR wurden nicht ausgeführt. Deshalb bleiben Installation, Docker-/etcd-Lifecycle, Backup/Restore, Upgrade/Rollback, Load/Soak, signierte Provenienz und Maintainer-Freigabe offen. Nächster Schritt ist ein unveränderlicher Kandidat aus `1b97a12d343019868361415bdb9689d135b47732` mit anschließender autorisierter Ubuntu-24.04-Qualifikation; `productionReady=false` und No-Go bleiben bestehen.


## Native single-host release handoff — PR #540 (2026-11-28)

[PR #540](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/540) wurde als [15844736](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/158447367dc64ce4a1e1fe0ae95905ae974801e0) gemergt. Die lokale Demo-Image-Importgrenze verlangt jetzt ein unveränderliches `sha256:`-Image, validiert den Archiv-Digest vor `Docker.Load` und weist nicht-reguläre, leere oder über 256 MiB große Archive fail-closed zurück. Regressionstests decken mutable Metadaten, ungültige Digests und übergroße Archive ab.

Automatisierte Evidenz: [Native/runtime/package Run 46179197810](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46179197810) mit [Test 141084691541](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46179197810/job/141084691541) und [Real-etcd 141084691290](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46179197810/job/141084691290), [Kubernetes-Verträge 46179197845](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46179197845/job/141084691597) sowie [Source/Privacy 46179197865](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46179197865/job/141084691572) bestanden. Real-vm und Real-PITR wurden nicht ausgeführt; kein Live-Single-Host-Production-Gate ist geschlossen.

Der veröffentlichte `v0.2.0-dev.4-test.17`-Kandidat bleibt veraltet, nicht unveränderlich und unsigniert. Der nächste Kandidat muss aus [15844736](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/158447367dc64ce4a1e1fe0ae95905ae974801e0) gebaut und auf dem autorisierten Ubuntu-24.04-Runner mit `run_real_vm_e2e=true` qualifiziert werden. `productionReady=false`; die Produktionsentscheidung bleibt `no-go`. HA, Multi-Host und Kubernetes-Production bleiben zurückgestellt.

## Native single-host release handoff — PR #544 (2026-11-28)

[PR #544](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/544) wurde als [88fdc4a2](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/88fdc4a22fc3b501780de4f675d8b56425077300) gemergt. Die lokale Demo-Image-Importgrenze bindet den deklarierten `sha256:`-Image-Digest jetzt an die tatsächlich im Docker-Tar enthaltene Konfigurationsdatei und weist fehlende, doppelte oder abweichende Config-Digests vor `Docker.Load` fail-closed zurück. Regressionstests decken einen ungebundenen Image-Digest ab.

Automatisierte Evidenz: [Native/runtime/package Run 46183655647](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46183655647) mit [Test 141098615883](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46183655647/job/141098615883) und [Real-etcd 141098616139](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46183655647/job/141098616139), [Kubernetes-Verträge 46183655558](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46183655558/job/141098615625) sowie [Source/Privacy 46183655550](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46183655550/job/141098615610) bestanden. Real-vm und Real-PITR wurden nicht ausgeführt; kein Live-Single-Host-Production-Gate ist geschlossen.

Der veröffentlichte `v0.2.0-dev.4-test.17`-Kandidat bleibt veraltet, nicht unveränderlich und unsigniert. Der nächste Kandidat muss aus [88fdc4a2](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/88fdc4a22fc3b501780de4f675d8b56425077300) gebaut und auf dem autorisierten Ubuntu-24.04-Runner mit `run_real_vm_e2e=true` qualifiziert werden. `productionReady=false`; die Produktionsentscheidung bleibt `no-go`. HA, Multi-Host und Kubernetes-Production bleiben zurückgestellt.

## Native release-pipeline handoff — PR #547 (2026-11-28)

[PR #547](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/547) wurde als [b2983b58](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/b2983b582e43abc9a022ee8571528c6c5e9dbba1) gemergt. Der experimentelle Kandidaten-Workflow baut das Native-Debian-Paket nun zweimal aus demselben Commit-Timestamp, vergleicht die Bytes und veröffentlicht `reproducible-build.json` mit Manifest und Checksums. Ein erster PR-Head scheiterte an einem veralteten Release-Contract; die Korrektur wurde in den finalen Head aufgenommen.

Finale automatisierte Evidenz: [Native/runtime 46188601938](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46188601938) mit [Test 141114022341](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46188601938/job/141114022341) und [Real-etcd 141114022140](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46188601938/job/141114022140), [Kubernetes-Verträge 46188601915](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46188601915) sowie [Source/Privacy 46188601947](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46188601947) bestanden. Real-vm [141114646809](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46188601938/job/141114646809) und Real-PITR [141114647530](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/46188601938/job/141114647530) wurden übersprungen; kein Live-Single-Host-Production-Gate ist geschlossen.

Der veröffentlichte `v0.2.0-dev.4-test.17`-Kandidat bleibt veraltet, nicht unveränderlich und unsigniert. Der nächste Kandidat muss aus [b2983b58](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/b2983b582e43abc9a022ee8571528c6c5e9dbba1) gebaut und auf dem autorisierten Ubuntu-24.04-Runner mit `run_real_vm_e2e=true` qualifiziert werden. `productionReady=false`; die Produktionsentscheidung bleibt `no-go`. HA, Multi-Host und Kubernetes-Production bleiben zurückgestellt.

## Nächster Native-Single-Host-Handoff — PR #667 (2026-12-04)

PR [#667](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/667) wurde als [c3ad3e62](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/c3ad3e623edb314cd6d17ae65d65443bd072b58c) gemergt. Der Control-Plane-mTLS-Client akzeptiert keine ambienten HTTP(S)-Proxy-Variablen mehr; der Security-Contract enthält den exakten Transportmarker und einen Regressionstest. Alle PR-/Post-Merge-Pflichtprüfungen sind erfolgreich. Die Änderung ist nicht RC-Evidence: `v0.2.0-rc.1` muss weiterhin extern auf dem unveränderten Kandidaten `db27ffd49965aea952e13826e0899960b4a5898a` erstellt werden. Danach müssen die taggebundenen Artefakt-, SBOM-, Provenienz- und Ubuntu-Live-Gates ausgewertet werden; `productionReady=false`, HA/Multi-Host/Kubernetes-Production bleiben zurückgestellt.

## Release-Evidence-Konsolidierung — abgeschlossenes Tooling (PR #694)

PR [#694](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/694), Merge \
[4bce48b2d6f032e601980e74910958017e601615](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/4bce48b2d6f032e601980e74910958017e601615), liefert den nächsten P0-Handoff für Punkte 91–95: \
`check-native-rc-evidence-consolidation.py` prüft fail-closed die Same-Commit-Bindung von RC-Identität, Paket-/Workflow-Digests, Live-Qualification und drei Betriebsdokumenten. Der CI-Schritt schreibt eine nicht produktionsfreigebende Evidence-Datei und erlaubt nur Exit 0/1; \
`productionReady` bleibt zwingend `false`.

Nächster Release-Schritt ist kein Parser-Refresh, sondern die echte Qualifikation desselben unveränderten Kandidaten: Native-Qualification-Manifest, unveränderliche GitHub-Release-Metadaten/Assets, Maintainer-Feedback und Go/No-Go müssen nachgewiesen werden. Alte Kandidaten oder Main-Läufe dürfen nicht übernommen werden.


## Nächster Native-Single-Host-Handoff — PR #699 (2026-12-05)

PR [#699](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/699) wurde als [e4f8fbf0](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/e4f8fbf07f8e702bd647ba3b3a26f59379f3b30b) gemergt und bindet etcd-State-Antworten an Schlüsselidentität und positive Transaktionsrevision. Die automatisierten PR-/Post-Merge-Checks inklusive real-etcd bestanden; privilegierte Live-Qualifikationsjobs wurden übersprungen. Die Änderung schützt künftige Kandidaten vor Cross-Key-State und ungültiger Revisionsevidence, qualifiziert aber weder den unveränderten RC1 noch schließt sie Gates.

Nächster Schritt: Maintainer-Review, Nutzerfeedback und Go/No-Go für denselben unveränderten RC1; anschließend nur bei vollständiger Evidence-Konsolidierung eine Veröffentlichung. `productionReady=false`; HA, Multi-Host und Kubernetes-Production bleiben zurückgestellt.


## Safefile-Parent-Grenze — PR #716 (2026-12-05)

[#716](https://github.com/JossefMo1/Werftkern_Kubernetes/pull/716) ist als [9d6725d6](https://github.com/JossefMo1/Werftkern_Kubernetes/commit/9d6725d64f662c6dd5ff6d16b184bb7601d8056a) gemergt. Schreibpfade verlangen für den direkten Ziel-Parent Root-/Service-Ownership und blockieren group/other-writable Eltern außer root-owned sticky Staging; Read-Pfade erlauben private application-owned Volume-Daten, prüfen aber weiterhin Symlinks und writable Eltern. Die Regression TestRefusesWritableParent und die Root-only Volume-CLI-Integration bestanden im Native-Lauf [47482305689](https://github.com/JossefMo1/Werftkern_Kubernetes/actions/runs/47482305689). PR-/Post-Merge-Checks inklusive Real-etcd waren erfolgreich; privilegierte Live-Qualifikationsjobs blieben übersprungen.

Diese Runtime-/Security-Härtung ist kein RC-Gate und verändert v0.2.0-rc.1 nicht. Nächster Schritt bleibt die unabhängige Maintainer-Prüfung mit Nutzerfeedback für den unveränderten RC1; erst danach darf eine same-commit Evidence-Konsolidierung, Go/No-Go und Veröffentlichung erfolgen. productionReady=false; Countdown 84/100. HA/Multi-Host und Kubernetes-Production bleiben zurückgestellt.
