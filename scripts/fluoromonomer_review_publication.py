"""Register the fluoromonomer topic review and four revised chemistry diagrams."""

MANIFEST = 'provenance/platform-presentation.v341.json'
MANIFEST_SHA256 = '6deb42338fcbc977655d295851ce1015ba0c0a64ba09d2d15ba2ab8679d4475c'
PREDECESSOR = 'fa72c98a4f52cb7a7eac1746c73c03286253970e'
PRESENTATION_ID = 'PLATFORM-FLUOROMONOMER-REVIEW-20261230-v341'
HTML_PATHS = (
    'topics/fluoromonomers/fluorobromo-oil.html',
    'topics/fluoromonomers/fluoroelastomers.html',
    'topics/fluoromonomers/hfp.html',
    'topics/fluoromonomers/index.html',
    'topics/fluoromonomers/references.html',
    'topics/fluoromonomers/vdf-telomerization.html',
)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {
    'scripts/story_sources_publication.py',
    'site/topics/fluoromonomers/scheme-1.svg',
    'site/topics/fluoromonomers/scheme-2.svg',
    'site/topics/fluoromonomers/scheme-3.svg',
    'site/topics/fluoromonomers/scheme-4.svg',
}
ADDED_SITE_PATHS = ()
V340_ADDITIONS = {
    'provenance/platform-presentation.v340.json': ('e3540adb1522c6a545c83cfd4a3e29e0e9b331fc421287ca8611e01b7a78cbd1', 2506),
    'scripts/home_panorama_hover_publication.py': ('6e0897a8c65e2ba47fef58ad019df15adaa63d5e308485d22109a7067deb78f3', 752),
}
