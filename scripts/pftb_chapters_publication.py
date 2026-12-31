"""Register the perfluoro-tert-butyl chemistry chapters, diagrams and references."""

MANIFEST = 'provenance/platform-presentation.v344.json'
MANIFEST_SHA256 = '3b5781f39da898d1a42d42db8e8e82a7a6a2a100266efae4335abfffe5591e77'
PREDECESSOR = 'c295d50aa42a272af2bbbc995acc01c05aae3d41'
PRESENTATION_ID = 'PLATFORM-PFTB-CHAPTERS-20261231-v344'
HTML_PATHS = ('pftb/index.html',)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {'scripts/story_sources_publication.py'}
ADDED_SITE_PATHS = (
    'pftb/halides.html',
    'pftb/origins.html',
    'pftb/reactions.html',
    'pftb/reader.css',
    'pftb/reader.js',
    'pftb/references.html',
    'pftb/refs.css',
    'pftb/refs.js',
    'pftb/review.css',
    'pftb/scheme-1.svg',
    'pftb/scheme-2.svg',
    'pftb/scheme-3.svg',
    'pftb/scheme-4.svg',
    'pftb/spectra.html',
    'pftb/uv.css',
    'pftb/uv.js',
)
V343_ADDITIONS = {
    'provenance/platform-presentation.v343.json': ('0b9efe3922bc728139f3556470b847da0d4a5ad3b8473e99131135a74a3863f9', 17725),
    'scripts/fluoromonomer_map_publication.py': ('66edd09ead11da5dca82dd9a1c0f73bc2411182c9b319296d850630d4ed4329a', 1086),
}
