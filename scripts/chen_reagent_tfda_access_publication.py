"""Add alternate TFDA literature records, spectra and a page guide for the SIOC review."""

MANIFEST = 'provenance/platform-presentation.v292.json'
MANIFEST_SHA256 = 'f9f9ac9c121e46fdde3639054f91e14c9f692ebc0df0e75fe3c1d206375ac7f6'
PREDECESSOR = 'cc5e494560d21df9ae08b5aae7bad6501e016ce8'
PRESENTATION_ID = 'PLATFORM-CHEN-REAGENT-TFDA-ACCESS-20261224-v292'
HTML_PATHS = ('topics/chen-reagent/index.html',)
CHANGED_FILES = set(('site/topics/chen-reagent/index.html', 'scripts/story_sources_publication.py'))
ADDED_SITE_PATHS = ()
V291_ADDITIONS = {
    'provenance/platform-presentation.v291.json': ('f28f4c66b8351be7d4f4f1a005b48348af02a4b4d4167f35b1aaaa666a60000c', 61053),
    'scripts/chen_reagent_tfda_publication.py': ('b6d21a38166debb706f687058c51185d60aac150bd0cc429b0a38fcf0ab28df7', 848),
}
