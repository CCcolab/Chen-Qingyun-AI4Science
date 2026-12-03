"""Register removal of the homepage platform section."""

MANIFEST = 'provenance/platform-presentation.v142.json'
MANIFEST_SHA256 = '409db4c5ca1bab185fd6f79a9a0c365e240da90480f3ee5f4047795f0854bc78'
PREDECESSOR = '269648458533e5c97166b4a8f0e27969bcb5f8e8'
PRESENTATION_ID = 'PLATFORM-HOME-PLATFORM-REMOVAL-20261203-v142'
HTML_PATHS = ('index.html', 'achievements/index.html')
CHANGED_FILES = {
    'site/index.html',
    'site/achievements/index.html',
    'scripts/story_sources_publication.py',
}
V141_ADDITIONS = {
    'provenance/platform-presentation.v141.json': ('bfd610753b330cce0f4d0aad28ffcfb86ce18c3762344173fdd4d80a92d236ca', 7474),
    'scripts/homepage_trim_publication.py': ('ee90a1f58a277e26975026c7ec76189cc21c3628e532f6fd168ba7372a210a86', 770),
}
