---
name: CV editing in Canva
description: "Edits an existing CV on Canva: reads the design, fixes text
  and layout via connector, aligns blocks, and keeps it to a single page. Use it
  when the CV lives on Canva and needs improvement or adaptation, never
  inventing facts."
---

# Procedure

1. **Read the design.** Get the design ID from the link and open the Canva connector in read-only mode. Extract text, section order, and measurements of each element (left, top, width, height, font, fontSize, lineHeight, color, align).
   - Rule: work first on a complete read, because with columns text comes back out of order and you would fix the wrong sequence.

2. **Analyze.** Compare structure, roles, dates, typos, title consistency, and impact of experiences. Mark what is missing (numbers, languages, certifications, dates of individual roles) and ask with a short question.
   - Rule: never invent facts, dates, companies, or titles, because the CV must remain truthful.

3. **Prepare the separate ATS version.** Generate a single-column file, no photo, with standard sections and uniform dates (docx + pdf).
   - Rule: always keep this file distinct from the Canva design, because a two-column layout with a photo is not readable by ATS.

4. **Apply corrections to the design via connector.** Fix typos, standardize dates, reduce personal data to essentials (city, phone with prefix), translate section titles, fix role names. Use the element IDs read in step 1.
   - Rule: do not touch elements outside the area of the change, because any lateral shift breaks existing pagination.

5. **Align each new block to the column.** Reuse the same column text box (same left and width) with `textAlign: end`, so the right edge matches dates and company names.
   - Rule: do not leave left-aligned text in a right-aligned column, because it appears offset even if it is in the right place.

6. **Set font and hierarchy.** Title on a separate line, uppercase, bold, smaller than entries; entries in regular; body no less than 12–13 px; lineHeight ~1.4; consistent color (gray for secondary text).
   - Rule: do not go below 9 pt to fit the block, because text becomes unreadable: better to restructure or shorten.

7. **Change the font family manually.** The editing connector does not change the family: open the Canva editor, select elements, and apply the same typeface as the rest of the CV.
   - Rule: do not save yet: first go through verification step 9.

8. **Space vertically.** Place the new block 5–10 px from the previous element.
   - Rule: do not leave it inside the spacing of an entry without declaring it, because it looks like it belongs to that experience.

9. **Systematic verification on the preview, before saving.** Render the updated design preview and check, element by element, comparing measurements (left, top, width, height) and not just the visual appearance:
   - **Overlaps:** no pair of boxes intersects, neither between texts nor between text and divider lines or icons.
   - **Overflowing text:** each box stays within its column and does not exceed the margin or the next block; if a line wraps, recalculate expected height and reposition accordingly.
   - **Alignment between blocks:** elements in the same column share the same edge (right or left) and vertical spacing is consistent (5–10 px).
   - **Single page, hierarchy, and readability:** single page, title heavier than entries, body readable.
   - Rule: fix measurements, re-render, and repeat the check until the preview is clean; one shift can create another, so do not stop at the first pass.
   - Rule: if the connector does not offer the preview, use the editor screenshot or export a preview: do not save blindly.

10. **Keep a single page.** Check the number of pages in the design and delete empty ones before export.
    - Rule: always delete empty pages before exporting, because the PDF would come out on multiple pages even without content.

11. **Save and confirm.** Save the design only after the step 9 check and verify that Canva confirms the save.
    - Rule: unsaved changes are lost on close, so a clean preview is not valid unless it has been saved.

12. **For graphic review, delegate.** Pass to a graphic agent the exact element measurements (position, box, font, body, color) and previews, asking for cause of the problem and fixes by priority.
    - Rule: pass measured numbers, not impressions, because a review without measurements leads to random fixes.

# Expected result

- Improved CV, with changes explained one by one and a short list of remaining weak points.
- Updated and saved Canva design, on a single page, plus the separate ATS file.
- Direct and concrete language: every criticism comes with the proposed fix.
- Do not send the CV to third parties, do not apply, do not publish anything without explicit ok; do not promise interviews.

# Final verification

- Preview checked and clean (no overlaps, no overflowing text, aligned blocks) before the final save.
- Single page, no element out of column or overlapping.
- Right edge aligned, visible hierarchy, readable body, same typeface as the rest of the CV.
- No fact added that was not already in the original CV.