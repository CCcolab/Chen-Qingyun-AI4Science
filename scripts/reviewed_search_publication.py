"""Index five reviewed works separately from the original OpenAlex snapshot."""

MANIFEST = 'provenance/platform-presentation.v250.json'
MANIFEST_SHA256 = '604d3ac23e50559a2cdeb5a594d9e3ee1077dcc305b9f8556092c790f669f6aa'
PREDECESSOR = '69bfa9c125a77549e1d18202b0c1ebefa7f95e96'
PRESENTATION_ID = 'PLATFORM-REVIEWED-SEARCH-20261214-v250'
HTML_PATHS = ('achievements/citations/extensions/index.html', 'achievements/citations/index.html', 'achievements/citations/openalex/index.html', 'achievements/index.html', 'index.html', 'topics/chen-reagent/index.html')
CHANGED_FILES = set(('site/achievements/citations/extensions/index.html', 'site/achievements/citations/index.html', 'site/achievements/citations/openalex/index.html', 'site/achievements/index.html', 'site/index.html', 'site/topics/chen-reagent/index.html', 'scripts/story_sources_publication.py'))
ADDED_SITE_PATHS = ()
V249_ADDITIONS = {
    'provenance/platform-presentation.v249.json': ('d43a47e96a6a386f3f9ac31eba241c81386e538b886224e8495a4c6c4ebea3c6', 8206),
    'scripts/xie_hu_access_publication.py': ('607d6ff037fc7c4f5ba362ba4610d4737f86789f2d46af15e30935f8b6ac01de', 902),
}
