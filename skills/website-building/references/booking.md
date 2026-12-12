<!-- Split from the research "Professional Website Standards for a Claude Code Skill" (checked 2026-12-07). Numbers in [brackets] are sources in sources.md. -->

# Module C: Booking

- Embed a scheduler (Cal.com or Calendly) on a dedicated Book page, with service, duration, and price visible before the calendar. [C]
- Show cancellation/no-show policy next to the booking widget. [C]
- Confirm by email with an `.ics` attachment and a reminder 24 hours before. [C]
- Check that the embedded widget meets 2.2 AA (keyboard, labels, contrast); third-party widgets are part of your conformance claim. [E: WCAG conformance requirement 5]
- Lazy-load the booking iframe below the fold, or load it on click, to protect INP and LCP. [C, web.dev]
