# Antimemetics Division — anchors & location plates spec.
# Single source of truth for make_images.py (copied from tools/templates/).
# Faces are invented where qntm gives none (most of them); quoted canon lives
# in characters.md. Laws observed: solo portraits say "completely alone";
# constants carry permanent identity only (no expressions except where the
# expression IS canon identity: Grey's fixed smile, the Hostile's grin).

PORTRAIT_STYLE = (
    "Photorealistic live-action cinema still, natural skin texture, shallow "
    "depth of field, neutral overcast window light, muted institutional "
    "colors. Waist-up portrait, subject facing camera, calm neutral "
    "expression, completely alone — no other people anywhere in frame.")

PLATE_STYLE = (
    "Photorealistic live-action cinema still, location plate with no people "
    "anywhere in frame, completely empty of people, naturalistic light, "
    "muted color grade, wide establishing composition.")

# (name, aspect, prompt, refs)
ANCHORS = [
    # ---- principals -----------------------------------------------------
    ("marion_chief", "3:4",
     "An American woman of 49, petite and slight, small sharp-featured face "
     "with high cheekbones, grey eyes, dark brown hair streaked steel-grey "
     "pulled back in a low practical knot, thick bright-blue rectangular "
     "eyeglass frames. She wears a charcoal-grey lightweight suit with the "
     "jacket sleeves rolled to the forearm over a plain white shirt. "
     + PORTRAIT_STYLE, []),
    ("marion_young", "3:4",
     # canon: married 1995, flashbacks predate it -> both ~30, a full twenty
     # years before the present. A ref image drags its AGE along with its
     # face, so the youth has to be spelled out physically, and low-balled.
     "The woman from the reference image as she looked TWENTY YEARS EARLIER, "
     "a young woman of 28: recognisably the same bone structure, high "
     "cheekbones and grey eyes, but a visibly young face — smooth unlined "
     "skin, fuller cheeks, soft jawline, no crow's feet, no forehead lines, "
     "no under-eye hollows. Glossy dark brown hair with no grey at all, "
     "pulled back in a low ponytail, no glasses. She wears a plain dark "
     "field jacket over a grey t-shirt, early-1990s American government "
     "field agent. " + PORTRAIT_STYLE, ["marion_chief"]),
    ("adam_50", "3:4",
     "A British man of fifty, tall and lanky, angular features, long "
     "straight nose, thick dark hair greying heavily at the temples swept "
     "back, rimless spectacles. He wears an expensive dark charcoal tailored "
     "suit with a discreet platinum wristwatch, platinum cufflinks and a "
     "plain platinum wedding ring. " + PORTRAIT_STYLE, []),
    ("adam_young", "3:4",
     "The man from the reference image as he looked TWENTY YEARS EARLIER, "
     "a young man of 28: recognisably the same angular bone structure and "
     "long straight nose, but a visibly young face — smooth unlined skin, "
     "fuller cheeks, no forehead lines, no creases beside the mouth, no "
     "hollows under the eyes. Thick glossy dark hair with no grey at all, "
     "rimless spectacles. He wears white-tie concert dress, black tailcoat "
     "and white bow tie, a young professional orchestral violinist. Bare "
     "hands, no rings, no wedding ring. " + PORTRAIT_STYLE,
     ["adam_50"]),
    ("kim", "3:4",
     "A Korean-American man in his mid thirties, slight build, short black "
     "hair, thin steel wire-frame glasses, smooth boyish face. He wears a "
     "rumpled grey button-down shirt with a laminated ID badge on a lanyard "
     "and a ballpoint pen clipped to the pocket. " + PORTRAIT_STYLE, []),
    ("hughes", "3:4",
     "A short skinny American man, a very youthful fifty, round baby face, "
     "a flurry of wild curly greying hair, thick-lensed thick-rimmed black "
     "glasses. He wears a white short-sleeved engineer's shirt with a "
     "laminated ID badge on a lanyard. " + PORTRAIT_STYLE, []),
    # O5-8: look C picked 2026-09-19 out of five (A ageless/symmetrical read
    # as a masculine woman; B overcorrected to a weathered heavy; D pharmacist
    # and E young-face/old-eyes lost). Strangeness = elongation + mismatched
    # colouring, sex unambiguous. Losers in anchors/_prev/o5_8_{a,b,d,e}.png.
    ("o5_8", "3:4",
     "A man of about fifty-five, plainly male, with El Greco proportions: "
     "very tall and thin, a long narrow face with a high forehead, long "
     "nose and long chin, hollow cheeks, dark five-o'clock shadow, heavy "
     "dark eyebrows over large pale grey eyes set slightly too far apart, "
     # gaunt + long face + grey swept hair = Peter Capaldi; + slicked black
     # hair = Nick Cave. Both shelved in _prev/. Pale sandy colouring has
     # no famous owner.
     "thin pale sandy-red hair cropped short and receding at the temples, "
     "pale freckled skin, almost invisible blond eyelashes, long thin "
     "neck, very long "
     "spidery fingers folded in front of him, standing preternaturally "
     "still. He wears an immaculate midnight-blue suit with a white shirt "
     "and no tie. " + PORTRAIT_STYLE, []),
    ("hostile", "3:4",
     "A gaunt young American man of about twenty, skinny, pale discolored "
     "skin, dirty brown grown-out hair that was once a fashionable haircut, "
     "deep dark rings under his eyes, grimy stretched-out t-shirt. His "
     "permanent fixed expression is a wide unsettling open-mouthed grin. "
     "Photorealistic live-action cinema still, natural skin texture, shallow "
     "depth of field, dim indoor light, waist-up portrait facing camera, "
     "completely alone — no other people anywhere in frame.", []),
    # ---- supporting -----------------------------------------------------
    ("grey", "3:4",
     "A Caucasian male business executive in his forties, neatly combed "
     "dark hair, even tan, razor-sharp charcoal suit with a silver tie pin "
     "and an enormous chunky platinum wristwatch. His permanent fixed "
     "expression is a broad gleaming white salesman's smile. Photorealistic "
     "live-action cinema still, natural skin texture, shallow depth of "
     "field, bright even office light, waist-up portrait facing camera, "
     "completely alone — no other people anywhere in frame.", []),
    ("clay", "3:4",
     "A twenty-something American man, improbably youthful, like a teenager "
     "stuffed into one of his dad's white business shirts, shirt slightly "
     "too big at the collar, short barely-regulation haircut, holding a "
     "black tablet computer against his chest. " + PORTRAIT_STYLE, []),
    ("marness_old", "3:4",
     "A man more than ninety years old who was clearly a tower of a man in "
     "his prime, now gaunt and sunken, grey-blue pallor, thin colorless "
     "hair, in a pale hospital gown, seated propped against pillows. "
     + PORTRAIT_STYLE, []),
    ("marness_restored", "3:4",
     "The same man as the reference image but restored to age 50: two "
     "metres tall and built like a boxer, strong heavy jaw, thick dark "
     "hair with prominent sideburns, in a pale hospital gown. "
     + PORTRAIT_STYLE, ["marness_old"]),
    ("gauss", "3:4",
     "A misleadingly stocky American man just shy of forty, broad and "
     "compact, perpetually unshaven with heavy dark stubble, short cropped "
     "hair, in a plain black tactical polo shirt. " + PORTRAIT_STYLE, []),
    ("moreno", "3:4",
     "A young woman in her mid twenties, notably tall, scraggly "
     "shoulder-length brown hair, exceedingly thick round glasses that "
     "magnify her eyes, in a white lab coat over a worn graduate-student "
     "flannel shirt. " + PORTRAIT_STYLE, []),
    ("barsin", "3:4",
     "A monolithic man nearly two metres tall and rectangular-shouldered, "
     "completely bald, full dark neatly-groomed beard, immaculately "
     "presented in a perfectly tailored navy suit. " + PORTRAIT_STYLE, []),
    ("li", "3:4",
     "A quiet Chinese-American administrator in his mid fifties, trim, "
     "precise side-parted black hair going grey, thin steel-rimmed "
     "glasses, in a conservative mid-grey suit and dark tie. "
     + PORTRAIT_STYLE, []),
    # faces invented — qntm describes none of these three beyond Lujan's build
    ("sanchez", "3:4",
     "A Mexican-American man of about forty-eight, compact and wiry, "
     "close-cropped black hair greying at the sides, deep-set tired dark "
     "eyes, clean-shaven with a hard narrow mouth, a thin old scar through "
     "one eyebrow. He wears a plain dark grey tactical field jacket zipped "
     "to the collar, no insignia. " + PORTRAIT_STYLE, []),
    ("lujan", "3:4",
     "A Spanish orchestra conductor of about sixty, medium height and very "
     "heavy-set, barrel chest and thick neck, broad fleshy face, swept-back "
     "thinning grey hair worn a little long at the collar, neat grey "
     "goatee, heavy-lidded dark eyes. He wears white-tie concert dress, "
     "black tailcoat, white waistcoat and white bow tie. "
     + PORTRAIT_STYLE, []),
    ("bochner", "3:4",
     "An American woman of about thirty-five, medium build, plain tired "
     "face with no makeup, light brown hair in a tight practical bun, "
     "rectangular rimless glasses. She wears pale blue medical scrubs "
     "under an open white lab coat with a laminated ID badge on a lanyard "
     "and blue nitrile gloves. " + PORTRAIT_STYLE, []),
    # ---- creatures & design objects ------------------------------------
    ("germ", "3:4",
     "Creature design reference: a soft-bodied pale blue biological "
     "organism the size of a sleep mask, smooth wet translucent skin, one "
     "huge glossy dark eyeball four times human size with four separate "
     "round black pupils, several thin trailing pale tendrils, resting on a "
     "stainless steel tray under clinical light. Photorealistic practical "
     "creature effect, no people anywhere in frame.", []),
    ("organism_eye", "16:9",
     "A colossal eye tens of metres wide set in a wall of glossy wet black "
     "flesh mottled with green: a vivid pink iris with four enormous "
     "separate black pupils, lit by weak yellow industrial floodlights in a "
     "vast dark underground vault, thin mist. Photorealistic live-action "
     "cinema still, no people anywhere in frame.", []),
    ("gigantes", "16:9",
     "Dusk over open ocean seen from a Pacific island beach: on the far "
     "horizon a line of impossibly tall spindly silhouetted animals like "
     "vertically stretched giraffes over a kilometre tall, standing on the "
     "water surface on broad dish-shaped feet, purple-orange sky, calm sea. "
     "Photorealistic live-action cinema still, no people anywhere in "
     "frame.", []),
    ("green_hand", "3:4",
     "A hand-drawn diagram in green marker pen on white paper filling the "
     "entire frame edge to edge, no frame, no mat, no table: a mutated "
     "fractally complex grasping hand with fivefold symmetry, five long "
     "human fingers pointing in five directions, branching into smaller "
     "fingers at every tip, with a pentagonal opening like a mouth at its "
     "core, dense obsessive linework.", []),
    # ---- location plates ------------------------------------------------
    ("loc_site41_ext", "16:9",
     "Three low skulking concrete government buildings half-buried in a "
     "dense central Colorado pine forest, no signage, overcast daylight, "
     "a single empty access road. " + PLATE_STYLE, []),
    ("loc_cafeteria", "16:9",
     "A deserted institutional cafeteria large enough to seat two hundred, "
     "long empty tables in perfect rows, harsh even fluorescent light, "
     "spotless floor, servery shuttered. " + PLATE_STYLE, []),
    ("loc_o5_office", "16:9",
     "A spacious executive office that contrives to be dark despite two "
     "big corners of window and broad daylight outside: walls of "
     "bookshelves and dark wood panelling, 1990s style and a little worn, "
     "one large desk, heavy mechanical door. " + PLATE_STYLE, []),
    ("loc_warroom", "16:9",
     "A windowless containment room clad in milky white glass, walls "
     "plastered with taped-up paperwork and hand-drawn marker annotations, "
     "a conference table crowded with dead laptops and serpentine power "
     "cables, colored sticky notes littering the carpet like autumn "
     "leaves, a data projector casting a world map askew on one wall. "
     + PLATE_STYLE, []),
    ("loc_bunker", "16:9",
     "A vast disused underground complex the size of a hockey stadium, "
     "structured and lit like an aircraft hangar, more than a hectare of "
     "flat dusty epoxy flooring, hot stale air haze, a single unmarked "
     "military flatbed truck with flat tires parked far away. "
     + PLATE_STYLE, []),
    ("loc_elevator", "3:4",
     "The interior of a large industrial freight elevator, every wall "
     "covered edge to edge in dense desperate handwritten graffiti in many "
     "different hands and inks, scratched messages over messages, one "
     "flickering overhead tube light. " + PLATE_STYLE, []),
    ("loc_lake", "16:9",
     "A placid golden lake in the American Northwest at low evening sun, "
     "a small white motorboat at anchor far from shore with a folded "
     "blanket on the deck, dark forested shoreline, one distant lake "
     "house with no lights. " + PLATE_STYLE, []),
    ("loc_hospital", "16:9",
     "A 1990s hospital corridor at night, polished pale linoleum "
     "reflecting harsh fluorescent tubes, gurney parked against one wall, "
     "one door at the far end standing ajar into darkness. "
     + PLATE_STYLE, []),
    ("loc_ojai", "16:9",
     "An ugly rotting single-storey white sprawl of a house in southern "
     "California at six in the morning, no two windows alike, piles of "
     "junk lumber and rusted vehicle components, drums of filthy green "
     "water, willows and sycamores encroaching, front door ajar. "
     + PLATE_STYLE, []),
    ("loc_megalith", "16:9",
     "A single unbroken vertical cuboid of ancient weathered dark basalt "
     "ninety metres wide and a hundred and fifty metres tall rising out "
     "of dense pine forest, leaning fractionally, in steady grey rain "
     "under low overcast, scale dwarfing the trees. " + PLATE_STYLE, []),
    ("loc_concert", "16:9",
     "A grand European concert hall seen from the stage: empty orchestra "
     "chairs and music stands under a warm spotlight, gilded balconies "
     "receding into darkness. " + PLATE_STYLE, []),
    ("loc_dead_highway", "16:9",
     "An abandoned American highway choked with stopped cars, most with "
     "their doors left open, under a sky with no sun; low on the horizon "
     "a fixed dull red-black glow shaped like an empty eye socket, long "
     "threatening shadows toward camera. " + PLATE_STYLE, []),
    ("loc_skull_room", "16:9",
     "A bright modern corporate meeting suite with designer furniture, "
     "select walls painted bright secondary colors, frosted glass breakout "
     "rooms, grey and orange hexagonal carpet — built inside the curving "
     "interior of a colossal yellow-white bone vault, the ceiling formed "
     "by the inside of a giant skull. " + PLATE_STYLE, []),
    ("loc_site167", "16:9",
     "A hostile sprawling industrial wasteland like a fossil fuel power "
     "plant under grey sky, half of it blackened level wreckage ending at "
     "a perfectly straight razor edge that runs to the horizon, one "
     "thirty-metre-wide hexagonal shaft with a yellow gantry crane across "
     "its mouth. " + PLATE_STYLE, []),
    ("loc_school", "16:9",
     "A deserted American elementary school corridor, banks of lockers, "
     "notice boards, a cheerful rainbow mural, flooded with deep red-orange "
     "light from a swollen unmoving sun outside the windows. "
     + PLATE_STYLE, []),
    ("loc_barbecue", "16:9",
     "A trimmed garden lawn edged by conifers on an outstandingly "
     "beautiful sunny afternoon, a circle of folding chairs, a tall "
     "column of smoke rising from a barbecue grill, about two dozen "
     "adult guests in summer clothes chatting in small groups at a "
     "distance. Photorealistic live-action cinema still, warm natural "
     "sunlight, wide establishing composition.", []),
]

FRAMES = []  # start frames come later, after the treatment
