-- SQLite schema for Bulgarian labor-market leads pipeline
-- Candidates hold scored profiles; leads track commercial packaging.

CREATE TABLE IF NOT EXISTS candidates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    trade TEXT,
    region TEXT,
    city TEXT,
    experience_years INTEGER,
    languages TEXT,
    permit_status TEXT,
    phone TEXT,
    source TEXT,
    score TEXT,          -- green / yellow / red
    reason TEXT,
    verified TEXT,       -- pending / confirmed / rejected
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS leads (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    candidate_id INTEGER NOT NULL,
    status TEXT,         -- new / contacted / sold / rejected
    notes TEXT,
    sold_to TEXT,
    price REAL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (candidate_id) REFERENCES candidates(id)
);

-- Useful indexes
CREATE INDEX IF NOT EXISTS idx_candidates_score ON candidates(score);
CREATE INDEX IF NOT EXISTS idx_candidates_trade ON candidates(trade);
CREATE INDEX IF NOT EXISTS idx_leads_status ON leads(status);
