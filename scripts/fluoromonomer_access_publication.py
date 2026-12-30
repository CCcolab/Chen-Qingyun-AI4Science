"""Register source access and evidence notes for the fluoromonomer topic."""

MANIFEST = 'provenance/platform-presentation.v342.json'
MANIFEST_SHA256 = 'fb4742f1537a361cc8577d7239181aaa43c34999fa2978de63d8185e9e5a4c47'
PREDECESSOR = 'c7f19ad403058533c7c024857851850f543e2220'
PRESENTATION_ID = 'PLATFORM-FLUOROMONOMER-ACCESS-20261231-v342'
HTML_PATHS = (
    'topics/fluoromonomers/fluoroelastomers.html',
    'topics/fluoromonomers/hfp.html',
    'topics/fluoromonomers/references.html',
    'topics/fluoromonomers/vdf-telomerization.html',
)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {
    'scripts/story_sources_publication.py',
}
ADDED_SITE_PATHS = ()
V341_ADDITIONS = {
    'provenance/platform-presentation.v341.json': ('6deb42338fcbc977655d295851ce1015ba0c0a64ba09d2d15ba2ab8679d4475c', 203375),
    'scripts/fluoromonomer_review_publication.py': ('4dcffe279563a7912998980de670e01803e3f2f2039e3e326e7a9b9959ed1a04', 1228),
}
