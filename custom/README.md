# NextCode customization layer

Upstream: `nextopensource/Core/NextCode-Core/source`, Forgejo v17.0.2,
commit `eea4b0052f24f5ee986b46c00ebf30bdbbf654cb`.

Core remains unchanged. NextCode owns the custom/header template and shell script.
The header uses Core's supported template hook; the script is served by Core's
custom/public asset overlay. NextDesign owns shared visual tokens and CSS.

The left panel reuses Core-rendered navigation links and labels, so disabled
features remain absent. Administration appears only when Core renders its link.
Profile, notifications, logout forms and repository tabs retain native handlers.
The header links back to NextLife. Filtering and the mobile drawer operate locally.

Deploy using the NextConfig frontend apply helper; it reuses the existing Compose
project and mounts these files without changing databases, upstream versions or
SSO settings. The rootless image is pinned to the registered Core release; this
change does not rebuild or modify upstream source.

Navigation update: NextLife module registry (`/api/modules`) feeds the left panel.
Core navigation links remain in the original navbar. Only its logo image changes.

## Private analysis panel

The native repository file workspace has a collapsed **Private analyses**
section. Until a scoped backend is connected, it only explains that access is
unavailable. It adds no route, action, request, credentials, or draft storage,
and does not read analysis data from the URL, page attributes, or browser
storage. Native Git and repository forms are unchanged.

The renderer can display a bounded fixture record as literal text when the
expected institution and workspace match the response. That comparison is a
display check, not authorization. Before connecting content, a trusted backend
must verify the signed identity, tenant, project and specific permissions.
NextDeveloper's institutional database remains canonical for analyses,
versions, and review. A future scoped read/draft flow may appear here, without
copying records into Git or Forgejo or syncing to GitHub. Export remains an
explicit, separately authorized decision in NextDeveloper on exact reviewed
bytes and an approved destination; this panel cannot export.
