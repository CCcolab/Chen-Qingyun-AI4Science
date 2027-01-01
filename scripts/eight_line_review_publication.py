"""Register research-line evidence, attribution and return navigation for v353."""

MANIFEST = 'provenance/platform-presentation.v353.json'
MANIFEST_SHA256 = 'ccfe1a433afb0460b708fb9536802be88eb50928c22e69fa95dc9f222265d450'
PREDECESSOR = 'a03850cd93cb0453a015c37c2fbefee1ed1d3a63'
PRESENTATION_ID = 'PLATFORM-EIGHT-LINE-REVIEW-20270101-v353'
HTML_PATHS = (
    'achievements/citations/publications/index.html',
    'achievements/index.html',
    'index.html',
    'research/index.html',
    'topics/chen-reagent/applications.html',
    'topics/chen-reagent/index.html',
    'topics/chen-reagent/mechanism.html',
    'topics/chen-reagent/references.html',
    'topics/chen-reagent/tfda.html',
    'topics/chen-reagent/trifluoromethylation.html',
    'topics/early-fluoroketones/bisphenol.html',
    'topics/early-fluoroketones/index.html',
    'topics/early-fluoroketones/materials.html',
    'topics/early-fluoroketones/references.html',
    'topics/early-fluoroketones/structures.html',
    'topics/f53/index.html',
    'topics/f53/legacy.html',
    'topics/f53/references.html',
    'topics/fluorinated-small-rings/index.html',
    'topics/perfluorosulfonates/index.html',
    'topics/sulfonyl-fluoride/index.html',
)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {
    'scripts/story_sources_publication.py',
    'scripts/check_navigation.py',
    'site/topics/early-fluoroketones/reader.js',
}
ADDED_SITE_PATHS = ()
V352_ADDITIONS = {
    'provenance/platform-presentation.v352.json': ('31229e325038398705bf18ae137ef97686201729474ec11c6c49d336da827e36', 15128),
    'scripts/refrigerant_map_publication.py': ('06846a045f6452a07a01fd6554ebe2a025dbfef5d686cb8ae2ed8638b2ccef63', 790),
}
