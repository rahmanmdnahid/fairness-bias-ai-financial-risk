# Data governance and release boundaries

## What is excluded
- The source dataset and any export of it
- Customer-level or agreement-level records, identifiers, names and contact details
- Real dealer names and dealer identifiers (pseudonyms such as "Dealer A" are used instead), and the company name ("Company X")
- The source organization's name
- Row-level model outputs, and any chart or table that labels individual dealers or cities

## What is included
- Aggregate statistics (portfolio-level, year-level, state-level and anonymous dealer-level summaries)
- Aggregate charts without dealer or customer labels (see `figures/README.md`)
- Generic code and a fully synthetic data generator

## Handling of states
State-level aggregate results are included because the research question concerns geographic groups. Dealer-level results are published only under pseudonyms (Dealer A, B, C, ...); the alias key is kept private. City-level results are not published.

## Residual risk
Aggregate results, especially in combination (record counts, date ranges, product type, state footprint), can still be commercially sensitive or indirectly identifying. Publication of this repository requires authorization from the data owner. The repository history should contain none of the excluded material.

## Before any future update
Re-check every new figure and table for dealer, city, customer or company labels, and keep the ignore rules in `.gitignore` in place.
