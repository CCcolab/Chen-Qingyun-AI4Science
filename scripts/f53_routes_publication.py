"""Validate the four F-53 chapter routes and their matching figures in the research map."""

MANIFEST = 'provenance/platform-presentation.v303.json'
MANIFEST_SHA256 = '80a0aad6f74a9e3a06fe47c379e1dcf538472b2be365d632c855f46cbb0eb981'
PREDECESSOR = '4b1d2d8a942f36bd12c59645e356afa945bbcc0b'
PRESENTATION_ID = 'PLATFORM-F53-ROUTES-20261226-v303'
HTML_PATHS = ()
CHANGED_FILES = set(('scripts/check_navigation.py', 'scripts/story_sources_publication.py'))
ADDED_SITE_PATHS = ()
V302_ADDITIONS = {
    'provenance/platform-presentation.v302.json': ('549c969e95bb89905466b94ae76a2a1984ad3d2697249dccbfcdf57956a70137', 10383),
    'scripts/f53_line_publication.py': ('a4bf8da4dd4079501b8424b3cd5a09de3f5057b067429e57b11f266d0f354abe', 732),
}
