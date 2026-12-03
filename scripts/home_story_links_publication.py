"""Register the homepage story links and their reading destinations."""

MANIFEST = 'provenance/platform-presentation.v139.json'
MANIFEST_SHA256 = '9c20e8d4373d26600a0e3b9cf7042af2dc803b785552fa96bfa2c836d12c57f0'
PREDECESSOR = '37ee7e7763f822b822df44118820e73842f5ad35'
PRESENTATION_ID = 'PLATFORM-HOME-STORY-LINKS-20261203-v139'
HTML_PATHS = ('index.html', 'achievements/index.html', 'people/stories/index.html')
CHANGED_FILES = {
    'site/index.html',
    'site/achievements/index.html',
    'site/people/stories/index.html',
    'scripts/story_sources_publication.py',
}
V138_ADDITIONS = {
    'provenance/platform-presentation.v138.json': ('8b05ae9c428b41b4c6651560e061bef7658f0e6b4ec173c5cf474c9c1694a2e5', 23881),
    'scripts/home_people_timeline_publication.py': ('68748680fb90af30e22b0ee4e057b5dc816a4bcb6a7f366a9b702aa8a18968c3', 722),
}
