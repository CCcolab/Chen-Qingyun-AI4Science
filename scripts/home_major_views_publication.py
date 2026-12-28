"""Register the reviewed homepage diagrams and short achievement summaries."""

MANIFEST = 'provenance/platform-presentation.v322.json'
MANIFEST_SHA256 = '0d0c983f8f3a625924bb60b85582df9700aeec9d2aff6a22e6a560379ceb72b0'
PREDECESSOR = '5f0e6a51225440f0399caf032aa909dfa8b29c95'
PRESENTATION_ID = 'PLATFORM-HOME-MAJOR-VIEWS-20261228-v322'
HTML_PATHS = (
    'index.html',
)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {'scripts/story_sources_publication.py', 'content/achievement-labels.v1.json'}
ADDED_SITE_PATHS = ()
V321_ADDITIONS = {
    'provenance/platform-presentation.v321.json': ('204959b1b5ce458f532c71720697eb56ea5050862b9ca8ede7b5b7102ce6e3d7', 12592),
    'scripts/triazole_sources_publication.py': ('1b36d0eab0f8f10ee72905f8bdcdf6f3e634b676761dccc6b9f2460dbd8c8831', 953),
}
