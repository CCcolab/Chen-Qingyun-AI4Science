"""Verify the F-53 primary sources and anchor the references to their specific evidence."""

MANIFEST = 'provenance/platform-presentation.v192.json'
MANIFEST_SHA256 = 'a50619a734f2d995b2dba1e65f730a7552739947aa3a80c10c19c0d815dff588'
PREDECESSOR = '91be71713a78ed0a2cc941af38b1b6ecbe2f9be9'
PRESENTATION_ID = 'PLATFORM-F53-SOURCE-PRECISION-20261207-v192'
HTML_PATHS = ('topics/f53/index.html',)
CHANGED_FILES = set(('site/topics/f53/index.html', 'scripts/story_sources_publication.py'))
ADDED_SITE_PATHS = ()
V191_ADDITIONS = {
    'provenance/platform-presentation.v191.json': ('108a03a918546b1e7c6a5099944d2cae975f28c44bad80d92d8a052cc2b826ce', 8448),
    'scripts/a01_first_report_access_publication.py': ('82fea073d3b9f2b65044e3d6dec9b8b11c85778654121a5361abafec18f6c71d', 859),
}
