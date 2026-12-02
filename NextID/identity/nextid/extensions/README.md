# Product extensions

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

Optional extensions belong here. Each extension is versioned and undergoes compatibility, privacy and security review before inclusion.

The NextLog event listener is migrated from the user-owned NextID product. It is compiled against the exact NextOpenSource Core jars used in the image, without changing or fetching another upstream baseline. The Core remains pinned by core.lock.

The provider is packaged but is not activated by the generic pilot realm. Institution configuration controls listener activation and supplies the destination and API key at runtime. No secrets or institutional policies belong in this source directory. Local delivery is best effort and does not replace a durable independent audit trail.
