"""Register the refrigerant chemistry review and diagrams."""

MANIFEST = 'provenance/platform-presentation.v351.json'
MANIFEST_SHA256 = '21516afdc3ebd744173349916b5b73d33d6e9ed44f69771bfc01aacb31d32fee'
PREDECESSOR = '9bf5f3de3f7a8024d94d8939dc59b40411a55446'
PRESENTATION_ID = 'PLATFORM-REFRIGERANT-REVIEW-20270101-v351'
HTML_PATHS = ('topics/refrigerants/f115-f502.html', 'topics/refrigerants/fridge-trials.html', 'topics/refrigerants/hfc134a.html', 'topics/refrigerants/index.html', 'topics/refrigerants/lubricants.html', 'topics/refrigerants/references.html')
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {'scripts/story_sources_publication.py', 'site/topics/refrigerants/scheme-1.svg', 'site/topics/refrigerants/scheme-2.svg', 'site/topics/refrigerants/scheme-3.svg', 'site/topics/refrigerants/scheme-4.svg'}
ADDED_SITE_PATHS = ()
V350_ADDITIONS = {
    'provenance/platform-presentation.v350.json': ('e3dd65ffb183a4c123d186ca3e55dd9cdc7ad2e3ac3da379fa347444a167da7e', 43051),
    'scripts/refrigerant_access_publication.py': ('3300a83368a920b7a3d4bac26e30cbed7b0a2d21a70145cc37f06c22d8d49845', 1021),
}
