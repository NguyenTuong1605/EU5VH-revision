# EU5VH v1.4.10 Delivery Scope Decision

- **Decision date:** 2027-01-02
- **Decision basis:** Project Owner direction in this session
- **Target localization baseline:** `6d3c89da57b0a1f718e7c0f3cd10a52b6685730c`
- **English source commit:** `f00d85d3c54c3f138d0034020319c7b53dc58815`
- **English source tree:** `e773aec22190b5e53a95ce136fb4d01e1f630e1b`
- **Source manifest:** `documentation/technical-integrity/EU5_V1.4.10_SOURCE_MANIFEST.json`
- **Disposition:** Scope decided; this is not release acceptance or release authorization.

## In-scope files

The delivery scope consists of exactly the 584 `.yml` files listed in the pinned
source manifest. Each target file maps to the identical relative path after
removing the `source/` prefix. A file absent from the source manifest is not
part of this delivery scope unless a later scope decision explicitly adds it.

The source snapshot, manifest, and English `source/` files are immutable inputs
to localization work and must not be changed by this scope decision.

## Target-only file decision

`Europa Universalis V Viet hoa/events/diplomacy/grand_embassy_l_english.yml`
contains 41 localization keys, but the pinned v1.4.10 source has no file at
that path. The migration record lists this exact path in `removed_files`;
the current source instead has
`source/events/expeditions/grand_embassy_l_english.yml`.

**Decision: do not include the target-only diplomacy file in the v1.4.10
delivery.** Remove it from the active target localization tree. Its prior
contents remain recoverable from Git history; do not copy the old file or its
values wholesale. The canonical expeditions file remains in scope through the
source-manifest path mapping. A subsequent key-by-key review found 31 exact
key aliases at the canonical path and 10 keys absent from the pinned source;
see [SURPLUS_KEY_DISPOSITION.md](./SURPLUS_KEY_DISPOSITION.md). The file is
not a blanket alias.

Any future target-only file must be excluded from a release candidate until its
source correspondence and disposition are reviewed. It must not be silently
deleted or treated as an alias.

## Validation boundary

This decision resolves file membership only. It does not approve translations,
empty values, token mismatches, terminology, or the release itself. The
translation QA audit and release gate must be rerun against the resulting
candidate; any remaining blocked findings require separate review and
disposition.

The earlier `translation-delivery-scope.csv` and queue summary record the
target-only file as pending at their pinned audit baseline. They remain
historical evidence for that baseline; this decision supersedes their pending
disposition for the current candidate.

## Key-level disposition follow-up (2027-01-02)

The historical 2,468 comparison extras and the 41 keys in the target-only file
were classified against the pinned source manifest. The review found 174
aliases/moved keys and 2,335 obsolete/out-of-scope keys; no new content was
validated for inclusion. The active target already reflects these dispositions
and still matches the manifest key set. Per-key evidence and the pending
reviewer status are recorded in
[SURPLUS_KEY_DISPOSITION.md](./SURPLUS_KEY_DISPOSITION.md) and
[surplus-key-disposition.csv](./surplus-key-disposition.csv).
