"""Register the A05 homepage links and their versioned navigation checks."""

MANIFEST = 'provenance/platform-presentation.v352.json'
MANIFEST_SHA256 = '31229e325038398705bf18ae137ef97686201729474ec11c6c49d336da827e36'
PREDECESSOR = '7205dc2fd21f60ddfee398735efa81f417b5db34'
PRESENTATION_ID = 'PLATFORM-REFRIGERANT-MAP-20270101-v352'
HTML_PATHS = ('index.html',)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {'scripts/story_sources_publication.py', 'scripts/check_navigation.py'}
ADDED_SITE_PATHS = ()
V351_ADDITIONS = {
    'provenance/platform-presentation.v351.json': ('21516afdc3ebd744173349916b5b73d33d6e9ed44f69771bfc01aacb31d32fee', 257761),
    'scripts/refrigerant_review_publication.py': ('f33e4b14bc46de73e9092d236357397c1f5b29e5192f018a964aa5b22fb57ce8', 1123),
}
