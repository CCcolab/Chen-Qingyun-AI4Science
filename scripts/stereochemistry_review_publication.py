"""Publish the retrospective stereochemistry check with its source and comparison links."""

MANIFEST = 'provenance/platform-presentation.v272.json'
MANIFEST_SHA256 = '3369deb9c30cc81f54cd494f4f830679919128f7d832060f86e20a062e479f13'
PREDECESSOR = '554209e576f30a945d13db633aeef55760deb829'
PRESENTATION_ID = 'PLATFORM-STEREOCHEMISTRY-REVIEW-20261218-v272'
HTML_PATHS = ('index.html', 'research/index.html', 'topics/single-electron-transfer/index.html')
CHANGED_FILES = set(('site/index.html', 'site/research/index.html', 'site/topics/single-electron-transfer/index.html', 'scripts/story_sources_publication.py'))
ADDED_SITE_PATHS = ('research/stereochemistry/index.html', 'research/stereochemistry/phase1.pdf')
V271_ADDITIONS = {
    'provenance/platform-presentation.v271.json': ('d3111fd0ff6d478d56d80642e5122c03c60305b916c70b66edfccff164f802da', 178193),
    'scripts/ai_research_formats_publication.py': ('fb69661e1b453e14e529c946b6320c81aabf65b54c6d557f0e8fc1b2914a4433', 1267),
}
