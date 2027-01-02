"""Register the unified story collection and its achievements index for v356."""

MANIFEST = 'provenance/platform-presentation.v356.json'
MANIFEST_SHA256 = '603ff43a98770670e95c7621827cc86a4eb91cbe66fc9c22efe381b90754cc6f'
PREDECESSOR = 'd06a34c7676fb555c12fbb42583fe7bcd72690c1'
PRESENTATION_ID = 'PLATFORM-STORY-CENTER-20270102-v356'
HTML_PATHS = (
    'achievements/index.html',
    'people/stories/index.html',
)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {
    'scripts/story_sources_publication.py',
}
ADDED_SITE_PATHS = ()
V355_ADDITIONS = {
    'provenance/platform-presentation.v355.json': ('1663b13990dfe94f06810700a2862cf2a51f9275af9d95a51bbf34fe1517dd33', 111883),
    'scripts/branch_schemes_publication.py': ('b348eb37b788c75c368f22ec0e616da061888bdba27cea414b34982178546d94', 1241),
}
