# NextOrg

[English](README.md) · [Deutsch](README.de.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md)

> This private repository is initialized from the Framework specification. Implementation, release and operational readiness require separate review. The original Framework material and history are preserved.
>
> [Source specification](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextOrg/README.md) · [Planning and analysis](https://github.com/human-centered-computing/nextroadmap/tree/main/NextOrg)

> **Localization standard:** English is the canonical, default and fallback language; German, Turkish and Arabic are required selectable translations. Existing additional languages may be retained. See [HCC policy](https://github.com/human-centered-computing/.github/blob/main/POLICIES.md#10-multilingual-and-universal-design).

## Repository and module dependencies

- **Independent product repository:** [NextOrg](https://github.com/human-centered-computing/nextorg)
- [Framework repository catalog](https://github.com/human-centered-computing/nextlife-framework/blob/main/README.md)

**Related modules and repositories (design references; not proof of runtime integration):**

- [NextID](https://github.com/human-centered-computing/nextid) · [Framework specification](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextID/README.md)
- [NextRole](https://github.com/human-centered-computing/nextrole) · [Framework specification](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextRole/README.md)
- [NextPerson](https://github.com/human-centered-computing/next-person) · [Framework specification](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextPerson/README.md)

## Purpose

NextOrg is the NextLife application workspace for organization structures, organizational units, and membership relationships.

## Design and acceptance criteria (proposed)

Specify organizational hierarchy, membership, scope of responsibility and historical changes. Organizational membership alone must not grant unrestricted access.

## Architecture

Application-specific configuration, interfaces, and integrations belong here. Shared open-source Core components should remain independently versioned and be referenced through the central [Core catalog](https://github.com/human-centered-computing/nextlife-framework/blob/main/Core/README.md), rather than copied into this module.

## Existing work

The personal NextLife repository contains an [existing NextOrg app workspace](https://github.com/muratdelen/NextLife/tree/main/apps/NextOrg). It is a reference for later assessment and migration; **its source code and configuration have not been copied here**. Review dependencies, licenses, privacy, and secrets before any migration.

**Status:** Institution API implemented in development; administration UI and integrated deployment remain pending.

## Implemented institution API (development)

The Java 21 API now persists institutions and units in PostgreSQL. Each unit references its institution UUID. Schema 2 seed data comes from NextConfig; startup inserts missing records and preserves manual edits and deletion markers. Inactive ancestors hide descendants from the routing directory. Membership and the administration interface are not implemented yet. This version has not been deployed to the local Docker stack.

Verified NextID tokens require audience `nextorg-api`, an explicit operation role, and `institution_id` or `institution_ids`. Roles are `nextorg.view`, `nextorg.create`, `nextorg.update`, `nextorg.deactivate`, `nextorg.delete`. The optional `nextorg.global` changes scope only; it grants no operation. General administrator aliases grant nothing. Configure role assignments in NextRole/NextID; no user automatically receives these permissions.

Metadata updates cannot change active state. Deactivation/reactivation require `nextorg.deactivate`. Permanent deletion requires `nextorg.delete`, an inactive record and no dependent units. Revisions prevent stale updates; changes retain operation, actor subject, entity ID and timestamp. Feedback snapshots remain in NextVoice.

Endpoints: `/api/nextorg/institutions`, `/{institutionId}`, and `/{institutionId}/units[/{unitId}]`. Create uses POST, metadata update uses PUT with `?version=`, state changes use POST to `/activate` or `/deactivate` with `{"version":0}`, real deletion uses DELETE with `?version=`. Institution creation uses POST to the institution UUID path. All endpoints require authentication except `/actuator/health`.

Local API launch: copy `.env.example` to `.env`, supply a private password, reachable trusted NextID JWKS endpoint and absolute NextConfig catalog path, then run `docker compose --env-file .env up -d --build`. The API is bound to loopback port 8199. A self-signed local NextID certificate requires an explicitly configured JVM trust store or an institution Docker network with the trusted internal keys endpoint. Do not disable issuer or signature validation. `mvn -f backend/pom.xml verify` runs the API tests. This is an API development deployment, not a completed administration UI or production release.

## Scoped routing reader

A separate `GET /api/nextorg/routing-targets?institutionId=<uuid>` endpoint exposes only active routing hierarchy metadata. It requires the dedicated `nextorg.routing.read` role plus matching institution scope and NextOrg audience; management `view` alone does not grant it. A reader has no management rights. This supports NextVoice without giving feedback authors organization administration permissions. Regression suite: 19 tests pass.
