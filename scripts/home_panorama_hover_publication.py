"""Register the homepage panorama preview hover adjustment."""

MANIFEST = 'provenance/platform-presentation.v340.json'
MANIFEST_SHA256 = 'e3540adb1522c6a545c83cfd4a3e29e0e9b331fc421287ca8611e01b7a78cbd1'
PREDECESSOR = '36e2882b36b1c67fc914bdbb3829f0a769e191db'
PRESENTATION_ID = 'PLATFORM-HOME-PANORAMA-HOVER-20261230-v340'
HTML_PATHS = ('index.html',)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {'scripts/story_sources_publication.py'}
ADDED_SITE_PATHS = ()
V339_ADDITIONS = {
    'provenance/platform-presentation.v339.json': ('b412a51a5d45e25af1ddde043b8f49bb0af5f989fb28c9e5975daf5d47f8c160', 59071),
    'scripts/fluoromonomer_chapters_publication.py': ('42e2b7fffeee80591ecc4ac8d754c5fac95543f3c95d761a203d48ada57d41e3', 1265),
}
