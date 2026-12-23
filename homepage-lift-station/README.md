# Fitzmyer: homepage update and Industrial Lift Station page (concept mockups)

From the 12/22/2026 call with Stephen Fitzmyer Jr. (Christina Rowell, Ryan Payne). The meeting's action item was mockups of two homepage versions (side by side and stacked) and of the new lift station page, sent to Stephen and his uncle for approval. Work is scheduled to start the first week of January.

Open `index.html` in a browser. The bar at the top switches between the three views (`#home-side`, `#home-stacked`, `#lift-station`), switches the Industries Served style, and turns the yellow change notes on or off.

## Sources
| Content | Source |
|---|---|
| Gorman-Rupp spotlight and all lift station page copy | Client Word draft "GR Lift Station - Pump Manufacturers Draft 1" (the lift station page matches the draft word for word, including capitalization, punctuation and curly apostrophes; the only additions are the page title banner and layout. Draft items written as "Label: description" show the label as a heading, colon kept) |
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
- **Headings we added:** none on the lift station page. The homepage spotlight's "Gorman-Rupp" eyebrow and its closing link text ("See the Gorman-Rupp Industrial Lift Station page") are ours; the draft says "Click here to go to the Gorman-Rupp Industrial Lift Station Product Page".

## Placeholders to replace
| Item | Where |
|---|---|
| Gorman-Rupp YouTube video link (Stephen is sending it) | Homepage spotlight, lift station page |

## Sharper pump thumbnails (recommended upgrade)
The live homepage's pump thumbnails are about 60–80px images shown at 76px tall, so they look fuzzy, especially on high-resolution screens. The mockup replaces them with 2x versions in `img/site/hd/`, made from larger product photos already in the site's media library (same product where one exists). Upload these to WordPress and swap them into the homepage Image Boxes.

| Card | New image | Source on fitzmyer.com |
|---|---|---|
| Ingersoll-Rand/ARO | `ingersoll-rand-aro.png` | ARO-2-1-Ratio-High-Pressure-Pump.png |
| Deming | `deming.png` (grey backdrop removed) | Deming-End-Suction-Centrifugal-Pump.png (same pump) |
| Gorman-Rupp | `gorman-rupp.png` | Gorman-Rupp-80-Series-Self-Priming-Centrifugal-Pump.png (same pump) |
| Blackmer | `blackmer.png` | G-Series-Gear-Pump.png (a different Blackmer pump) |
| Dean Pump, Process Pumps | `dean.png`, `process-pumps.png` | dean-r4000-heavy.png (same pump) |
| BJM Pump | `bjm.png` (BJM badge cropped) | BJM-Heavy-Duty-Abrasion-Resistant-Solids-Handling-Pump.png (orange, not the yellow model) |
| Rotary Pumps | `rotary-pumps.png` | V-Series-Asphalt-Gear-Pump.png (same pump) |
| Air Diaphragm Pumps | `air-diaphragm-pumps.png` | ARO-Non-Metallic-Diaphragm-Pump.png (same pump) |
| Water Pumps | `water-pumps.png` | Roth-350-Condensate-Pump.png |
| Submersible Pumps | `submersible-pumps.png` | Gorman-Rupp-S-Series-Slimline-Submersible-Pump.png |
| Industrial Lift Station | `lift-station.jpg` | Client Word draft photo |
| Other Manufacturers / Other Pump Types | Vector icon (inline SVG) | Redrawn from arrow-circle-blue.png |

Unchanged: Wanner Hydra-Cell (its image is already 600px). **Still low resolution:** Sump Pumps and High Pressure Pumps. The site has no larger photo of either, so the client needs to supply one.

## Building it in Elementor
- **Two rectangles:** these replace the About Us section. Use an inner section with two columns, or one column for the stacked version, with the same card style as the pump grid (10px radius, #F0F0F0 border).
- **Video:** a Video widget (YouTube).
- **Industries Served:** an Image Box grid, 2 columns when side by side, 5 when stacked.
- **Lift station page:** copy the Pump Types page template. It uses the same 250px title banner, light #FBFDFF intro band, white rounded cards and blue headings. Build one Elementor section per `<section>`, and use the Accordion widget for Common Questions.
- **Menu:** add the page to the Pump Types menu.

## Publishing
Publish `index.html` as it is, together with everything in `img/` and `img/site/`.
