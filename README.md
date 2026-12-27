# MITRE ATLAS Data

This repository distributes data for [MITRE ATLAS&trade;](https://atlas.mitre.org/) (Adversarial Threat Landscape for AI Systems), a public knowledge base of adversary TTPs targeting AI systems.

It includes supporting tools for parsing, validating, converting, and authoring ATLAS data.

The ATLAS YAML files in this repository are the authoritative source of ATLAS data. The database and REST API support authoring updates to those files: import YAML into a working database, edit through the API, and export YAML for review and inclusion in the repository.

[Latest YAML](dist/ATLAS-latest.yaml) · [Release manifest](dist/manifest.yaml) · [Changelog](CHANGELOG.md)

## Get the data

Use [dist/ATLAS-latest.yaml](dist/ATLAS-latest.yaml) for the latest ATLAS data.
The YAML files can be consumed directly; Python setup is only needed for the
package and tools described below.

### Latest and historical distributions

| Path | Contents |
| --- | --- |
| `dist/ATLAS-latest.yaml` | Latest content in the latest format |
| `dist/v6/ATLAS-latest.yaml` | Latest content in v6 format |
| `dist/v6/ATLAS-{version}.yaml` | Versioned content releases in v6 format, including migrated historical releases |
| `dist/legacy/ATLAS-{version}.yaml` | Historical releases in their original format |

`dist/ATLAS.yaml` is deprecated and is no longer updated.

### Versioning

ATLAS releases monthly content updates. It follows two versioning schemes:

- **Content version**: the release identified by `collection.version`, using `YYYY.MM` or `YYYY.MM.N` (e.g. `2026.12`).
- **Format version**: the schema identified by `format-version`, using semantic versioning (e.g. `6.2.0`).

`dist/manifest.yaml` ties these together by listing which file path implements which format-version for each release.

Note: separating content from format versions started with 2026.05 / 6.0.0. Previously content and format changes followed combined SEMVER versioning.

## Data model

Current distributable ATLAS format is represented by `atlas.schemas.AtlasExport`.

### Primary ATLAS objects

ATLAS objects share an ID, name, description, references, and creation and
modification dates. Relationships connect the objects within a content version.

#### Collection

A **Collection** identifies a versioned release of ATLAS content. It records the
release's `version` and descriptive metadata. Each export includes one Collection,
alongside the objects and relationships that make up that release.

#### Matrix

A **Matrix** defines the ordered presentation of tactics. Its `sequences`
relationships assign each tactic a position in the matrix. Techniques appear under
tactics through their `achieves` relationships. Matrix order is a presentation
order; the procedure sequence for a specific activity is recorded in a Case Study.

#### Tactic

A **Tactic** describes the objective, or "why," behind an activity, such as
Reconnaissance. A technique connects to a tactic through an `achieves` relationship.
The same technique can support multiple tactical objectives. Tactics can also carry
an external ATT&CK reference where applicable.

#### Technique and sub-technique

A **Technique** describes a reusable method for carrying out an activity: the
"how" associated with one or more tactical objectives. Its `platforms` identify
applicable environments (`Predictive AI`, `Generative AI`, `Agentic AI`, `Cyber`, or
`Hardware`), and its `maturity` records the authored assessment of the supporting
evidence (`Feasible`, `Demonstrated`, or `Realized`).

A **sub-technique** describes a more specific form of a parent technique. It uses
the same Technique object type and connects to its parent through `specializes`.
Case Studies document specific applications of techniques; Software can implement
them, Entities can use them, and Mitigations can address them.

#### Mitigation

A **Mitigation** describes a defensive measure that can prevent, limit, or reduce
the impact of activity represented by one or more techniques. Its `mitigates`
relationships identify the techniques it addresses.

Mitigations have `categories` (`Policy`, `Technical - AI`, or `Technical - Cyber`)
and `lifecycle-phases` identifying where they apply across the AI lifecycle, from
business and data understanding through deployment, monitoring, and maintenance.
These fields help users identify relevant defensive measures for their work.

#### Case study

A **Case Study** documents a specific instance of activity and the evidence for
how techniques were applied. Its `type` is `Incident` for a real-world occurrence,
`Exercise` for a deliberate demonstration or evaluation, or `Research` for research
activity. Its dates describe
the represented period, with explicit year, month, or day precision; an omitted
end date represents an ongoing period.

Procedure steps are exported as `employs` relationships to techniques, with tactic context, `step-id`,
`leads-to`, and descriptions. A technique may appear in multiple steps.
`attributed-to` links identify Entities associated with the documented activity
and record its `activity-purpose`. Free-text `actor` can retain unresolved or
additional attribution context, while `target` describes what was affected.
Incident reporting credit is recorded separately through free-text `reporter` and
optional `reported-by` links. Neither implies attribution or technique maturity.
Case studies can also link to software used in the documented activity through `uses`.

#### Entity

An **Entity** is a reusable identity supported by source evidence. Its `entity-type`
is `Activity Cluster`, `Organization`, `Team`, or `Individual`; `associated-entities`
records other tracking designations and any qualification about the association.
Entity is broader than an ATT&CK Group. External ATT&CK Group IDs (`G####`) and
references retain ATT&CK terminology and are distinct from ATLAS Entity IDs.

Identity type does not imply intent. A security team or organization can conduct
an adversarial operation or security evaluation; `activity-purpose` records the
documented activity on an attribution or technique-use relationship.

#### Software

A **Software** object identifies a reusable computational implementation, including
programs, libraries, models, services, agents, integrations, and prompt packages.
Its `software-type` is `Tool` or `Malware`. Software connects to the
techniques it implements through `implements`; an Entity's `uses` relationship
can identify its use of that Software. Its `aliases` field provides alternative names
for the same implementation. Software also has `software-categories` labels that
include `program`, `library`, `model`, `service`, `ai-agent`, `ai-agent-framework`,
`ai-agent-integration`, and `prompt-package`.

The Software object describes the implementation, the Entity identifies an
operator, and the Technique describes the method. Software may carry an external
ATT&CK reference where applicable.

### Export structure

Top-level keys:

- `format-version`
- `collection`
- `matrix`
- `tactics`
- `techniques`
- `mitigations`
- `case-studies`
- `entities`
- `software`
- `relationships`

High-level shape (abbreviated):

```yaml
format-version: 6.2.0

collection:
  id: ATLAS-collection
  version: "2026.12"
  name: ATLAS
  description: Adversarial Threat Landscape for AI Systems

matrix:
  id: ATLAS-matrix
  name: ATLAS

tactics:
  AML.TA0002:
    id: AML.TA0002
    object-type: tactic
    name: Reconnaissance

techniques:
  AML.T0005:
    id: AML.T0005
    object-type: technique
    maturity: Demonstrated
    platforms:
      - Predictive AI

mitigations:
  AML.M0001:
    id: AML.M0001
    object-type: mitigation

case-studies:
  AML.CS0001:
    id: AML.CS0001
    object-type: case-study
    type: Incident

relationships:
  ATLAS-matrix:
    sequences: [...]
  AML.T0005:
    achieves: [...]
  AML.M0001:
    mitigates: [...]
  AML.CS0001:
    employs: [...]
```

### ID conventions

The format enforces typed ID patterns, including:

- Collection ID: `ATLAS-collection`
- Matrix ID: `ATLAS-matrix`
- Tactic ID: `AML.TA####`
- Technique ID: `AML.T####`
- Sub-technique ID: `AML.T####.###`
- Mitigation ID: `AML.M####`
- Case study ID: `AML.CS####`
- Entity ID: `AML.E####`
- Software ID: `AML.S####`

### Relationship types

ATLAS object relationships are explicit and typed:

- `sequences`: matrix -> tactic (ordered matrix layout)
- `achieves`: technique -> tactic
- `specializes`: sub-technique -> parent technique
- `mitigates`: mitigation -> technique
- `employs`: case study -> technique (includes `tactic`, `step-id`, `leads-to` metadata)
- `attributed-to`: case study -> entity (requires `activity-purpose`)
- `reported-by`: Incident case study -> entity (optional reporting provenance)
- `uses`: entity -> technique or software; case study -> software
- `implements`: software -> technique

### Technique maturity

Technique maturity is an authored assessment (`Feasible`, `Demonstrated`, or
`Realized`) of supporting evidence.

Publication minimums are validated by `tests/test_data.py`:

- Exercise case studies and Security Evaluation entity usage require at least
  `Demonstrated`.
- Incident case studies and Adversarial Operation or Unintended Consequence entity
  usage require `Realized`.
- Parent techniques must be at least as mature as each sub-technique.
- Research case studies impose no minimum technique maturity.

These checks allow editorial elevations above the relationship-derived minimum.
They apply to case-study `employs` and entity-to-technique `uses` relationships;
attribution, reporting, and software relationships do not impose a maturity minimum.

The API defaults new techniques to `Feasible` and preserves maturity when it is
omitted from an update. Relationship edits, imports, and version copies preserve
the authored value. See [Validation](#validation) for publication checks.

## Use the Python package

### Installation

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and use
Python 3.12 or later. From the repository root, install the package and development
dependencies:

```bash
uv sync --dev
```

The commands below use `uv run`, so activating the virtual environment is unnecessary.

### Parse and validate YAML

Start Python with `uv run python`, then parse the current release:

```python
from pathlib import Path
import yaml
from atlas.schemas import AtlasExport

path = Path("dist/ATLAS-latest.yaml")
atlas_data = AtlasExport.model_validate(yaml.safe_load(path.read_text()))

print("Release version:", atlas_data.collection.version)
print("Tactics:", len(atlas_data.tactics))
print("Techniques (including sub-techniques):", len(atlas_data.techniques))
print("Mitigations:", len(atlas_data.mitigations))
print("Relationships:", sum(
    len(links)
    for types in atlas_data.relationships.values()
    for links in types.values()
))
```

Schema validation checks the export contract. The [publication checks](#validation)
also enforce maturity minimums across relationships.

## Generate derived formats

Complete [Installation](#installation) before running these tools.

### STIX

Generate an ATLAS STIX bundle:

```bash
uv run atlas-to-stix -i dist/ATLAS-latest.yaml -o dist/stix-atlas.json
```

Output: `dist/stix-atlas.json`.

Options:
- `--include-case-studies` includes case-study objects.
- `--maturity-threshold {feasible,demonstrated,realized}` filters by maturity.
- `--include-attack` includes ATT&CK Enterprise content; use `--attack-input` to supply a local bundle.
- `--url`, `--source_name`, and `--identity_name` customize source metadata.

Activity Clusters become STIX Intrusion Sets; organizations, teams, and individuals
become STIX Identities. Software becomes STIX Malware or Tool. These objects use
standard STIX properties only; Activity Cluster associated names become native
Intrusion Set `aliases`, while their descriptions become named external references.

### Excel

Generate ATLAS Excel workbooks:
```bash
uv run atlas-to-excel -i dist/ATLAS-latest.yaml
```

Output: workbooks in `dist/excel-files/` by default.

Entity records are in `atlas-entities.xlsx`. The case-study workbook retains the
`reporter` text column and has separate `entities attributed`, `entities reporting`,
and `software used` worksheets.

### Navigator layers

Generate ATLAS Navigator layers:

```bash
uv run generate-navigator-layers
```

The default input is `dist/ATLAS-latest.yaml`. Use `-i` to select a specific
file, including a legacy ATLAS YAML file.

Output: layer files in `dist/` by default. Generated layers target ATT&CK Navigator
5.3.2, layer format 4.5, and the custom `atlas-atlas` domain used by the ATLAS Navigator.

### Attack Flows

Generate one STIX 2.1 Attack Flow bundle for every case study:

```bash
uv run generate-attack-flows -i dist/ATLAS-latest.yaml -o dist/attack-flows
```

Output: one JSON file per case study in `dist/attack-flows/`.
The generated flow preserves each case study's authored `leads-to` graph,
including branches and repeated uses of a technique.

Select specific case studies with `--case-study AML.CS0000`; repeat the option
to select more than one.

## Author data with the REST API

The authoring workflow is:

1. Import a v6 ATLAS YAML file into the database as a working copy.
2. Make edits through the REST API.
3. Export the updated data to YAML.
4. Review and validate the export, then include approved changes in the repository.

### Start the API

After [Installation](#installation), load the data. This automatically initializes
or upgrades the database schema in the local `atlas.db` working copy:

```bash
uv run populate-atlas-db -i dist/ATLAS-latest.yaml
```

Run the API:

```bash
uv run fastapi run atlas/api.py --reload
```

Browse the interactive API documentation at http://localhost:8000/docs.

### Export changes

Use the imported dataset's `collection.version` as the version in the export URL.
For example, after importing content version `2026.12`:

```bash
curl http://localhost:8000/versions/2026.12/data -o ATLAS-export.yaml
```

Run the [publication checks](#validation) on the export before incorporating it
into the repository.

### API reference

Use the running API's interactive documentation at http://localhost:8000/docs for
endpoints and request schemas.

Case-study PUT relationship lists use full-replacement semantics: omitted lists
clear existing links, including `uses-software`, `attributed-to`, and `reported-by`.
Free-text `reporter` and `reported-by` links are independent, Incident-only reporting
credit; neither implies attribution or changes technique maturity.

`populate-atlas-db` automatically upgrades the database schema before importing.
To upgrade an Alembic-managed database separately, run `uv run alembic upgrade head`.
Unversioned databases must be backed up and recreated from a YAML export containing
any authoring changes to retain.

## Development

### Project layout

- `dist/` — distributed YAML files and the release manifest.
- `atlas/` — Python schemas, persistence, services, and REST API.
- `tools/` — database import and derived-format generators.
- `tests/` — data publication and API tests.
- `.github/workflows/` — release creation and asset generation workflows.

### Validation

After [Installation](#installation), run the test suite:

```bash
uv run pytest
```

Validate only the current release:

```bash
uv run pytest tests/test_data.py
```

Validate an exported dataset:

```bash
ATLAS_DATA_FILE=ATLAS-export.yaml uv run pytest tests/test_data.py
```

Release workflows run publication checks on the requested release's versioned
YAML before creating the release or generating assets.

## Release statement

©2021-2026 The MITRE Corporation. ALL RIGHTS RESERVED.
Approved for Public Release; Distribution Unlimited. Public Release Case Numbers 21-2363, 26-1162.
