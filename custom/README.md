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
