"""Accept DOI links in both search forms and disambiguate the three citations in Gao et al."""

MANIFEST = 'provenance/platform-presentation.v251.json'
MANIFEST_SHA256 = '8b5b4ed1844a6ccd035ed424cd11660bd00f79b5810dec899746611c722e96d3'
PREDECESSOR = '42fa84d0c996a698e8e09973d9d3d01993d42c41'
PRESENTATION_ID = 'PLATFORM-DOI-LOOKUP-20261215-v251'
HTML_PATHS = ('achievements/citations/extensions/index.html', 'achievements/citations/openalex/index.html', 'index.html', 'topics/chen-reagent/index.html')
CHANGED_FILES = set(('site/achievements/citations/extensions/index.html', 'site/achievements/citations/openalex/index.html', 'site/index.html', 'site/topics/chen-reagent/index.html', 'scripts/story_sources_publication.py'))
ADDED_SITE_PATHS = ()
V250_ADDITIONS = {
    'provenance/platform-presentation.v250.json': ('604d3ac23e50559a2cdeb5a594d9e3ee1077dcc305b9f8556092c790f669f6aa', 22653),
    'scripts/reviewed_search_publication.py': ('f11f9890231d1890dd221ffa96d2b844f7130880aa4486a95a65209134a71f8d', 1144),
}
