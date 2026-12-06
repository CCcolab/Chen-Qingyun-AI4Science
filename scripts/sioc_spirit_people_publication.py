"""Register verified SIOC archival additions to the people and stories pages."""

MANIFEST = 'provenance/platform-presentation.v179.json'
MANIFEST_SHA256 = '21f92328aba4ef5ba802f528c8de33983ad7eac9a0013109fbd7299fc0a24b92'
PREDECESSOR = '4d158e79683c0fccb9d4aa79639eaf025d0b9ddd'
PRESENTATION_ID = 'PLATFORM-SIOC-SCIENTIST-SPIRIT-PEOPLE-20261206-v179'
HTML_PATHS = ('people/index.html', 'people/stories/index.html', 'topics/f53/index.html')
CHANGED_FILES = set(('site/people/index.html', 'site/people/stories/index.html', 'site/topics/f53/index.html', 'scripts/story_sources_publication.py'))
ADDED_SITE_PATHS = ()
V178_ADDITIONS = {
    'provenance/platform-presentation.v178.json': ('d458759680efc35be74c7d3700fa5509293b3fcbeffe2bac239a5d60fcd0d7ed', 2891),
    'scripts/sioc_scientist_spirit_entry_publication.py': ('0c17208662b0102f276770df5069c7d0c30f4a1712843be0ef050a38a29ca03c', 839),
}
