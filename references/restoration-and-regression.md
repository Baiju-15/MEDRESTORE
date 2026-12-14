# MEDRESTORE — Operational reference

## Evidence ledger (internal, never appended to PDF)
For each page: logical sequence, printed number, full-page file, source rectangle, orientation, expected sections, expected figures and caption identities, intended blank space, font/palette notes. For each figure: unique ID, page, source file/hash, crop coordinates in original pixels, alternate source, class (drawing/photo/radiology/histology), label fingerprint, transformation sequence, destination rectangle, rendered comparison result. Mark unknowns explicitly. Do not rely solely on image similarity or file names to infer identity. A deliberately repeated figure has a distinct placement ID but may share source ID. Use exact source for each occurrence.

## Restoration decision tree
- Native PDF: preserve vector/text content and extract figures without rasterizing unnecessarily. Do not strip printed material accidentally.
- Photo: rotate, identify page boundaries, rectify perspective only when supported by visible geometry. Do not treat a partially visible page as complete.
- Illustration on paper: sample verified paper margins; estimate per-channel low-frequency illumination from known background; apply conservative color normalization. Build a connected-from-border mask restricted to verified background, manually protect foreground where needed, feather only the background edge. Composite against actual page color. Do not use a blanket RGB white threshold. Review a difference preview and original at high zoom; revert if any foreground damage.
- Clinical field/radiology/histology: protect full meaningful image field; never apply illustration transparency or local anatomy-selective enhancement. Preserve labels and markers. When background is ambiguous, preserve original crop and report visible residue.
- Moiré: consider mild channel-specific low-pass or localized frequency filtering only if the screen pattern is separable from medical features. Compare label strokes and fine anatomical detail; avoid irreversible processing. No generative repairs.

## Release test matrix
| Test | Evidence required | If failed |
|---|---|---|
| Wrong page/figure (especially oral cavity 6 and 10) | Full-page anchor and matching close-up labels | Rebind correct original and inspect all placements |
| Swapped uploads | Printed numbering plus section continuity | Reorder pages, not zoom files |
| AI substitute | Original asset path, crop and transform ledger | Remove substitute; recover original or block |
| Clipped anatomy/labels | Side-by-side at zoom | Expand crop or use complete original |
| Gray/white rectangle on paper | Render corners/edges and compare destination | Re-mask only paper, preserve foreground |
| Damaged diagnostic field | Compare entire photo/radiograph/histology field | Revert to original source crop |
| App title/controls | Inspect top and bottom of each render | Remove UI only, preserve printed title/footer |
| Wrong font/colour | Compare source and rendered specimens | Tune closest legal font; disclose approximation |
| Wrong content | Source line and table-cell verification | Correct exact transcription, no silent medical edits |
| Extra warning/cover/page | Exact count and complete render inspection | Remove unrequested content |
| PNG instead of PDF | Actual PDF signature, parser, render, attachment | Compile PDF; no fake link |
| Revision regression | Before/after unaffected page render comparison | Restore unchanged pages and re-audit |

## Audit commands
When local Python and PyMuPDF are available, run from the skill root:
`python scripts/audit_pdf.py final.pdf --expected-pages 10 --out-dir audit_render --dpi 160`
Use the user's actual expected count in place of 10. Inspect every PNG against source and read audit.json. A structural PASS does not verify text, medical fidelity, image provenance, background blending or page ordering. If PyMuPDF is absent, use installed PDF tools (pdfinfo, pdftoppm, pypdfium2, etc.) without assuming network installation is available. Never present audit images instead of final PDF. No network requests are required by the script.
