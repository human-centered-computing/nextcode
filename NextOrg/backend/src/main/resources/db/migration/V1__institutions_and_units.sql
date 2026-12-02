CREATE TABLE institutions (
    id uuid PRIMARY KEY,
    institution_key varchar(100) NOT NULL UNIQUE,
    name varchar(200) NOT NULL,
    domain varchar(253) NOT NULL,
    website varchar(1000),
    active boolean NOT NULL DEFAULT true,
    version bigint NOT NULL DEFAULT 0,
    manual_override boolean NOT NULL DEFAULT false,
    created_at timestamp with time zone NOT NULL,
    updated_at timestamp with time zone NOT NULL
);
CREATE TABLE organization_units (
    id varchar(100) PRIMARY KEY,
    institution_id uuid NOT NULL REFERENCES institutions(id) ON DELETE RESTRICT,
    parent_id varchar(100),
    name varchar(200) NOT NULL,
    category varchar(24) NOT NULL,
    kind varchar(24) NOT NULL,
    source_url varchar(1000),
    active boolean NOT NULL DEFAULT true,
    selectable boolean NOT NULL,
    sort_order integer NOT NULL DEFAULT 0,
    version bigint NOT NULL DEFAULT 0,
    manual_override boolean NOT NULL DEFAULT false,
    created_at timestamp with time zone NOT NULL,
    updated_at timestamp with time zone NOT NULL,
    UNIQUE (institution_id,id),
    FOREIGN KEY(institution_id,parent_id) REFERENCES organization_units(institution_id,id) ON DELETE RESTRICT,
    CONSTRAINT org_kind CHECK(kind IN ('UNIT','PROGRAM','CATEGORY')),
    CONSTRAINT org_category CHECK(category IN ('ACADEMIC','ADMINISTRATIVE','PROGRAMS')),
    CONSTRAINT org_selectable CHECK(NOT selectable OR kind IN ('UNIT','PROGRAM')),
    CONSTRAINT org_parent_not_self CHECK(parent_id IS NULL OR parent_id<>id)
);
CREATE INDEX organization_units_institution_parent ON organization_units(institution_id,parent_id);
CREATE TABLE organization_changes (
    id uuid PRIMARY KEY,
    institution_id uuid NOT NULL,
    entity_id varchar(100) NOT NULL,
    entity_type varchar(24) NOT NULL,
    operation varchar(24) NOT NULL,
    actor_subject varchar(200) NOT NULL,
    version bigint NOT NULL,
    occurred_at timestamp with time zone NOT NULL
);
CREATE INDEX organization_changes_institution ON organization_changes(institution_id,occurred_at);
