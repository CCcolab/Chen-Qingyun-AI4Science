"""Register the fluoromonomer homepage links and six topic return labels."""

MANIFEST = 'provenance/platform-presentation.v343.json'
MANIFEST_SHA256 = '0b9efe3922bc728139f3556470b847da0d4a5ad3b8473e99131135a74a3863f9'
PREDECESSOR = '4cb82f946af0052edfcb8f53c634257a2f604931'
PRESENTATION_ID = 'PLATFORM-FLUOROMONOMER-MAP-20261231-v343'
HTML_PATHS = (
    'index.html',
    'topics/fluoromonomers/fluorobromo-oil.html',
    'topics/fluoromonomers/fluoroelastomers.html',
    'topics/fluoromonomers/hfp.html',
    'topics/fluoromonomers/index.html',
    'topics/fluoromonomers/references.html',
    'topics/fluoromonomers/vdf-telomerization.html',
)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {
    'scripts/check_navigation.py',
    'scripts/story_sources_publication.py',
}
ADDED_SITE_PATHS = ()
V342_ADDITIONS = {
    'provenance/platform-presentation.v342.json': ('fb4742f1537a361cc8577d7239181aaa43c34999fa2978de63d8185e9e5a4c47', 19647),
    'scripts/fluoromonomer_access_publication.py': ('b8cbae695742808d568a3c2057838235fca2b4871e1d3e99218068d300c5b4cd', 948),
}
