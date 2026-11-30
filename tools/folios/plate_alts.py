"""Plain alt text for every editorial plate in src/plates/, one entry per slug.

Rule (tests/test_plate_images.py enforces it): an alt says what is visible in the image, in at most 125 characters,
and never repeats the AI-illustration disclaimer. That disclaimer lives once in each page's caption and provenance
note, where every reader can see it, so a screen-reader user hears the picture and then the caption, not the same
boilerplate twice. The alt does not name the concept the plate is attached to: when the picture shows something
else, a long concept-naming alt would describe what is not there.

Written 2026-11-29 from the plates at 480-640 px wide. Re-check an entry when its plate is replaced. English only
for now: the es-MX pages still carry these English alts, which is a known gap (see the pull request).
"""
from __future__ import annotations

PLATE_ALT_MAX = 125

PLATE_ALTS: dict[str, str] = {
    # Engineering
    "e01": "Weathered lime-mortar block with pale crystals in its pores, on a stone ledge in a sunlit courtyard.",
    "e02": "Cutaway steel pipe flange packed with concrete, lying on a high-rise construction site at dusk.",
    "e03": "Concrete sea wall with open chambers on a rocky coast, waves breaking on it, a harbor behind at sunset.",
    "e04": "Stack of thin white panels with copper edges on a woodworker's bench, tools and window light behind.",
    "e05": "Glass case of layered soil with a screw auger boring down through it, gallery visitors in the background.",
    "e06": "Black laminated rubber-and-steel bearing under a concrete column on a steel test frame in a laboratory.",
    "e07": "Wind tunnel with a brass wedge model and a glowing teal wake curling off its trailing edge.",
    "e08": "Cutaway of a tunnel boring machine inside a block of ground, under a model brick street, in a gallery.",
    "e09": "Close view of a cracked gray concrete surface with clear crystals growing inside the crack.",
    "e10": "Robot arm with a nozzle printing a ribbed concrete wall layer by layer in a workshop.",
    "e11": "Bright hall with a branching white concrete ceiling vault and a brass flywheel assembly in a steel frame.",
    "e12": "Rows of white equipment units lit at dusk by the sea, beside a rainbow-sheened silicon wafer and a chip.",
    "e13": "Block model of layered rock strata with a vertical well and a teal plume spreading below it, on white.",
    "e14": "Brass-and-glass tank of layered sand with tubes and a manifold above it, on a stone counter.",
    "e15": "Two concrete beams on rollers beneath a steel test press, with hairline cracks, in a bright hall.",
    "e16": "Round concrete bridge pier standing in a shallow forest river with a scour hollow in the gravel at its base.",
    # Architecture
    "a01": "Stone arch model on a limestone slab, fenced by brass posts and a chain, in a sunlit workshop.",
    "a02": "Close view of pale timber beams meeting at a node of a lattice roof, light coming through the grid above.",
    "a03": "Timber-and-stone mountain house with dark louvered shutters and a reading room inside.",
    "a04": "Crane lifting a glazed prefabricated pod toward a steel frame under construction, beside a city building.",
    "a05": "Concert hall with a curved timber ceiling, balconies and an organ, and one cello lit on the stage.",
    "a06": "Vaulted stone cellar with a shaft of light from a skylight falling on a stepped pool and small waterfall.",
    "a07": "Pink stucco wall with a diagonal shadow beside ochre walls and a cobalt-blue reflecting pool.",
    "a08": "Rammed-earth and stone courtyard under a thin floating roof, with a long pool and desert hills beyond.",
    "a09": "Timber facade of large flower-shaped louvers beside a glass wall, with snowy mountains in the distance.",
    "a10": "Wall of folded timber triangles in a daylit lobby, with a balcony and visitors beyond.",
    "a11": "Brick-and-stone vaulted hall with a round skylight and a glass star-shaped lantern hanging below it.",
    "a12": "Pool and gardens under a white membrane canopy held up by a lattice of struts and cables, a town beyond.",
    "a13": "Two models on a workbench: cloth hanging in a wooden frame, and a saddle-shaped plaster shell.",
    "a14": "Two paper-and-plaster shell models on a workbench: a ribbed folded form and a gull-wing form on a stem.",
    # Physics
    "p01": "Blue-green ribbon-and-mesh rendering of a ring-shaped protein with a central channel, on a gray speckled field.",
    "p02": "Close view of fine golden hairs in rows along a curved surface, pale beads drifting past on a dark ground.",
    "p03": "Close view of a golden fibrous web studded with glossy blue and green marbles.",
    "p04": "Block of amber gel with fine strands beneath it, on a glass slab on a wooden bench.",
    "p05": "Clear acrylic block on a brass rail between optical mounts, a golden laser beam passing through it.",
    "p06": "Thick rope curving between a dense field of upright wooden pegs across a bright workshop floor.",
    "p07": "Race-car front end in a wind tunnel, with orange and teal streamlines sweeping past the wheel and wing.",
    "p08": "Glossy green-gold paint swatch beside a rough raspberry-pink slab, lit against a dark background.",
    "p09": "Blue spray fanning out of a metal nozzle against black.",
    "p10": "Clear plastic chip with a hexagonal pattern of lit channels and a green laser line, on an optical table.",
    "p11": "Multi-tier copper cryostat with dense wiring above a chip, beside a glass flask holding amber crystals.",
    "p12": "Steel balls piled in a clear acrylic box beside a small waterfall, on a stainless bench in a bright laboratory.",
    # Mathematics
    "m01": "Circular hyperbolic tiling in red, blue and gold on handmade paper, beside an ink bottle and dip pen.",
    "m02": "Aerial view of a long straight valley with a thin stream between sunlit ridges and rounded peaks, mist in the distance.",
    "m03": "Sculpture of strung red and blue threads, a slotted brass plate and a gold-and-silver lattice, on a stone block.",
    "m04": "Sand forming a star-shaped pattern on a vibrating wooden plate, with a violin bow at the edge.",
    "m05": "Clear calcite crystal on rough paper splitting sunlight into doubled rays and rainbow glints.",
    "m06": "Glass cube of nested orange and teal blocks above a metal plate with a glowing maze path, on a wooden table.",
    "m07": "Empty circuit hairpin with red, yellow and white curbs, tire marks on the asphalt and a fence under a cloudy sky.",
    "m08": "Aerial view of a braided glacial river spreading across black sand to the sea at sunrise.",
    "m09": "Two mounds of fine pale sand joined by thin parallel wooden rods laid in straight lines across a pale table.",
    "m10": "Wooden board of pins joined by thin threads into triangles and clusters, with brass dividers, by a window.",
    "m11": "Laser beams fanning out from mirrors and lenses on posts in a hazy room, ripple patterns on a screen behind.",
    "m12": "Glass cube lattice in a dark wooden frame, a teal laser beam hitting a glowing core, in a workshop.",
    "m13": "Wooden-peg ring on slate beside a brass hub with thin rods fanning out, on cream paper.",
    "m14": "Black tray of gold and frosted spheres in hexagonal cells, beside a steel ring, on cream paper.",
    "m15": "Wooden disk with pegs around its edge and red and dark threads strung across, beside spools and compasses.",
    "m16": "Glass bowl of blue and green marbles beside a brass-stand tray of rippling water, by a window.",
    # Bounties
    "b01": "Dark wooden rule with brass sliders on cream paper beside a glass cube, in raking light.",
    "b02": "Round gold disc etched with a circuit pattern beside a dish holding a dark metallic crystal lump, on a lab bench.",
    "b03": "Perforated pale concrete arch bridge on timber trestles in a bright fabrication hall, workers behind.",
    "b04": "Brick vault over a stone arcade opening onto a sunlit courtyard with flowering plants.",
    "b05": "Clear water channel with a brass cylinder and green laser light tracing swirling vortices behind it.",
    "b06": "Lattice sculpture of gold nodes and copper-blue rods in a dim stone gallery, visitors behind.",
    # Toolbox
    "x01": "Faceted solid half metal and half amber on a granite bench, beside a steel square and a brass gauge.",
    "x02": "Three flanged parts, steel, copper-colored and blue-gray, on a workbench as hands hold a caliper to one.",
    "x03": "Stone arch model and a lattice of crossed wooden slats on a desk with rolled plans and compasses.",
    "x04": "Folded gold perforated panels on a workshop table beside a cut sheet with a triangle pattern.",
    "x05": "Branching lattice strut of lacy gold-bronze metal on a steel plate, beside a steel wedge.",
    "x06": "Brass block with a ring-shaped cavity beside a clear glass dish with ripples, on a perforated bench.",
    "x07": "Wooden geodesic sphere on handmade paper with brass dividers and a semicircle, on a dark table.",
    "x08": "Wooden gantry frame with a plumb bob hanging beside an L-shaped wood-and-stone block, on a workbench.",
    # Shared plates
    "utopian-city-future": "Canal lined with terraced timber buildings, green terraces and footbridges, with people and boats at sunset.",
}

# Captions that say what a regenerated plate shows (2026-11-29). Applied after the folio modules load.
PLATE_CAPTION_OVERRIDES: dict[str, str] = {
    "a04": "Conceptual Vision Plate A.04-V (Imagining What It Would Look Like) · AI-generated illustration of a steel exoskeleton frame under construction, with a crane lifting a prefabricated glazed pod toward it: a loose picture of the plug-in megastructure idea. It is not a real building or a measured structure.",
    "m10": "Conceptual Vision Plate M.10-V (Imagining What It Would Look Like) · AI-generated illustration of a pinboard whose pins are joined by thread wherever two lie within one ruler length: a physical picture of a Vietoris–Rips complex at a single scale. The equations and the fixed model live in the deterministic plates below.",
    "p12": "Conceptual Vision Plate P.12-V (Imagining What It Would Look Like) · AI-generated illustration of steel balls, the hard spheres of the problem, in a clear box beside flowing water: a loose picture of the step from discrete collisions to continuum flow. It is not an experiment and not a derivation.",
    "m07": "Conceptual Vision Plate M.07-V (Imagining What It Would Look Like) · AI-generated illustration of a circuit hairpin whose tire marks trace a racing line through the corner: a picture of the lap-time optimal-control question. It is not a photograph of a real circuit.",
    "m09": "Conceptual Vision Plate M.09-V (Imagining What It Would Look Like) · AI-generated illustration of sand carried from one mound toward another along straight parallel paths: a loose picture of the Monge–Kantorovich idea of moving one distribution of mass onto another. The equations live in the deterministic plates below.",
    "m02": "Conceptual Vision Plate M.02-V (Imagining What It Would Look Like) · AI-generated landscape of a long valley between ridges and peaks: a loose picture of peaks and a zero-free strip in a zeta zero-density landscape. It is an illustration, not a plot or a result.",
    "p06": "Conceptual Vision Plate P.06-V (Imagining What It Would Look Like) · AI-generated illustration of a thick rope threading between many upright pegs: a loose picture of a polymer chain moving along a tube formed by obstacles, the reptation idea. It is not a measurement or a simulation.",
}
