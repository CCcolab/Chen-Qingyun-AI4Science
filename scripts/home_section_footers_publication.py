"""Remove redundant homepage footer links and verify the direct diagram destinations."""

MANIFEST = 'provenance/platform-presentation.v246.json'
MANIFEST_SHA256 = '5931fb8dd6aaf616eb7569374d5a301bfb9ee1a10d9c705b5fe482685d1f0cae'
PREDECESSOR = '0c53a55c935f05d537b1fce2282e72c2ee614325'
PRESENTATION_ID = 'PLATFORM-HOME-SECTION-FOOTERS-20261214-v246'
HTML_PATHS = ('index.html',)
CHANGED_FILES = set(('site/index.html', 'scripts/story_sources_publication.py', 'scripts/check_navigation.py'))
ADDED_SITE_PATHS = ()
V245_ADDITIONS = {
    'provenance/platform-presentation.v245.json': ('d323cdbffb4a7db6c8db17a2e3f7e46251b95d221b75adf34a7cb60615b50724', 18857),
    'scripts/academic_heritage_landing_publication.py': ('14f8a46bc9af8b048db54470a89a978027ab2afa60a708fb074cc000b78da8b2', 865),
}
