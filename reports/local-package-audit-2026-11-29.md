# Lokaler Paket-Audit

**Datum:** 2026-11-29 06:50 CET  
**Werkzeug:** `pip-audit` gegen `agent-loop/requirements.txt`; Requirements wurden einschließlich transitiver Abhängigkeiten ausgewertet.  
**Ergebnis:** 41 aufgelöste Pakete geprüft; 5 Pakete mit bekannten Advisories; 121 rohe Advisory-Einträge, 69 eindeutige Advisory-IDs nach Deduplizierung je Paket.

## Verwundbare installierte bzw. aufgelöste Versionen

| Paket | Aufgelöste Version | Rolle im Manifest | Eindeutige Advisory-IDs | Fix-Versionen laut Datenbank |
|---|---:|---|---:|---|
| `aiohttp` | `3.9.3` | direkt gepinnt | 53 | `3.9.4`, `3.10.11`, `3.12.14`, `3.13.3`, `3.13.4`, `3.14.0`, `3.14.1`, `3.14.2`, `3.14.3`, `3.14.4` |
| `pytest` | `8.1.1` | direkt gepinnt | 1 | `9.0.3` |
| `mcp` | `1.5.0` | direkt gepinnt | 5 | `1.9.4`, `1.10.0`, `1.23.0`, `1.27.2`, `1.28.1` |
| `requests` | `2.31.0` | direkt gepinnt | 3 | `2.32.0`, `2.32.4`, `2.33.0` |
| `starlette` | `0.36.3` | transitiv (FastAPI-Stack) | 7 | `0.40.0`, `0.47.2`, `1.0.1`, `1.1.0`, `1.3.0`, `1.3.1` |

## Sämtliche eindeutigen Advisory-IDs

Die Liste dedupliziert Wiederholungen derselben ID innerhalb eines Pakets. Die maschinenlesbare JSON-Datei enthält sämtliche 121 vom Scanner ausgegebenen Einträge einschließlich Beschreibungen und Alias-IDs.

### `aiohttp==3.9.3`

- `PYSEC-2026-1097` — Aliases: `CVE-2025-69226`, `GHSA-54jq-c3m8-4m76`; Fix-Version(en): `3.13.3`.
- `PYSEC-2026-1098` — Aliases: `CVE-2024-30251`, `GHSA-5m98-qgg9-wh84`; Fix-Version(en): `3.9.4`.
- `PYSEC-2026-1099` — Aliases: `CVE-2025-69224`, `GHSA-69f9-5gxw-wvc2`; Fix-Version(en): `3.13.3`.
- `PYSEC-2026-1100` — Aliases: `CVE-2025-69228`, `GHSA-6jhg-hg63-jvvf`; Fix-Version(en): `3.13.3`.
- `PYSEC-2026-1101` — Aliases: `CVE-2025-69223`, `GHSA-6mq8-rvhq-8wgg`; Fix-Version(en): `3.13.3`.
- `PYSEC-2026-1102` — Aliases: `CVE-2024-27306`, `GHSA-7gpw-8wmc-pm8g`; Fix-Version(en): `3.9.4`.
- `PYSEC-2026-1103` — Aliases: `CVE-2024-52304`, `GHSA-8495-4g3g-x7pr`; Fix-Version(en): `3.10.11`.
- `PYSEC-2026-1104` — Aliases: `CVE-2025-53643`, `GHSA-9548-qrrj-x5pj`; Fix-Version(en): `3.12.14`.
- `PYSEC-2026-1105` — Aliases: `CVE-2025-69230`, `GHSA-fh55-r93g-j68g`; Fix-Version(en): `3.13.3`.
- `PYSEC-2026-1106` — Aliases: `CVE-2025-69229`, `GHSA-g84x-mcqj-x9qq`; Fix-Version(en): `3.13.3`.
- `PYSEC-2026-1107` — Aliases: `CVE-2025-69227`, `GHSA-jj3x-wxrx-4x23`; Fix-Version(en): `3.13.3`.
- `PYSEC-2026-1109` — Aliases: `CVE-2025-69225`, `GHSA-mqqc-3gqh-h2x8`; Fix-Version(en): `3.13.3`.
- `PYSEC-2026-2094` — Aliases: `CVE-2026-22815`, `GHSA-w2fm-2cpv-w7v5`; Fix-Version(en): `3.13.4`.
- `PYSEC-2026-2095` — Aliases: `CVE-2026-34513`, `GHSA-hcc4-c3v8-rx92`; Fix-Version(en): `3.13.4`.
- `PYSEC-2026-2096` — Aliases: `CVE-2026-34514`, `GHSA-2vrm-gr82-f7m5`; Fix-Version(en): `3.13.4`.
- `PYSEC-2026-2097` — Aliases: `CVE-2026-34515`, `GHSA-p998-jp59-783m`; Fix-Version(en): `3.13.4`.
- `PYSEC-2026-2098` — Aliases: `CVE-2026-34516`, `GHSA-m5qp-6w8w-w647`; Fix-Version(en): `3.13.4`.
- `PYSEC-2026-2099` — Aliases: `CVE-2026-34517`, `GHSA-3wq7-rqq7-wx6j`; Fix-Version(en): `3.13.4`.
- `PYSEC-2026-2100` — Aliases: `CVE-2026-34518`, `GHSA-966j-vmvw-g2g9`; Fix-Version(en): `3.13.4`.
- `PYSEC-2026-2101` — Aliases: `CVE-2026-34519`, `GHSA-mwh4-6h8g-pg8w`; Fix-Version(en): `3.13.4`.
- `PYSEC-2026-2102` — Aliases: `CVE-2026-34520`, `GHSA-63hf-3vf5-4wqf`; Fix-Version(en): `3.13.4`.
- `PYSEC-2026-2103` — Aliases: `CVE-2026-34525`, `GHSA-c427-h43c-vf67`; Fix-Version(en): `3.13.4`.
- `PYSEC-2026-2104` — Aliases: `CVE-2026-34993`, `GHSA-jg22-mg44-37j8`; Fix-Version(en): `3.14.0`.
- `PYSEC-2026-2105` — Aliases: `CVE-2026-47265`, `GHSA-hg6j-4rv6-33pg`; Fix-Version(en): `3.14.0`.
- `PYSEC-2026-2106` — Aliases: `CVE-2026-50269`, `GHSA-m6qw-4cw2-hm4m`; Fix-Version(en): `3.14.0`.
- `PYSEC-2026-2107` — Aliases: `CVE-2026-54273`, `GHSA-4fvr-rgm6-gqmc`; Fix-Version(en): `3.14.1`.
- `PYSEC-2026-2108` — Aliases: `CVE-2026-54274`, `GHSA-xcgm-r5h9-7989`; Fix-Version(en): `3.14.1`.
- `PYSEC-2026-2109` — Aliases: `CVE-2026-54276`, `GHSA-hpj7-wq8m-9hgp`; Fix-Version(en): `3.14.1`.
- `PYSEC-2026-2110` — Aliases: `CVE-2026-54277`, `GHSA-63hw-fmq6-xxg2`; Fix-Version(en): `3.14.1`.
- `PYSEC-2026-2111` — Aliases: `CVE-2026-54278`, `GHSA-g3cq-j2xw-wf74`; Fix-Version(en): `3.14.1`.
- `PYSEC-2026-2112` — Aliases: `CVE-2026-54279`, `GHSA-2fqr-mr3j-6wp8`; Fix-Version(en): `3.14.1`.
- `PYSEC-2026-2113` — Aliases: `CVE-2026-54280`, `GHSA-9x8q-7h8h-wcw9`; Fix-Version(en): `3.14.1`.
- `PYSEC-2026-237` — Aliases: `CVE-2026-54275`, `GHSA-4m7w-qmgq-4wj5`; Fix-Version(en): `3.14.1`.
- `PYSEC-2026-3545` — Aliases: `CVE-2026-69244`, `GHSA-cq5v-8q36-5273`; Fix-Version(en): `3.14.3`.
- `PYSEC-2026-3546` — Aliases: `CVE-2026-69243`, `GHSA-mfx4-hv73-q22v`; Fix-Version(en): `3.14.2`.
- `PYSEC-2026-3547` — Aliases: `CVE-2026-59881`, `GHSA-mq44-7p77-q5h7`; Fix-Version(en): `3.14.2`.
- `PYSEC-2026-4365` — Aliases: `CVE-2026-111063`, `GHSA-494j-54xm-rwp3`; Fix-Version(en): `3.14.4`.
- `PYSEC-2026-4366` — Aliases: `CVE-2026-111064`, `GHSA-5wr8-gcqf-gqf3`; Fix-Version(en): `3.14.4`.
- `PYSEC-2026-4367` — Aliases: `CVE-2026-111065`, `GHSA-6cjc-53gc-5rqm`; Fix-Version(en): `3.14.4`.
- `PYSEC-2026-4368` — Aliases: `CVE-2026-111066`, `GHSA-9xw5-w5jj-pvcg`; Fix-Version(en): `3.14.4`.
- `PYSEC-2026-4369` — Aliases: `CVE-2026-111748`, `GHSA-f9xw-jh8m-3mwq`; Fix-Version(en): `3.14.4`.
- `PYSEC-2026-4370` — Aliases: `CVE-2026-111749`, `GHSA-gx76-c99x-2c96`; Fix-Version(en): `3.14.4`.
- `PYSEC-2026-4371` — Aliases: `CVE-2026-111750`, `GHSA-pqxq-w44r-73xw`; Fix-Version(en): `3.14.4`.
- `PYSEC-2026-4389` — Aliases: `CVE-2026-123817`, `GHSA-2g87-pp6c-29x5`; Fix-Version(en): `3.14.4`.
- `PYSEC-2026-4391` — Aliases: `CVE-2026-128124`, `GHSA-jm3w-gw2p-xjfj`; Fix-Version(en): `3.14.4`.
- `PYSEC-2026-4392` — Aliases: `CVE-2026-128125`, `GHSA-5pv8-vvhc-h7jv`; Fix-Version(en): `3.14.4`.
- `PYSEC-2026-4393` — Aliases: `CVE-2026-128126`, `GHSA-xgw8-8ccx-rmqh`; Fix-Version(en): `3.14.4`.
- `PYSEC-2026-4394` — Aliases: `CVE-2026-128127`, `GHSA-24c4-3p7v-29cm`; Fix-Version(en): `3.14.4`.
- `PYSEC-2026-4395` — Aliases: `CVE-2026-128128`, `GHSA-3rp8-rxj8-mvjw`; Fix-Version(en): `3.14.4`.
- `PYSEC-2026-4397` — Aliases: `CVE-2026-128129`, `GHSA-pw86-h8fm-j323`; Fix-Version(en): `3.14.4`.
- `PYSEC-2026-4398` — Aliases: `CVE-2026-128130`, `GHSA-28qf-cpwq-vmc2`; Fix-Version(en): `3.14.4`.
- `PYSEC-2026-4399` — Aliases: `CVE-2026-128131`, `GHSA-h4cc-hm5h-fmm9`; Fix-Version(en): `3.14.4`.
- `PYSEC-2026-4400` — Aliases: `CVE-2026-128132`, `GHSA-5rmc-48h2-hvcm`; Fix-Version(en): `3.14.4`.

### `pytest==8.1.1`

- `PYSEC-2026-1845` — Aliases: `CVE-2025-71176`, `GHSA-6w46-j5rx-g56g`; Fix-Version(en): `9.0.3`.

### `mcp==1.5.0`

- `PYSEC-2026-1616` — Aliases: `CVE-2025-53366`, `GHSA-3qhf-m339-9g5v`; Fix-Version(en): `1.9.4`.
- `PYSEC-2026-1617` — Aliases: `CVE-2025-66416`, `GHSA-9h52-p55h-vw2f`; Fix-Version(en): `1.23.0`.
- `PYSEC-2026-1618` — Aliases: `CVE-2025-53365`, `GHSA-j975-95f5-7wqh`; Fix-Version(en): `1.10.0`.
- `PYSEC-2026-3482` — Aliases: `CVE-2026-52869`, `GHSA-jpw9-pfvf-9f58`; Fix-Version(en): `1.27.2`.
- `PYSEC-2026-3483` — Aliases: `CVE-2026-59950`, `GHSA-vj7q-gjh5-988w`; Fix-Version(en): `1.28.1`.

### `requests==2.31.0`

- `PYSEC-2026-1872` — Aliases: `CVE-2024-47081`, `GHSA-9hjg-9r4m-mvj7`; Fix-Version(en): `2.32.4`.
- `PYSEC-2026-1873` — Aliases: `CVE-2024-35195`, `GHSA-9wx4-h78v-vm56`; Fix-Version(en): `2.32.0`.
- `PYSEC-2026-2275` — Aliases: `CVE-2026-25645`, `GHSA-gc5v-m9x4-r6x2`; Fix-Version(en): `2.33.0`.

### `starlette==0.36.3`

- `PYSEC-2026-161` — Aliases: `CVE-2026-48710`, `GHSA-86qp-5c8j-p5mr`, `X41-2026-002`; Fix-Version(en): `1.0.1`.
- `PYSEC-2026-1941` — Aliases: `CVE-2025-54121`, `GHSA-2c2j-9gv5-cj73`; Fix-Version(en): `0.47.2`.
- `PYSEC-2026-1943` — Aliases: `CVE-2024-47874`, `GHSA-f96h-pmfr-66vw`; Fix-Version(en): `0.40.0`.
- `PYSEC-2026-2280` — Aliases: `CVE-2026-48817`, `GHSA-x746-7m8f-x49c`; Fix-Version(en): `1.1.0`.
- `PYSEC-2026-2281` — Aliases: `CVE-2026-48818`, `GHSA-wqp7-x3pw-xc5r`; Fix-Version(en): `1.1.0`.
- `PYSEC-2026-248` — Aliases: `CVE-2026-54282`, `GHSA-jp82-jpqv-5vv3`; Fix-Version(en): `1.3.0`.
- `PYSEC-2026-249` — Aliases: `CVE-2026-54283`, `GHSA-82w8-qh3p-5jfq`; Fix-Version(en): `1.3.1`.

## Einordnung und Grenzen

`pip-audit` meldet Advisories, nicht deren Schweregrad. Dieser Bericht weist daher keine der 69 IDs als „High“ aus und behauptet nicht, dass es sich um dieselben 19 GitHub-Dependabot-Alerts handelt. Die Alert-API des Repositories war in dieser Sitzung weiterhin nicht lesbar. Der Scanner-Bericht basiert auf den lokalen Manifesten und dem beim Lauf erreichbaren Advisory-Datenbestand; Alias- und Datenbankeinträge können denselben Fehler mehrfach repräsentieren.

Die im Manifest direkt festgelegten betroffenen Versionen sind `aiohttp==3.9.3`, `pytest==8.1.1`, `mcp[cli]==1.5.0` und `requests==2.31.0`. `starlette==0.36.3` wird transitiv über den FastAPI-Stack aufgelöst. Fix-Versionen in der Tabelle sind Untergrenzen aus den jeweiligen Advisories; sie sind keine geprüfte gemeinsame Upgrade-Auswahl.

**Rohdaten:** [vollständiger pip-audit JSON-Bericht](local-package-audit-2026-11-29.json).

**Werkzeug:** [pip-audit](https://github.com/pypa/pip-audit).
