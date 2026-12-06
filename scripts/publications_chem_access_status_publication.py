"""Synchronize the Chem access note and abstract link on the publications page."""

MANIFEST = 'provenance/platform-presentation.v187.json'
MANIFEST_SHA256 = 'df8b563634cde3b29068a11a28a43f435a088746c8c90c76c4a18f36be413451'
PREDECESSOR = '26452d062936e90ab92dd05c5d623ce5c4f06b10'
PRESENTATION_ID = 'PLATFORM-PUBLICATIONS-CHEM-ACCESS-20261206-v187'
HTML_PATHS = ('achievements/citations/publications/index.html',)
CHANGED_FILES = set(('site/achievements/citations/publications/index.html', 'scripts/story_sources_publication.py'))
ADDED_SITE_PATHS = ()
V186_ADDITIONS = {
    'provenance/platform-presentation.v186.json': ('cc264895d4cdabb9af5e63da30d0f8350ea1e71c5b28fcef1f42fa269c2c4a59', 2223),
    'scripts/home_chem_access_status_publication.py': ('9eb628b1acce62342bd0b1a2a0a89c1ef2fe36ebb0cdfdaa58641b7f651ad57e', 766),
}
