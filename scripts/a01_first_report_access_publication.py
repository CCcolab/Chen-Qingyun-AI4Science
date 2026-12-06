"""Link the verified English scan and distinguish the two editions of the A01 first report."""

MANIFEST = 'provenance/platform-presentation.v191.json'
MANIFEST_SHA256 = '108a03a918546b1e7c6a5099944d2cae975f28c44bad80d92d8a052cc2b826ce'
PREDECESSOR = '6df5489a144ab42a2498f6b78878fb608fe81392'
PRESENTATION_ID = 'PLATFORM-A01-FIRST-REPORT-ACCESS-20261207-v191'
HTML_PATHS = ('index.html', 'topics/early-fluoroketones/index.html')
CHANGED_FILES = set(('site/index.html', 'site/topics/early-fluoroketones/index.html', 'scripts/story_sources_publication.py'))
ADDED_SITE_PATHS = ()
V190_ADDITIONS = {
    'provenance/platform-presentation.v190.json': ('81d9dc422fa878573d0091048effd08775608ae45f70dc5cb6f3ae5570972d35', 6597),
    'scripts/home_biography_source_audit_publication.py': ('d6cc1f41bdf452c3ab7995df7a1d2cf991b9180651fdb0db5e2dbec3620e546a', 798),
}
