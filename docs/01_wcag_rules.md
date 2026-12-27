# WCAG 2.1/2.2 Success Criteria (55 entries)

Core WCAG 2.1 and 2.2 Level A and AA success criteria with principle, automation status, and plain-English checks.

Machine-readable files: [`../data/01_wcag_rules.csv`](../data/01_wcag_rules.csv) and [`../data/01_wcag_rules.json`](../data/01_wcag_rules.json).

| Criterion code | Criterion name | Level | Principle | Auto checkable | Plain english summary |
| --- | --- | --- | --- | --- | --- |
| 1.1.1 | Non-text Content | A | Perceivable | Partial | Provide meaningful alt text for images, icons, and graphics |
| 1.2.1 | Audio-only and Video-only | A | Perceivable | Manual | Supply text transcript or audio track for prerecorded media |
| 1.2.2 | Captions (Prerecorded) | A | Perceivable | Partial | Add synchronized captions to prerecorded videos |
| 1.2.3 | Audio Description or Media Alternative | A | Perceivable | Manual | Describe key visual events in video content |
| 1.2.4 | Captions (Live) | AA | Perceivable | Manual | Provide real-time captions for live streams |
| 1.2.5 | Audio Description (Prerecorded) | AA | Perceivable | Manual | Narrate essential visual details in prerecorded video |
| 1.3.1 | Info and Relationships | A | Perceivable | Partial | Use semantic HTML headings, lists, labels, and tables |
| 1.3.2 | Meaningful Sequence | A | Perceivable | Manual | Ensure DOM reading order matches visual layout |
| 1.3.3 | Sensory Characteristics | A | Perceivable | Manual | Avoid instructions relying solely on shape, color, or location |
| 1.3.4 | Orientation | AA | Perceivable | Partial | Support both portrait and landscape viewports |
| 1.3.5 | Identify Input Purpose | AA | Perceivable | Auto | Add autocomplete attributes to common personal data inputs |
| 1.4.1 | Use of Color | A | Perceivable | Partial | Do not convey errors or links using color alone |
| 1.4.2 | Audio Control | A | Perceivable | Partial | Let users pause or mute auto-playing audio >3 seconds |
| 1.4.3 | Contrast (Minimum) | AA | Perceivable | Auto | Ensure >= 4.5:1 text contrast (3:1 for large text) |
| 1.4.4 | Resize Text | AA | Perceivable | Partial | Allow 200% zoom without losing content or function |
| 1.4.5 | Images of Text | AA | Perceivable | Manual | Use real HTML text instead of baked-in text images |
| 1.4.10 | Reflow | AA | Perceivable | Partial | Avoid horizontal scrolling at 320px CSS width |
| 1.4.11 | Non-text Contrast | AA | Perceivable | Partial | Maintain >= 3:1 contrast for UI borders, icons, and focus rings |
| 1.4.12 | Text Spacing | AA | Perceivable | Partial | Prevent clipping when users increase line/letter spacing |
| 1.4.13 | Content on Hover or Focus | AA | Perceivable | Manual | Tooltips must be dismissible, hoverable, and persistent |
| 2.1.1 | Keyboard | A | Operable | Partial | Every interactive control must work with keyboard alone |
| 2.1.2 | No Keyboard Trap | A | Operable | Manual | Users must be able to tab out of modals and widgets |
| 2.1.4 | Character Key Shortcuts | A | Operable | Manual | Allow remapping or disabling single-key shortcuts |
| 2.2.1 | Timing Adjustable | A | Operable | Manual | Let users extend or turn off session timeouts |
| 2.2.2 | Pause, Stop, Hide | A | Operable | Partial | Provide pause controls for carousels and animations |
| 2.3.1 | Three Flashes or Below Threshold | A | Operable | Manual | Never flash more than 3 times per second |
| 2.4.1 | Bypass Blocks | A | Operable | Auto | Include a 'Skip to main content' link at top of page |
| 2.4.2 | Page Titled | A | Operable | Auto | Give every page a unique descriptive <title> |
| 2.4.3 | Focus Order | A | Operable | Manual | Ensure Tab moves logically through controls |
| 2.4.4 | Link Purpose (In Context) | A | Operable | Partial | Replace generic 'Click here' with descriptive anchor text |
| 2.4.5 | Multiple Ways | AA | Operable | Manual | Provide search, nav menu, or sitemap to reach pages |
| 2.4.6 | Headings and Labels | AA | Operable | Partial | Use clear, accurate headings and form labels |
| 2.4.7 | Focus Visible | AA | Operable | Partial | Show a clear visible focus ring on interactive elements |
| 2.4.11 | Focus Not Obscured (Minimum) | AA | Operable | Partial | Sticky headers/banners must not completely hide focused item |
| 2.5.1 | Pointer Gestures | A | Operable | Manual | Offer single-pointer alternative to drag/pinch gestures |
| 2.5.2 | Pointer Cancellation | A | Operable | Manual | Fire click actions on pointer-up, not pointer-down |
| 2.5.3 | Label in Name | A | Operable | Auto | Accessible name must include visible button text |
| 2.5.4 | Motion Actuation | A | Operable | Manual | Provide UI alternatives to shake/tilt device actions |
| 2.5.7 | Dragging Movements | AA | Operable | Manual | Add click alternatives for sliders and drag-and-drop |
| 2.5.8 | Target Size (Minimum) | AA | Operable | Auto | Keep touch/click targets at least 24x24 CSS px |
| 3.1.1 | Language of Page | A | Understandable | Auto | Set valid lang attribute on the <html> element |
| 3.1.2 | Language of Parts | AA | Understandable | Partial | Mark foreign-language quotes with inline lang attributes |
| 3.2.1 | On Focus | A | Understandable | Manual | Focusing an input must not unexpectedly submit or navigate |
| 3.2.2 | On Input | A | Understandable | Manual | Changing a select/checkbox must not redirect unexpectedly |
| 3.2.3 | Consistent Navigation | AA | Understandable | Manual | Keep header/nav order consistent across pages |
| 3.2.4 | Consistent Identification | AA | Understandable | Manual | Label identical icons and controls consistently |
| 3.2.6 | Consistent Help | A | Understandable | Manual | Place contact/help links in a consistent spot |
| 3.3.1 | Error Identification | A | Understandable | Partial | Describe form validation errors clearly in text |
| 3.3.2 | Labels or Instructions | A | Understandable | Auto | Associate visible <label> with every form field |
| 3.3.3 | Error Suggestion | AA | Understandable | Manual | Explain how to fix invalid form inputs |
| 3.3.4 | Error Prevention (Legal, Financial) | AA | Understandable | Manual | Allow review/undo before final legal or payment submit |
| 3.3.7 | Redundant Entry | A | Understandable | Manual | Do not ask users to retype data already provided |
| 3.3.8 | Accessible Authentication (Minimum) | AA | Understandable | Manual | Avoid cognitive puzzles/blocked paste in login flows |
| 4.1.2 | Name, Role, Value | A | reliable | Auto | Ensure custom ARIA widgets expose valid roles & states |
| 4.1.3 | Status Messages | AA | reliable | Partial | Announce toast/cart updates via aria-live regions |

To add or fix a row, edit `data/01_wcag_rules.csv` and open a pull request.