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

    campus_id INTEGER
        REFERENCES campuses(id),

    discord_id VARCHAR(100) UNIQUE,

    is_active BOOLEAN NOT NULL DEFAULT TRUE,

    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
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

    message VARCHAR(280) NOT NULL,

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

    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CHECK (giver_id <> receiver_id)
);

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
        REFERENCES users(id),

    kind VARCHAR(20) NOT NULL
        CHECK (
            kind IN (
                'clap',
                'fire',
                'bulb',
                'heart'
            )
        ),

    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    PRIMARY KEY (kudos_id, user_id)
);


CREATE TABLE reports (
    id SERIAL PRIMARY KEY,

    kudos_id INTEGER NOT NULL
        REFERENCES kudos(id),

    reporter_id INTEGER NOT NULL
        REFERENCES users(id),

    reason TEXT NOT NULL,

    status VARCHAR(20) NOT NULL DEFAULT 'open'
        CHECK (
            status IN ('open', 'resolved')
        ),

    resolution VARCHAR(20),

    resolved_by INTEGER
        REFERENCES users(id),

    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    UNIQUE (kudos_id, reporter_id)
);



CREATE TABLE notifications (
    id SERIAL PRIMARY KEY,

    user_id INTEGER NOT NULL
        REFERENCES users(id),

    kudos_id INTEGER NOT NULL
        REFERENCES kudos(id),

    kind VARCHAR(50) NOT NULL,

    is_read BOOLEAN NOT NULL DEFAULT FALSE,

    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);



CREATE TABLE digests (
    id SERIAL PRIMARY KEY,

    week_key VARCHAR(10) NOT NULL,

    campus_id INTEGER
        REFERENCES campuses(id),

    payload JSONB NOT NULL,

    generated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);