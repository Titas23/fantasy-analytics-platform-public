# Fantasy Analytics Platform

An evolving end-to-end fantasy sports data engineering platform built to 
demonstrate how raw data from multiple providers can be ingested, 
normalized, validated, and transformed into analytics-ready data.

The project is being developed incrementally through versioned releases, with 
each release introducing a new layer of the platform.

---

## Current Release

### v0.1.0 — Multi-Source Player Ingestion & Normalization

The first release focuses on one core data engineering problem:

> How do we take player data from different providers with different schemas 
and transform it into one consistent model?

For this release, synthetic generators simulate three external fantasy data providers:

* ESPN
* Sleeper
* Yahoo

Each provider produces player data using a different schema. The ingestion 
pipeline stores the raw records and then normalizes them into a shared canonical `Player` model.

---

## Architecture


                Synthetic Providers
               /        |        \
              /         |         \
           ESPN       Sleeper     Yahoo
             \          |          /
              \         |         /
               v        v        v
              Provider-Specific
               Raw JSON Data
                    |
                    v
             Normalization Layer
                    |
                    v
              Canonical Player
                   Model
                    |
                    v
               Validated Data


The current release focuses on the ingestion and normalization layers. Additional 
data models, validation, storage, analytics, and machine learning capabilities will 
be introduced in later releases.

---

## What's Included in v0.1.0

* Synthetic ESPN player data generator
* Synthetic Sleeper player data generator
* Synthetic Yahoo player data generator
* Raw JSON persistence
* Provider-specific normalization
* Canonical `Player` Pydantic model
* Provider dispatcher pattern
* End-to-end player ingestion pipeline
* Automated normalization tests
* Installable Python package structure

### Example

Although each provider uses a different schema:


ESPN
athlete_id
displayName
position.abbreviation
team

Sleeper
player_id
first_name
last_name
pos
team

Yahoo
id
full_name
eligible_positions
team_abbreviation


the pipeline converts each record into the same canonical structure:


Player
├── player_id
├── player_name
├── position
├── team_id
└── league


This allows downstream systems to work with a consistent schema regardless \
of the original provider.

---

## Project Structure

fantasy_football/
│
├── config/
│   ├── base.yaml
│   ├── dev.yaml
│   ├── prod.yaml
│   └── loader.py
│
├── fantasy_platform/
│   ├── ingestion/
│   │   ├── generators/
│   │   │   └── players.py
│   │   ├── writers/
│   │   │   └── json_writer.py
│   │   ├── pipeline.py
│   │   └── synthetic_generator.py
│   │
│   ├── models/
│   │   └── player.py
│   │
│   └── transformations/
│       └── player_normalizer.py
│
├── tests/
│   └── test_player_normalizer.py
│
├── pyproject.toml
├── requirements.txt
├── README.md
└── run_pipeline.py

---

## Tech Stack

* **Python 3.11**
* **Pydantic** — canonical data models and schema validation
* **Faker** — synthetic data generation
* **PyYAML** — configuration management
* **Pytest** — automated testing
* **JSON** — raw data persistence

---

## Running the Project
1. Clone the repository
git clone <repository-url>
cd fantasy_football
2. Create a virtual environment

Make sure Python 3.11 or later is installed.

python -m venv .venv
3. Activate the virtual environment

## macOS / Linux

source .venv/bin/activate

## Windows PowerShell

.venv\Scripts\Activate.ps1

## Windows Command Prompt

.venv\Scripts\activate.bat

After activation, your terminal should show (.venv).

4. Install dependencies
python -m pip install -r requirements.txt

Using python -m pip helps ensure that packages are installed into the active Python environment.

5. Run the ingestion pipeline
python -m fantasy_platform.ingestion.pipeline

The pipeline generates synthetic player records for ESPN, Sleeper, and Yahoo, writes the raw JSON data to the local data/raw/ directory, and prints the normalized Player records.

6. Run the tests
pytest

Expected result:

3 passed

## Windows PowerShell Note

If PowerShell prevents the virtual environment from activating because of its execution policy, you may need to allow locally created scripts for your user account:

Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

Then try:

.venv\Scripts\Activate.ps1

Alternatively, you can use Command Prompt and activate the environment with:

.venv\Scripts\activate.bat


---

## Data Handling

Raw generated data is intentionally excluded from version control.

The pipeline creates:

text
data/raw/
├── espn/
│   └── players.json
├── sleeper/
│   └── players.json
└── yahoo/
    └── players.json


These files are generated locally each time the pipeline runs.

This keeps generated data separate from the source code and prevents temporary development 
data from being committed to the repository.

---

## Development Roadmap

The project will continue to evolve through incremental releases.

### v0.1.0 — Player Ingestion & Normalization

* [x] Multi-source synthetic player generation
* [x] Raw JSON ingestion
* [x] Provider normalization
* [x] Canonical Player model
* [x] Automated tests

### v0.2.0 — Core Fantasy Data Model

* [x] Team ingestion
* [x] Game ingestion
* [x] Player ingestion
* [x] Expanded canonical data models
* [x] Provider-specific data normalization
* [x] Unified ingestion pipeline
* [x] Automated normalization tests

### v0.3.0 — Data Quality & Analytics

* [ ] Data validation framework
* [ ] Bronze/Silver data architecture
* [ ] Analytics-ready datasets
* [ ] Data quality checks

### v0.4.0 — Infrastructure

* [ ] Docker containerization
* [ ] Database integration
* [ ] Reproducible development environment

### v0.5.0 — Interactive Analytics

* [ ] Interactive frontend
* [ ] Player and team analytics
* [ ] Pipeline/data monitoring

### v0.6.0 — Machine Learning

* [ ] Feature engineering
* [ ] Fantasy performance prediction
* [ ] Model evaluation
* [ ] Prediction interface

### v1.0.0 — Complete Fantasy Analytics Platform

The goal is to combine the ingestion, transformation, validation, analytics, infrastructure, visualization, 
and machine learning layers into one end-to-end fantasy sports analytics platform.

---

## Project Philosophy

This project is intentionally being built incrementally.

Rather than attempting to create the entire platform at once, each release introduces a working piece of 
the system that can be tested, documented, and demonstrated independently.

The long-term goal is not simply to build a fantasy football application, but to demonstrate practical 
data engineering concepts through a realistic, evolving project.
