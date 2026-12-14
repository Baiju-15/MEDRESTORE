# MEDRESTORE v2.0
Import this ZIP into Gemini Skills (or import SKILL.md alone if needed). All operational requirements are in SKILL.md; the reference adds implementation checks and the optional offline Python script validates PDF structure and renders pages. The script requires PyMuPDF already available in the execution environment. No source medical images are bundled: attach original pages and zooms to each task. No network access is required by the script.

Single command after all source batches are attached:
RESTORE MEDICAL NOTES — all sources uploaded; recreate and deliver the verified PDF.

If desired, append topic and expected page count in the same sentence. The skill automatically infers these when clear. For multipart batches, say more images coming and authorize only after the final upload. For corrections, use the skill with the prior PDF and original source, identifying the defect.

The skill is an instruction package, not a fully autonomous standalone PDF application. Gemini must have access to original file bytes, local processing, PDF writing/rendering and attachment capabilities. A structural audit is not a medical or visual accuracy certificate. No error-free execution can be guaranteed. Do not use generated figures as a fallback.
