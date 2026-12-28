"""Register verified triazole reaction evidence and review access links."""

MANIFEST = 'provenance/platform-presentation.v321.json'
MANIFEST_SHA256 = '204959b1b5ce458f532c71720697eb56ea5050862b9ca8ede7b5b7102ce6e3d7'
PREDECESSOR = 'b342c7c4f25d7da346f4ca2dc913a33ebbb73e61'
PRESENTATION_ID = 'PLATFORM-TRIAZOLE-SOURCES-20261228-v321'
HTML_PATHS = (
    'achievements/citations/extensions/index.html',
    'achievements/citations/international/index.html',
    'achievements/citations/openalex/index.html',
    'topics/chen-reagent/applications.html',
)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {'scripts/story_sources_publication.py'}
ADDED_SITE_PATHS = ()
V320_ADDITIONS = {
    'provenance/platform-presentation.v320.json': ('63f61e1aa5e6b1b3c6c786e6d9798df5f1bbb5b4254f0272620d095b2f3f8224', 10890),
    'scripts/nanotube_triazole_access_publication.py': ('39bf1a40302c02f79cadf67e10a4341d00189272aa29fd7d5cab87c5667fbc29', 938),
}
