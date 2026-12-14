"""Align the people and stories pages, including their homepage return routes."""

MANIFEST = 'provenance/platform-presentation.v241.json'
MANIFEST_SHA256 = '29b919029ec2590c1ae9289d7c30bae8be688c15834c15510d2eaacc924afdf3'
PREDECESSOR = '3e5bf6182caa946c30f4fe49a99304225cbd2bec'
PRESENTATION_ID = 'PLATFORM-PEOPLE-STORY-ROUTES-20261214-v241'
HTML_PATHS = ('people/index.html', 'people/stories/index.html')
CHANGED_FILES = set(('site/people/index.html', 'site/people/stories/index.html', 'scripts/story_sources_publication.py'))
ADDED_SITE_PATHS = ()
V240_ADDITIONS = {
    'provenance/platform-presentation.v240.json': ('82bef35d2e7a09d1d56692f1cf5a6ff9620d27aa2661973cc89df9aa7c071e61', 4082),
    'scripts/home_lineage_destinations_publication.py': ('d66fedef747abb124a8b614444023b7f1b357f9d1828355a12ad0bf9fdd4eb71', 757),
}
