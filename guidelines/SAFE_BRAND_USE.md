# Safe Brand Use Guidelines

## Do
- Keep `ALEXIS` on line 1 and `CASTREJON` on line 2 across hero and header lockups.
- Use the locked palette (`#F5F5F4`, `#A3A3A3`, `#1F1F1F`) and `Space Mono` (`700`) for blueprint/keycap surfaces.
- Validate every automated render against `scripts/validate_manifest.py` before promoting to `assets/master/`.

## Don't
- Do not promote renders with `detected_render_defect` flags out of `assets/audit/`.
- Do not inject unrequested slogans, placeholders, or watermarks inside the preview box.
