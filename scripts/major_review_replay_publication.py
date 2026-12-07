"""Keep the achievement review compatible with historical publication replay."""

MANIFEST = 'provenance/platform-presentation.v196.json'
MANIFEST_SHA256 = 'c86817dfba5f83f6c71870959f28676bea98e28583d10314a373651eddeed4e8'
PREDECESSOR = 'ea3455537b303a3e95c286e1dc6066d12390a047'
PRESENTATION_ID = 'PLATFORM-MAJOR-REVIEW-REPLAY-20261207-v196'
HTML_PATHS = ('index.html',)
CHANGED_FILES = set(('site/index.html', 'scripts/story_sources_publication.py', 'scripts/public_line_labels.py'))
ADDED_SITE_PATHS = ()
V195_ADDITIONS = {
    'provenance/platform-presentation.v195.json': ('e6b70b4c277dab1c0f5b26456c7ca9170f9a8891763410caf6cebb8abe4dfdb7', 60032),
    'scripts/home_major_review_publication.py': ('c3a3dca1cad9bdeffa34de7596816205d4f688e71a7c0ac0815a298f62cf2831', 1361),
}
