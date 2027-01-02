"""Register the four research branches and five chemical diagrams for v355."""

MANIFEST = 'provenance/platform-presentation.v355.json'
MANIFEST_SHA256 = '1663b13990dfe94f06810700a2862cf2a51f9275af9d95a51bbf34fe1517dd33'
PREDECESSOR = '33d7e8446299f7f59721dbcd6b89ddf261b6ed9f'
PRESENTATION_ID = 'PLATFORM-BRANCH-SCHEMES-20270102-v355'
HTML_PATHS = (
    'topics/deoxyfluorination/index.html',
    'topics/fluorinated-small-rings/index.html',
    'topics/perfluorosulfonates/index.html',
    'topics/sulfonyl-fluoride/index.html',
)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {
    'scripts/story_sources_publication.py',
}
ADDED_SITE_PATHS = ('assets/branch-schemes.css', 'assets/branch-schemes.js', 'topics/deoxyfluorination/benzyl-fluoride.svg', 'topics/fluorinated-small-rings/small-rings.svg', 'topics/perfluorosulfonates/ester-cleavage.svg', 'topics/sulfonyl-fluoride/ether-sulfonates.svg', 'topics/sulfonyl-fluoride/fluorosulfonylation.svg')
V354_ADDITIONS = {
    'provenance/platform-presentation.v354.json': ('457a54c3b11ee5b77d419f212c374874a4eedd707f848ae3d5f1af0904afde8c', 150221),
    'scripts/eight_line_literature_publication.py': ('715e7e64fa0a4474e526debd3e19eefc4ffc72a622e0696a15c0e765e4c2343f', 2379),
}
