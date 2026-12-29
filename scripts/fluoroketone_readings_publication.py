"""Register primary reading links and clarify the two arylamine reactions."""

MANIFEST = 'provenance/platform-presentation.v328.json'
MANIFEST_SHA256 = '0848eac76efe1606bc91f65acd36aafe2580827b005fa46ecd4366a8d6adbbfc'
PREDECESSOR = '52d14c86be90f1cd67e224457d7048d07d16aed4'
PRESENTATION_ID = 'PLATFORM-FLUOROKETONE-READINGS-20261229-v328'
HTML_PATHS = (
    'topics/early-fluoroketones/carbonyl.html',
    'topics/early-fluoroketones/references.html',
)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {'scripts/story_sources_publication.py'}
ADDED_SITE_PATHS = ()
V327_ADDITIONS = {
    'provenance/platform-presentation.v327.json': ('e974748b885e70c22b1cf4feae042efbcfd74891ce11dfeeef2ef1e9a6e5b60a', 250116),
    'scripts/fluoroketone_chapters_publication.py': ('0ac1147bdc6b654048c7bec00d157e74b060ebf4a107dbba45507a907246764f', 1424),
}
