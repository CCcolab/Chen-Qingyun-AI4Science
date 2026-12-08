"""Match the F-53 homepage links to the topic overview cards."""

MANIFEST = 'provenance/platform-presentation.v201.json'
MANIFEST_SHA256 = 'a84324efccac036b0c517d1f062954188058113b320b2142a94e90785c5cc9dc'
PREDECESSOR = '83eaca6fad7134451e259e80cb1fe092e2b4d4ca'
PRESENTATION_ID = 'PLATFORM-F53-HOME-OVERVIEW-20261208-v201'
HTML_PATHS = ('index.html',)
CHANGED_FILES = set(('site/index.html', 'scripts/story_sources_publication.py'))
ADDED_SITE_PATHS = ()
V200_ADDITIONS = {
    'provenance/platform-presentation.v200.json': ('4bdcd705564d39b522b9a45e3be20afd78051c798d5be90b8695cbe7b0ba9e84', 11166),
    'scripts/f53_detail_check_publication.py': ('b27f9be3739a8cbf9a3bb7469e58818b6d7df7f34df8cd59b4e7a835de591db9', 787),
}
