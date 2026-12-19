CREATE TABLE audit_log (
    id         BIGSERIAL PRIMARY KEY,
    actor      TEXT        NOT NULL,
    action     TEXT        NOT NULL,
    entity     TEXT        NOT NULL,
    entity_id  BIGINT      NOT NULL,
    at         TIMESTAMPTZ NOT NULL DEFAULT now()
);
-- The orders service connects with a role that can only INSERT here.
