-- India Defence Import-Export Analytics — SQLite schema (Module 2)
-- Source CSVs live in data/; src/build_db.py loads them into defence.db
-- (the .db file is a build artefact and is not committed to the repo).

DROP TABLE IF EXISTS supplier_shares;
CREATE TABLE supplier_shares (
    period                    TEXT NOT NULL,   -- 5-year SIPRI period, e.g. 2021-25
    supplier                  TEXT NOT NULL,
    share_of_india_imports_pct REAL NOT NULL CHECK (share_of_india_imports_pct BETWEEN 0 AND 100),
    source_name               TEXT NOT NULL,
    source_url                TEXT NOT NULL,
    note                      TEXT,
    PRIMARY KEY (period, supplier)
);

DROP TABLE IF EXISTS india_import_position;
CREATE TABLE india_import_position (
    period                                 TEXT PRIMARY KEY,
    global_import_share_pct                REAL NOT NULL,
    global_rank                            INTEGER NOT NULL,
    import_volume_change_pct_vs_prev_period REAL,
    source_name                            TEXT NOT NULL,
    source_url                             TEXT NOT NULL,
    note                                   TEXT
);

DROP TABLE IF EXISTS exports_production;
CREATE TABLE exports_production (
    financial_year               TEXT PRIMARY KEY,  -- e.g. 2025-26
    fy_start_year                INTEGER NOT NULL,  -- 2025, for sorting/math
    defence_exports_crore        INTEGER,           -- NULL = not in sourced data
    indigenous_production_crore  INTEGER,
    source_name                  TEXT NOT NULL,
    source_url                   TEXT NOT NULL,
    note                         TEXT
);

DROP TABLE IF EXISTS defence_budget;
CREATE TABLE defence_budget (
    financial_year       TEXT PRIMARY KEY,
    fy_start_year        INTEGER NOT NULL,
    total_budget_crore   INTEGER NOT NULL,
    capital_outlay_crore INTEGER NOT NULL,
    estimate_type        TEXT NOT NULL,   -- BE = Budget Estimate
    source_name          TEXT NOT NULL,
    source_url           TEXT NOT NULL,
    note                 TEXT
);
