"""Register the enriched honors and impact sections on the homepage and overview."""

MANIFEST = 'provenance/platform-presentation.v134.json'
MANIFEST_SHA256 = '73bed146709ef8e3e3faa5e05641c4d04003b007a6cea0405f7ade371c429397'
PREDECESSOR = 'ad3d459c82e10130eca680801960a1f510a8fa7d'
PRESENTATION_ID = 'PLATFORM-HONORS-IMPACT-OVERVIEW-20261202-v134'
HTML_PATHS = ('index.html', 'achievements/index.html')
CHANGED_FILES = {
    'scripts/story_sources_publication.py',
    'site/index.html',
    'site/achievements/index.html',
}
V133_ADDITIONS = {
    'provenance/platform-presentation.v133.json': ('eadbeae0e6e23d98d028feaae2a3a69aa162f74c8ac4a24fdad1c7ccf3e32404', 8728),
    'scripts/home_achievement_echo_sources_publication.py': ('41484e57384973aa0f5f6a1441d5df934de72f967c1879dbebef8d1d08cd3c1a', 732),
}
