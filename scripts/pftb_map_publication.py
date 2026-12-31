"""Register the PFtB homepage diagram, shared story and reference entry."""

MANIFEST = 'provenance/platform-presentation.v347.json'
MANIFEST_SHA256 = '8d08daf1bef85b0000640f558aa2f62605c05eb571ea31fa64bdabebaf0a9c29'
PREDECESSOR = '11112321ebd075832780f5c3eb03d901c4afde66'
PRESENTATION_ID = 'PLATFORM-PFTB-MAP-20261231-v347'
HTML_PATHS = ('index.html',)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {
    'scripts/check_navigation.py',
    'scripts/story_sources_publication.py',
}
ADDED_SITE_PATHS = ()
V346_ADDITIONS = {
    'provenance/platform-presentation.v346.json': ('e11da0635e9901d7dcba85e623745653d4127023f6c8b03f633944f360e87ab9', 80800),
    'scripts/pftb_review_publication.py': ('d145dab09a1377ddb02d787519e21ba39488766743ea7bb1e68a1cc0135b647b', 1012),
}
