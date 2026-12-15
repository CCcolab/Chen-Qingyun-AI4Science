"""Check the twelve teaching and service records against primary sources and related stories."""

MANIFEST = 'provenance/platform-presentation.v257.json'
MANIFEST_SHA256 = '88f283693180c18c5957698ab31387e06010777b03d8c12db83632e03eb3aa1e'
PREDECESSOR = '3258bc249af99bdd3185e998f080e605b6e39a28'
PRESENTATION_ID = 'PLATFORM-MENTORSHIP-SOURCES-20261215-v257'
HTML_PATHS = ('index.html', 'people/index.html', 'people/stories/index.html', 'topics/fluoroporphyrins/index.html')
CHANGED_FILES = set(('site/index.html', 'site/people/index.html', 'site/people/stories/index.html', 'site/topics/fluoroporphyrins/index.html', 'scripts/check_navigation.py', 'scripts/story_sources_publication.py'))
ADDED_SITE_PATHS = ()
V256_ADDITIONS = {
    'provenance/platform-presentation.v256.json': ('66f3fa429bba3ec5b4e7998ad21eb5d332585c776ad10b5594b20da0542ae733', 21912),
    'scripts/mentorship_revision_publication.py': ('d2cf1c4190a1eb32552aabc30772efe471b6effa2e4fe6059cf6abb2aaf038c3', 830),
}
