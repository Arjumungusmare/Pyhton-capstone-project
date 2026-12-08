CREATE TABLE campuses (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE
);


CREATE TABLE users (
    id SERIAL PRIMARY KEY,

    name VARCHAR(100) NOT NULL,

    email VARCHAR(255) NOT NULL UNIQUE,

    password_hash TEXT NOT NULL,

    role VARCHAR(20) NOT NULL
        CHECK (
            role IN (
                'member',
                'campus_admin',
                'org_admin'
            )
        ),

    campus_id INTEGER NOT NULL
        REFERENCES campuses(id),

    discord_id VARCHAR(100) UNIQUE,

    is_active BOOLEAN NOT NULL DEFAULT TRUE,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);


CREATE TABLE tags (
    id SERIAL PRIMARY KEY,

    name VARCHAR(50) NOT NULL UNIQUE,

    is_active BOOLEAN NOT NULL DEFAULT TRUE
);


CREATE TABLE kudos (
    id SERIAL PRIMARY KEY,

    giver_id INTEGER NOT NULL
        REFERENCES users(id),

    receiver_id INTEGER NOT NULL
        REFERENCES users(id),

    message TEXT NOT NULL,

    week_key VARCHAR(10) NOT NULL,

    status VARCHAR(20) NOT NULL DEFAULT 'visible'
        CHECK (
            status IN (
                'visible',
                'hidden',
                'withdrawn'
            )
        ),

    hidden_reason TEXT,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CHECK (giver_id <> receiver_id),

    CHECK (
        char_length(message) >= 10
        AND char_length(message) <= 280
    )
);


CREATE INDEX idx_kudos_giver_week
ON kudos(giver_id, week_key);


CREATE TABLE kudos_tags (
    kudos_id INTEGER NOT NULL
        REFERENCES kudos(id)
        ON DELETE CASCADE,

    tag_id INTEGER NOT NULL
        REFERENCES tags(id),

    PRIMARY KEY (kudos_id, tag_id)
);


CREATE TABLE reactions (
    kudos_id INTEGER NOT NULL
        REFERENCES kudos(id)
        ON DELETE CASCADE,

    user_id INTEGER NOT NULL
        REFERENCES users(id)
        ON DELETE CASCADE,

    kind VARCHAR(20) NOT NULL
        CHECK (
            kind IN (
                'clap',
                'fire',
                'bulb',
                'heart'
            )
        ),

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    PRIMARY KEY (kudos_id, user_id)
);


CREATE TABLE reports (
    id SERIAL PRIMARY KEY,

    kudos_id INTEGER NOT NULL
        REFERENCES kudos(id)
        ON DELETE CASCADE,

    reporter_id INTEGER NOT NULL
        REFERENCES users(id)
        ON DELETE CASCADE,

    reason TEXT NOT NULL,

    status VARCHAR(20) NOT NULL DEFAULT 'open'
        CHECK (
            status IN (
                'open',
                'resolved'
            )
        ),

    resolution VARCHAR(20),

    resolved_by INTEGER
        REFERENCES users(id),

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    UNIQUE(kudos_id, reporter_id)
);


CREATE TABLE notifications (
    id SERIAL PRIMARY KEY,

    user_id INTEGER NOT NULL
        REFERENCES users(id)
        ON DELETE CASCADE,

    kudos_id INTEGER NOT NULL
        REFERENCES kudos(id)
        ON DELETE CASCADE,

    kind VARCHAR(50) NOT NULL,

    is_read BOOLEAN NOT NULL DEFAULT FALSE,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);


CREATE TABLE digests (
    id SERIAL PRIMARY KEY,

    week_key VARCHAR(10) NOT NULL,

    campus_id INTEGER
        REFERENCES campuses(id),

    payload JSONB NOT NULL,

    generated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    UNIQUE(week_key, campus_id)
);