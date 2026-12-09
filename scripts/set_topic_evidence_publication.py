"""Register verified sources for the single-electron transfer and sulfonate topics."""

MANIFEST = 'provenance/platform-presentation.v215.json'
MANIFEST_SHA256 = 'e23e7e74156cce95826e41a7497a173698c79a474df1399a5c9e6a815f4e6e81'
PREDECESSOR = '3354c894830082a0617812951e9751d2e63e14ca'
PRESENTATION_ID = 'PLATFORM-SET-TOPIC-EVIDENCE-20261209-v215'
HTML_PATHS = ('topics/single-electron-transfer/index.html', 'topics/perfluorosulfonates/index.html')
CHANGED_FILES = set(('site/topics/single-electron-transfer/index.html', 'site/topics/perfluorosulfonates/index.html', 'scripts/story_sources_publication.py'))
ADDED_SITE_PATHS = ()
V214_ADDITIONS = {
    'provenance/platform-presentation.v214.json': ('3f34be7ab2f68ce3b8d4602c71ab937843a3ffb1c3e14b8891500de6d396bb48', 35159),
    'scripts/set_topic_refinement_publication.py': ('864a7ca619b79f888e17396d8f52dbba251d189bf355e0df78a888ec5a92d02b', 846),
}
