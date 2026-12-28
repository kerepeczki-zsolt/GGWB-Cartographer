# GitHub Pages decision sheet

Status: **Pages NOT enabled.** Separate decision, pending formal
licence clarification. The atlas stays on `feat/web-atlas-v2`.

## Licence state (checked 2026-12-27)

- Gravity Spy volunteer classifications
  (Zenodo 10.5281/zenodo.13904422): CC BY-NC-ND 4.0.
- Updated training set (Zenodo 10.5281/zenodo.1476551):
  CC BY 4.0. Different dataset; its licence does not transfer.
- Atlas preview images come from Zooniverse Panoptes subjects;
  subject metadata carries no licence field and no explicit
  licence for these images was found. `licence` therefore stays
  explicit `N/A` (`missing_in_source`) on 105/105 cards, with the
  distinction in `licence_note`.

## Decision rule

Public Pages publication only after one of:
1. written/official licence or permission for the preview images
   from the Gravity Spy team, or
2. restricting publication to material with clear rights
   (own code, own text, aggregate numbers) without the preview
   images.

Until then: no Pages, no public hosting of the card images.
Static hosting also has no server-side authentication; owner
login/registration would require a separate auth/backend layer
and is not claimed by this static atlas.

## Closure (2026-12-28)

Decision sheet closed with the preview-image licence at explicit
N/A on 105/105 cards. Recommendation: public hosting of the card
images stays prohibited until condition 1 or 2 above is met;
Pages remains NOT enabled. This is a conditional-permission path,
not a permanent ban on publishing own code, text and aggregate
numbers.
