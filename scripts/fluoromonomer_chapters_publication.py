"""Register the fluoromonomer chapters, diagrams and references."""

MANIFEST = 'provenance/platform-presentation.v339.json'
MANIFEST_SHA256 = 'b412a51a5d45e25af1ddde043b8f49bb0af5f989fb28c9e5975daf5d47f8c160'
PREDECESSOR = '8e5aa0e120aba7f6103f63409a7cd1c0dd9a374e'
PRESENTATION_ID = 'PLATFORM-FLUOROMONOMER-CHAPTERS-20261230-v339'
HTML_PATHS = ('topics/fluoromonomers/index.html',)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {'scripts/story_sources_publication.py'}
ADDED_SITE_PATHS = (
    'topics/fluoromonomers/fluorobromo-oil.html',
    'topics/fluoromonomers/fluoroelastomers.html',
    'topics/fluoromonomers/hfp.html',
    'topics/fluoromonomers/reader.css',
    'topics/fluoromonomers/reader.js',
    'topics/fluoromonomers/references.html',
    'topics/fluoromonomers/scheme-1.svg',
    'topics/fluoromonomers/scheme-2.svg',
    'topics/fluoromonomers/scheme-3.svg',
    'topics/fluoromonomers/scheme-4.svg',
    'topics/fluoromonomers/vdf-telomerization.html',
)
V338_ADDITIONS = {
    'provenance/platform-presentation.v338.json': ('b24fe75605f2f4feb7041155f102fee451a56bf4bd3571d169e291c674ec3b4d', 19298),
    'scripts/home_panorama_palette_publication.py': ('df3632fbd28e28b78e9459ebb43e1e0bfaac26eef45ed6075231077456375806', 856),
}
