"""Register the eight-line literature directory, reception and historical sources for v354."""

MANIFEST = 'provenance/platform-presentation.v354.json'
MANIFEST_SHA256 = '457a54c3b11ee5b77d419f212c374874a4eedd707f848ae3d5f1af0904afde8c'
PREDECESSOR = 'e43b4c92feb646025b613431e220b098535dff03'
PRESENTATION_ID = 'PLATFORM-EIGHT-LINE-LITERATURE-20270102-v354'
HTML_PATHS = (
    'achievements/citations/extensions/index.html',
    'achievements/citations/index.html',
    'achievements/citations/international/index.html',
    'achievements/index.html',
    'index.html',
    'pftb/index.html',
    'pftb/reactions.html',
    'pftb/references.html',
    'topics/chen-reagent/references.html',
    'topics/chen-reagent/tfda.html',
    'topics/deoxyfluorination/index.html',
    'topics/early-fluoroketones/bisphenol.html',
    'topics/early-fluoroketones/carbonyl.html',
    'topics/early-fluoroketones/index.html',
    'topics/early-fluoroketones/materials.html',
    'topics/early-fluoroketones/progress.html',
    'topics/early-fluoroketones/references.html',
    'topics/early-fluoroketones/structures.html',
    'topics/f53/perspective.html',
    'topics/f53/references.html',
    'topics/fluorinated-small-rings/index.html',
    'topics/fluoromonomers/fluoroelastomers.html',
    'topics/fluoromonomers/index.html',
    'topics/fluoromonomers/references.html',
    'topics/fluoromonomers/vdf-telomerization.html',
    'topics/fluoroporphyrins/references.html',
    'topics/index.html',
    'topics/refrigerants/f115-f502.html',
    'topics/refrigerants/fridge-trials.html',
    'topics/refrigerants/hfc134a.html',
    'topics/refrigerants/lubricants.html',
    'topics/refrigerants/references.html',
    'topics/single-electron-transfer/references.html',
    'topics/single-electron-transfer/selectivity.html',
    'topics/sulfonyl-fluoride/index.html',
)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {
    'scripts/story_sources_publication.py',
    'content/achievement-labels.v1.json',
}
ADDED_SITE_PATHS = ('assets/line-reading.css', 'assets/line-reading.js', 'assets/line-records.js')
V353_ADDITIONS = {
    'provenance/platform-presentation.v353.json': ('ccfe1a433afb0460b708fb9536802be88eb50928c22e69fa95dc9f222265d450', 82641),
    'scripts/eight_line_review_publication.py': ('ad54ca94c27078c8148c24cc8e98afffdc705b2bc1be14f71375d7e78ea1919c', 1702),
}
