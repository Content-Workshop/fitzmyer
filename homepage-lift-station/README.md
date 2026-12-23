# Fitzmyer: homepage update and Industrial Lift Station page (concept mockups)

From the 12/22/2026 call with Stephen Fitzmyer Jr. (Christina Rowell, Ryan Payne). The meeting's action item was mockups of two homepage versions (side by side and stacked) and of the new lift station page, sent to Stephen and his uncle for approval. Work is scheduled to start the first week of January.

Open `index.html` in a browser. The bar at the top switches between the three views (`#home-side`, `#home-stacked`, `#lift-station`), switches the Industries Served style, and turns the yellow change notes on or off.

## Sources
| Content | Source |
|---|---|
| Gorman-Rupp spotlight and all lift station page copy | Client Word draft "GR Lift Station - Pump Manufacturers Draft 1" (used as written, with light punctuation cleanup) |
| Station photo (`img/gr-lift-station.jpg`) | Same Word draft |
| Industries Served (10 sectors, photos, heading and subline) | Client sheet "Industries Served" (PDF); photos in `img/industry-*.jpg` |
| Header, hero, cards, pump grid, testimonials, contact section, footer | Live fitzmyer.com, rebuilt to match: fonts, colors, sizes and spacing measured from the live page on 12/23/2026. Images in `img/site/` (logo, hero photos, pump thumbnails) are the live site's own files. Icons are Font Awesome 5.15.3, as on the live site. |

## What changes on the live site
1. **Homepage:** the About Us block (Grandpa photo and paragraph) is replaced by two rectangles:
   - **Left:** the Gorman-Rupp Industrial Lift Stations spotlight: header, intro copy, the Gorman-Rupp YouTube video in place of the photo, the five bold topics (Pumps, Controls, Piping & Valves, Testing, Optional Equipment), Product Support and Warranty, and a closing line linking to the new page.
   - **Right:** Industries Served, with the 10 sectors and their stock photos.
   - Two layouts to choose from: side by side, or stacked.
   - Two styles for Industries Served, switched in the review bar: **Site style** (white card, matching the live site's cards) or **Client sheet style** (dark navy `#102C40` with teal `#47D1C3` and Helvetica, matching the client's Industries Served PDF). Either style works with either layout.
2. **Homepage "We Come Equipped" grid:** an Industrial Lift Station thumbnail is added to the Pump Types row, before "Other Pump Types".
3. **Pump Types dropdown:** an "Industrial Lift Station" item is added at the end.
4. **New page:** Industrial Lift Station. It repeats the spotlight content and adds the rest of the Word draft: what a lift station is, why packaged, ReliaSource options, applications, Fitzmyer support, the FAQ and the quote section.
5. The About Us page itself is unchanged.

## Interpretations to confirm
- **"Quote product spotlight":** we read Stephen's "get rid of the quote… product spotlight" as dropping the `"PRODUCT SPOTLIGHT"` label at the top of his Word draft. The live homepage has no spotlight section.
- **Dropdown label:** "Industrial Lift Station", as agreed; the team can change the wording later. Its position, last in the list, is our choice.
- **Quote buttons:** these link to the live Contact Us page, which is where every quote link on the site goes today.
- **Headings we added:** "Inside the package / What a Gorman-Rupp Station Includes" and the small eyebrow labels are ours, not the client's.

## Placeholders to replace
| Item | Where |
|---|---|
| Gorman-Rupp YouTube video link (Stephen is sending it) | Homepage spotlight, lift station page |

## Building it in Elementor
- **Two rectangles:** these replace the About Us section. Use an inner section with two columns, or one column for the stacked version, with the same card style as the pump grid (10px radius, #F0F0F0 border).
- **Video:** a Video widget (YouTube).
- **Industries Served:** an Image Box grid, 2 columns when side by side, 5 when stacked.
- **Lift station page:** copy the Pump Types page template. It uses the same 250px title banner, light #FBFDFF intro band, white rounded cards and blue headings. Build one Elementor section per `<section>`, and use the Accordion widget for Common Questions.
- **Menu:** add the page to the Pump Types menu.

## Publishing
Publish `index.html` as it is, together with everything in `img/` and `img/site/`.
