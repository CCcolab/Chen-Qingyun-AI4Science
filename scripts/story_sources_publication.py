"""Verify the bounded page revisions following the story navigation release."""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import story_navigation_publication as navigation
import home_achievement_links_publication as home
import study_details_publication as studies
import research_line_overviews_publication as overviews
import research_contributions_publication as contributions
import reader_directory_publication as directory
import four_primary_achievements_publication as primary
import four_eight_deepening_publication as deepening
import homepage_compaction_publication as homepage_compaction
import reader_source_cleanup_publication as reader_cleanup
import ci_compatibility_publication as ci_compat
import major_achievement_card_publication as major_card
import centenary_heritage_publication as centenary
import f53_achievement_publication as f53
import f53_followup_publication as f53_followup
import f53_card_navigation_publication as f53_card_navigation
import f53_chapter_navigation_publication as f53_chapter_navigation
import f53_original_reading_publication as f53_original_reading
import f53_product_identity_publication as f53_product_identity
import f53_evidence_links_publication as f53_evidence_links
import f53_scientific_boundaries_publication as f53_scientific_boundaries
import f53_reading_titles_publication as f53_reading_titles
import f53_reader_heading_publication as f53_reader_heading
import f53_visible_reading_publication as f53_visible_reading
import f53_reference_targets_publication as f53_reference_targets
import a04_link_review_followup_publication as a04_link_review_followup
import a04_browser_links_publication as a04_browser_links
import a04_awards_biography_publication as a04_awards_biography
import a04_award_alignment_publication as a04_award_alignment
import a06_reagent_contributions_publication as a06_reagent_contributions
import a08_porphyrin_contributions_publication as a08_porphyrin_contributions
import a07_set_contributions_publication as a07_set_contributions
import major_achievement_overviews_publication as major_achievement_overviews
import a06_overview_alignment_publication as a06_overview_alignment
import a08_porphyrin_editorial_publication as a08_porphyrin_editorial
import a07_set_editorial_publication as a07_set_editorial
import a06_reagent_editorial_publication as a06_reagent_editorial
import a08_porphyrin_achievement_publication as a08_porphyrin_achievement
import a08_porphyrin_context_publication as a08_porphyrin_context
import a07_set_context_publication as a07_set_context
import major_achievement_banners_publication as major_achievement_banners
import a06_reagent_depth_publication as a06_reagent_depth
import major_achievement_navigation_publication as major_achievement_navigation
import major_achievement_titles_publication as major_achievement_titles
import a06_reader_audit_publication as a06_reader_audit
import a06_a08_reader_links_publication as a06_a08_reader_links
import a07_reader_links_publication as a07_reader_links
import a07_biography_followup_publication as a07_biography_followup
import a07_biography_site_publication as a07_biography_site
import home_major_achievements_publication as home_major_achievements
import home_biography_publication as home_biography
import home_research_lines_publication as home_research_lines
import home_research_lines_layout_publication as home_research_lines_layout
import home_research_lines_navigation_publication as home_research_lines_navigation
import home_equal_research_cards_publication as home_equal_research_cards
import international_coverage_publication as international_coverage
import international_coverage_biography_publication as international_coverage_biography
import international_coverage_references_publication as international_coverage_references
import international_coverage_link_review_publication as international_coverage_link_review
import international_coverage_access_publication as international_coverage_access
import home_research_timeline_publication as home_research_timeline
import home_reference_consolidation_publication as home_reference_consolidation
import home_hero_copy_publication as home_hero_copy
import home_hero_source_publication as home_hero_source
import home_hero_memorial_publication as home_hero_memorial
import platform_title_publication as platform_title
import home_story_reading_publication as home_story_reading
import ai_reading_publication as ai_reading
import platform_heritage_title_publication as platform_heritage_title
import home_reference_reading_publication as reference_reading
import home_platform_publication as home_platform
import home_reading_paths_publication as home_reading_paths
import home_achievement_lines_publication as home_achievement_lines
import research_line_topic_entries_publication as topic_entries
import home_topic_links_cleanup_publication as home_topic_links
import awards_and_honors_publication as awards_and_honors
import awards_source_access_publication as awards_source_access
import public_editorial_cleanup_publication as public_editorial_cleanup
import recent_topic_citations_publication as recent_topic_citations
import citation_copy_routing_publication as citation_copy_routing
import home_achievement_echo_publication as home_achievement_echo
import home_achievement_echo_sources_publication as home_achievement_echo_sources
import honors_impact_overview_publication as honors_impact_overview
import honors_citation_archive_publication as honors_citation_archive
import honors_chapters_publication as honors_chapters
import honors_sample_scope_publication as honors_sample_scope
import home_people_timeline_publication as home_people_timeline
import home_story_links_publication as home_story_links
import chen_biography_publication as chen_biography
import homepage_trim_publication as homepage_trim
import home_platform_removal_publication as home_platform_removal
import echo_chronology_publication as echo_chronology
import citation_chronology_publication as citation_chronology
import home_biography_events_publication as home_biography_events
import home_biography_alignment_publication as home_biography_alignment
import home_biography_copy_publication as home_biography_copy
import a01_chronology_publication as a01_chronology
import a01_chronology_archive_publication as a01_chronology_archive
import home_biography_tidy_publication as home_biography_tidy
import home_heritage_book_publication as home_heritage_book
import achievement_echo_polish_publication as achievement_echo_polish
import achievement_echo_compact_publication as achievement_echo_compact
import major_card_refinement_publication as major_card_refinement
import home_research_lines_refinement_publication as home_research_lines_refinement
import home_research_lines_validation_publication as home_research_lines_validation
import home_research_lines_routes_publication as home_research_lines_routes
import home_heritage_summary_publication as home_heritage_summary
import home_reference_catalog_publication as home_reference_catalog
import home_achievement_diagram_publication as home_achievement_diagram
import international_evidence_publication as international_evidence
import international_evidence_followup_publication as international_evidence_followup
import home_international_citation_links_publication as home_international_citation_links
import international_review_archive_publication as international_review_archive
import home_honors_five_sections_publication as home_honors_five_sections
import contemporary_extensions_archive_publication as contemporary_extensions_archive
import awards_archive_publication as awards_archive
import awards_archive_asset_identity_publication as awards_archive_asset_identity
import biography_publications_archive_publication as biography_publications_archive
import biography_publications_labels_publication as biography_publications_labels
import openalex_archive_overview_publication as openalex_archive_overview
import honors_citations_consistency_publication as honors_citations_consistency
import home_color_portrait_publication as home_color_portrait
import home_color_portrait_caption_publication as home_color_portrait_caption
import sioc_academic_achievements_publication as sioc_academic_achievements
import home_research_lines_diagram_publication as home_research_lines_diagram
import home_research_lines_source_review_publication as home_research_lines_source_review
import sioc_scientist_spirit_entry_publication as sioc_scientist_spirit_entry
import sioc_spirit_people_publication as sioc_spirit_people
import sioc_spirit_visit_wording_publication as sioc_spirit_visit_wording
import home_echo_publications_layout_publication as home_echo_publications_layout
import home_echo_cover_publication as home_echo_cover
import home_echo_inline_cover_publication as home_echo_inline_cover
import home_reference_links_publication as home_reference_links
import home_chem_publisher_note_publication as home_chem_publisher_note
import home_chem_access_status_publication as home_chem_access_status
import publications_chem_access_status_publication as publications_chem_access_status
import site_chem_citation_access_publication as site_chem_citation_access
import home_biography_chronicle_publication as home_biography_chronicle
import home_biography_source_audit_publication as home_biography_source_audit
import a01_first_report_access_publication as a01_first_report_access
import f53_source_precision_publication as f53_source_precision
import f53_paragraph_locator_publication as f53_paragraph_locator
import f53_reference_alias_publication as f53_reference_alias
import home_major_review_publication as home_major_review
import major_review_replay_publication as major_review_replay
import major_review_navigation_publication as major_review_navigation
import home_review_final_copy_publication as home_review_final_copy
import home_memorial_intro_publication as home_memorial_intro
import f53_detail_check_publication as f53_detail_check
import f53_home_overview_publication as f53_home_overview
import f53_reading_consolidation_publication as f53_reading_consolidation
import f53_overview_links_publication as f53_overview_links
import f53_research_evidence_publication as f53_research_evidence
import f53_evidence_access_publication as f53_evidence_access
import f53_continuity_mobile_publication as f53_continuity_mobile
import f53_section_evidence_publication as f53_section_evidence
import f53_schemes_publication as f53_schemes
import f53_workorder_completion_publication as f53_workorder_completion
import chen_reagent_topic_publication as chen_reagent_topic
import chen_reagent_impact_publication as chen_reagent_impact
import chen_reagent_schemes_publication as chen_reagent_schemes
import chen_reagent_impact_evidence_publication as chen_reagent_impact_evidence
import set_topic_refinement_publication as set_topic_refinement
import set_topic_evidence_publication as set_topic_evidence
import set_schemes_publication as set_schemes
import chen_reagent_reception_publication as chen_reagent_reception
import fluoroporphyrin_focus_publication as fluoroporphyrin_focus
import fluoroporphyrin_schemes_publication as fluoroporphyrin_schemes
import major_topics_link_review_publication as major_topics_link_review
import major_topics_nav_style_publication as major_topics_nav_style
import people_biography_publication as people_biography
import people_life_sources_publication as people_life_sources
import home_biography_details_publication as home_biography_details
import diagram_loading_publication as diagram_loading
import fluoroketone_reader_publication as fluoroketone_reader
import fluoromonomer_reader_publication as fluoromonomer_reader
import pftb_reader_publication as pftb_reader
import refrigerant_reader_publication as refrigerant_reader
import chapter_navigation_publication as chapter_navigation
import tongji_catalogue_publication as tongji_catalogue
import topic_editorial_publication as topic_editorial
import mathnet_catalogue_publication as mathnet_catalogue
import doklady_holdings_publication as doklady_holdings
import topic_structure_publication as topic_structure
import vdf_paper_fold_publication as vdf_paper_fold
import vdf_paper_source_publication as vdf_paper_source
import topic_evidence_folds_publication as topic_evidence_folds
import home_heritage_consolidation_publication as home_heritage_consolidation
import home_lineage_destinations_publication as home_lineage_destinations
import people_story_routes_publication as people_story_routes
import people_table_reflow_publication as people_table_reflow
import verified_citation_contexts_publication as verified_citation_contexts
import home_citation_highlights_publication as home_citation_highlights
import academic_heritage_landing_publication as academic_heritage_landing
import home_section_footers_publication as home_section_footers
import people_teaching_service_publication as people_teaching_service
import review_battery_evidence_publication as review_battery_evidence
import xie_hu_access_publication as xie_hu_access
import reviewed_search_publication as reviewed_search
import doi_lookup_publication as doi_lookup
import life_graphic_publication as life_graphic
import life_graphic_revision_publication as life_graphic_revision
import mentorship_graphic_publication as mentorship_graphic
import mentorship_records_publication as mentorship_records
import mentorship_revision_publication as mentorship_revision
import mentorship_sources_publication as mentorship_sources
import diagram_topics_publication as diagram_topics
import quzhou_exchange_publication as quzhou_exchange
import quzhou_filing_publication as quzhou_filing
import quzhou_industry_publication as quzhou_industry
import biography_award_links_publication as biography_award_links
import mentorship_navigation_publication as mentorship_navigation
import mentorship_reading_publication as mentorship_reading
import media_guide_publication as media_guide
import media_playback_publication as media_playback
import epfl_citation_publication as epfl_citation
import small_ring_access_publication as small_ring_access
import small_ring_navigation_publication as small_ring_navigation
import diagram_landings_publication as diagram_landings
import ai_research_formats_publication as ai_research_formats
import pftb_spectra_publication as pftb_spectra
import biography_image_publication as biography_image
import topic_schemes_publication as topic_schemes
import home_diagrams_publication as home_diagrams
import home_load_publication as home_load
import home_stream_publication as home_stream
import home_delivery_publication as home_delivery
import organofluorine_books_publication as organofluorine_books
import home_memorial_publication as home_memorial
import portrait_caption_publication as portrait_caption
import chen_methods_publication as chen_methods
import organofluorine_reference_publication as organofluorine_reference
import early_organofluorine_references_publication as early_organofluorine_references
import chen_primary_evidence_publication as chen_primary_evidence
import chen_reagent_sections_publication as chen_reagent_sections
import chen_reagent_catalysis_publication as chen_reagent_catalysis
import chen_reagent_evidence_publication as chen_reagent_evidence
import chen_reagent_diagrams_publication as chen_reagent_diagrams
import chen_reagent_line_publication as chen_reagent_line
import chen_reagent_tfda_publication as chen_reagent_tfda
import chen_reagent_tfda_access_publication as chen_reagent_tfda_access
import chen_reagent_applications_publication as chen_reagent_applications
import chen_reagent_applications_access_publication as chen_reagent_applications_access
import chen_fluoroform_video_publication as chen_fluoroform_video
import chen_indazole_sodium_publication as chen_indazole_sodium
import chen_applications_references_publication as chen_applications_references
import chen_reagent_pages_publication as chen_reagent_pages
import chen_reagent_mechanism_publication as chen_reagent_mechanism
import f53_pages_publication as f53_pages
import f53_access_publication as f53_access
import f53_line_publication as f53_line
import f53_routes_publication as f53_routes
import f53_evidence_publication as f53_evidence
import f53_reading_publication as f53_reading
import a07_set_pages_publication as a07_set_pages
import a07_set_reading_publication as a07_set_reading
import a07_set_evidence_publication as a07_set_evidence
import a07_set_links_publication as a07_set_links
import a07_set_line_publication as a07_set_line
import mobile_navigation_publication as mobile_navigation
import chen_reagent_return_publication as chen_reagent_return
import map_return_publication as map_return
import a08_porphyrin_pages_publication as a08_porphyrin_pages
import a08_porphyrin_evidence_publication as a08_porphyrin_evidence
import a08_porphyrin_map_publication as a08_porphyrin_map
import f53_set_chapter_links_publication as f53_set_chapter_links
import a08_chapter_links_publication as a08_chapter_links
import nanotube_triazole_citations_publication as nanotube_triazole_citations
import nanotube_triazole_access_publication as nanotube_triazole_access
import triazole_sources_publication as triazole_sources
import home_major_views_publication as home_major_views
import chen_mechanism_link_publication as chen_mechanism_link
import hcfc_porphyrin_evidence_publication as hcfc_porphyrin_evidence
import open_research_files_publication as open_research_files
import achievement_evidence_links_publication as achievement_evidence_links
import fluoroketone_chapters_publication as fluoroketone_chapters
import fluoroketone_readings_publication as fluoroketone_readings
import fluoroketone_evidence_publication as fluoroketone_evidence
import fluoroketone_table_publication as fluoroketone_table
import home_panorama_publication as home_panorama
import home_panorama_v8_publication as home_panorama_v8
import porphyrin_pyne1_publication as porphyrin_pyne1
import porphyrin_years_publication as porphyrin_years
import topic_diagram_years_publication as topic_diagram_years
import home_diagram_years_publication as home_diagram_years
import home_panorama_brief_publication as home_panorama_brief
import home_panorama_palette_publication as home_panorama_palette
import fluoromonomer_chapters_publication as fluoromonomer_chapters
import home_panorama_hover_publication as home_panorama_hover
import fluoromonomer_review_publication as fluoromonomer_review
import fluoromonomer_access_publication as fluoromonomer_access
import fluoromonomer_map_publication as fluoromonomer_map
import pftb_chapters_publication as pftb_chapters
import pftb_access_publication as pftb_access
import pftb_review_publication as pftb_review
import pftb_map_publication as pftb_map
import home_panorama_v9_publication as home_panorama_v9
import refrigerant_chapters_publication as refrigerant_chapters
import refrigerant_access_publication as refrigerant_access
import refrigerant_review_publication as refrigerant_review
import refrigerant_map_publication as refrigerant_map
import eight_line_review_publication as eight_line_review
import eight_line_literature_publication as eight_line_literature
import branch_schemes_publication as branch_schemes
import story_center_publication as story_center
import story_reading_publication as story_reading
from stories_rebalance_publication import PUBLICATION_PATHS, _file, _identity, _reconstruct, _sha


MANIFEST = 'provenance/platform-presentation.v50.json'
MANIFEST_SHA256 = '1d392c6af7f1ff6d2d226570fc363502559ff934d1ac14133515635a04e53f3f'
PRESENTATION_ID = 'PLATFORM-STORY-SOURCES-20261119-v50'
PREDECESSOR = '8a99ea44f5deb956041e9ff5720d29bfd10c4d94'
STORY = 'people/stories/index.html'
CHANGED_FILES = {'site/'+STORY, 'scripts/a01_publication_contract.py', 'scripts/check_site.py'}
_projections = {}


def _manifest(root, path=MANIFEST, digest=MANIFEST_SHA256, html_paths=(STORY,),
              files=CHANGED_FILES, added_paths=()):
    raw = _file(root, path).read_bytes()
    if _sha(raw) != digest:
        raise ValueError('Page revision manifest differs from the reviewed changes: '+path)
    data = json.loads(raw)
    if data['changed_html_paths'] != list(html_paths) or {row['path'] for row in data['reversible_text_files']} != files:
        raise ValueError('Page revision exceeds the reviewed paths: '+path)
    if tuple(row['path'] for row in data.get('added_site_entries', ())) != added_paths:
        raise ValueError('Page revision adds unreviewed website paths: '+path)
    return data


def _v49_files(root):
    preceding = navigation._manifest(root)
    return {**navigation.PREVIOUS_FILES, **_revised_files(preceding),
            navigation.MANIFEST: (navigation.MANIFEST_SHA256, 74962),
            'scripts/story_navigation_publication.py':
                ('3ba857bf5b4e5fca4ee685595dfa4231e87042bbfea0d378dd886e07337b4010', 6334)}


def _revised_files(data):
    return {row['path']: (row['new_sha256'], row['new_bytes']) for row in data['reversible_text_files']}


def _project(root, data, identities):
    """Restore the complete predecessor tree and verify cached files on every use."""
    root = root.resolve()
    edited = {row['path']: row for row in data['reversible_text_files']}
    site = root/'site'
    members = {p.relative_to(site).as_posix() for p in site.rglob('*') if p.is_file() or p.is_symlink()}
    added = data.get('added_site_entries', ())
    if members != {name[5:] for name in identities if name.startswith('site/')} | {row['path'] for row in added}:
        raise ValueError('Story source update changed the website member set')
    for row in added:
        if _identity(_file(site, row['path']).read_bytes()) != (row['sha256'], row['bytes']):
            raise ValueError('New website member differs from the reviewed copy: '+row['path'])
    cache = _projections.get(root)
    temporary = cache or TemporaryDirectory(prefix='ss50-', dir=root.parent)
    target = Path(temporary.name)
    for name, expected in identities.items():
        value = _file(root, name).read_bytes()
        if name in edited:
            value = _reconstruct(value, edited[name], data['reverse_text_patch_pool'])
        if _identity(value) != expected:
            raise ValueError('Story source predecessor mismatch: '+name)
        if cache:
            if _file(target, name).read_bytes() != value:
                raise ValueError('Cached story source predecessor changed: '+name)
        else:
            destination = target/name
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(value)
    _projections[root] = temporary
    return target


def _previous(root):
    revisions = ((home, home.V50_ADDITIONS), (studies, studies.V51_ADDITIONS),
                 (overviews, overviews.V52_ADDITIONS), (contributions, contributions.V53_ADDITIONS),
                 (directory, directory.V54_ADDITIONS), (primary, primary.V55_ADDITIONS),
                 (deepening, deepening.V56_ADDITIONS),
                 (homepage_compaction, homepage_compaction.V57_ADDITIONS),
                 (reader_cleanup, reader_cleanup.V58_ADDITIONS),
                 (ci_compat, ci_compat.V59_ADDITIONS),
                 (major_card, major_card.V60_ADDITIONS),
                 (centenary, centenary.V61_ADDITIONS),
                 (f53, f53.V62_ADDITIONS),
                 (f53_followup, f53_followup.V63_ADDITIONS),
                 (f53_card_navigation, f53_card_navigation.V64_ADDITIONS),
                 (f53_chapter_navigation, f53_chapter_navigation.V65_ADDITIONS),
                 (f53_original_reading, f53_original_reading.V66_ADDITIONS),
                 (f53_product_identity, f53_product_identity.V67_ADDITIONS),
                 (f53_evidence_links, f53_evidence_links.V68_ADDITIONS),
                 (f53_scientific_boundaries, f53_scientific_boundaries.V69_ADDITIONS),
                 (f53_reading_titles, f53_reading_titles.V70_ADDITIONS),
                 (f53_reader_heading, f53_reader_heading.V71_ADDITIONS),
                 (f53_visible_reading, f53_visible_reading.V72_ADDITIONS),
                 (f53_reference_targets, f53_reference_targets.V73_ADDITIONS),
                 (a04_link_review_followup, a04_link_review_followup.V74_ADDITIONS),
                 (a04_browser_links, a04_browser_links.V75_ADDITIONS),
                 (a04_awards_biography, a04_awards_biography.V76_ADDITIONS),
                 (a04_award_alignment, a04_award_alignment.V77_ADDITIONS),
                 (a06_reagent_contributions, a06_reagent_contributions.V78_ADDITIONS),
                 (a08_porphyrin_contributions, a08_porphyrin_contributions.V79_ADDITIONS),
                 (a07_set_contributions, a07_set_contributions.V80_ADDITIONS),
                 (major_achievement_overviews, major_achievement_overviews.V81_ADDITIONS),
                 (a06_overview_alignment, a06_overview_alignment.V82_ADDITIONS),
                 (a08_porphyrin_editorial, a08_porphyrin_editorial.V83_ADDITIONS),
                 (a07_set_editorial, a07_set_editorial.V84_ADDITIONS),
                 (a06_reagent_editorial, a06_reagent_editorial.V85_ADDITIONS),
                 (a08_porphyrin_achievement, a08_porphyrin_achievement.V86_ADDITIONS),
                 (a08_porphyrin_context, a08_porphyrin_context.V87_ADDITIONS),
                 (a07_set_context, a07_set_context.V88_ADDITIONS),
                 (major_achievement_banners, major_achievement_banners.V89_ADDITIONS),
                 (a06_reagent_depth, a06_reagent_depth.V90_ADDITIONS),
                 (major_achievement_navigation, major_achievement_navigation.V91_ADDITIONS),
                 (major_achievement_titles, major_achievement_titles.V92_ADDITIONS),
                 (a06_reader_audit, a06_reader_audit.V93_ADDITIONS),
                 (a06_a08_reader_links, a06_a08_reader_links.V94_ADDITIONS),
                 (a07_reader_links, a07_reader_links.V95_ADDITIONS),
                 (a07_biography_followup, a07_biography_followup.V96_ADDITIONS),
                 (a07_biography_site, a07_biography_site.V97_ADDITIONS),
                 (home_major_achievements, home_major_achievements.V98_ADDITIONS),
                 (home_biography, home_biography.V99_ADDITIONS),
                 (home_research_lines, home_research_lines.V100_ADDITIONS),
                 (home_research_lines_layout, home_research_lines_layout.V101_ADDITIONS),
                 (home_research_lines_navigation, home_research_lines_navigation.V102_ADDITIONS),
                 (home_equal_research_cards, home_equal_research_cards.V103_ADDITIONS),
                 (international_coverage, international_coverage.V104_ADDITIONS),
                 (international_coverage_biography, international_coverage_biography.V105_ADDITIONS),
                 (international_coverage_references, international_coverage_references.V106_ADDITIONS),
                 (international_coverage_link_review, international_coverage_link_review.V107_ADDITIONS),
                 (international_coverage_access, international_coverage_access.V108_ADDITIONS),
                 (home_research_timeline, home_research_timeline.V109_ADDITIONS),
                 (home_reference_consolidation, home_reference_consolidation.V110_ADDITIONS),
                 (home_hero_copy, home_hero_copy.V111_ADDITIONS),
                 (home_hero_source, home_hero_source.V112_ADDITIONS),
                 (home_hero_memorial, home_hero_memorial.V113_ADDITIONS),
                 (platform_title, platform_title.V114_ADDITIONS),
                 (home_story_reading, home_story_reading.V115_ADDITIONS),
                 (ai_reading, ai_reading.V116_ADDITIONS),
                 (platform_heritage_title, platform_heritage_title.V117_ADDITIONS),
                 (reference_reading, reference_reading.V118_ADDITIONS),
                 (home_platform, home_platform.V119_ADDITIONS),
                 (home_reading_paths, home_reading_paths.V120_ADDITIONS),
                 (home_achievement_lines, home_achievement_lines.V121_ADDITIONS),
                 (topic_entries, topic_entries.V122_ADDITIONS),
                 (home_topic_links, home_topic_links.V123_ADDITIONS),
                 (awards_and_honors, awards_and_honors.V126_ADDITIONS),
                 (awards_source_access, awards_source_access.V127_ADDITIONS),
                 (public_editorial_cleanup, public_editorial_cleanup.V128_ADDITIONS),
                 (citation_copy_routing, citation_copy_routing.V129_ADDITIONS),
                 (recent_topic_citations, recent_topic_citations.V130_ADDITIONS),
                 (home_achievement_echo, home_achievement_echo.V131_ADDITIONS),
                 (home_achievement_echo_sources, home_achievement_echo_sources.V132_ADDITIONS),
                 (honors_impact_overview, honors_impact_overview.V133_ADDITIONS),
                 (honors_citation_archive, honors_citation_archive.V134_ADDITIONS),
                 (honors_chapters, honors_chapters.V135_ADDITIONS),
                 (honors_sample_scope, honors_sample_scope.V136_ADDITIONS),
                 (home_people_timeline, home_people_timeline.V137_ADDITIONS),
                 (home_story_links, home_story_links.V138_ADDITIONS),
                 (chen_biography, chen_biography.V139_ADDITIONS),
                 (homepage_trim, homepage_trim.V140_ADDITIONS),
                 (home_platform_removal, home_platform_removal.V141_ADDITIONS),
                 (echo_chronology, echo_chronology.V142_ADDITIONS),
                 (citation_chronology, citation_chronology.V143_ADDITIONS),
                 (home_biography_events, home_biography_events.V144_ADDITIONS),
                 (home_biography_alignment, home_biography_alignment.V145_ADDITIONS),
                 (home_biography_copy, home_biography_copy.V146_ADDITIONS),
                 (a01_chronology, a01_chronology.V147_ADDITIONS),
                 (a01_chronology_archive, a01_chronology_archive.V148_ADDITIONS),
                 (home_biography_tidy, home_biography_tidy.V149_ADDITIONS),
                 (home_heritage_book, home_heritage_book.V150_ADDITIONS),
                 (achievement_echo_polish, achievement_echo_polish.V151_ADDITIONS),
                 (achievement_echo_compact, achievement_echo_compact.V152_ADDITIONS),
                 (major_card_refinement, major_card_refinement.V153_ADDITIONS),
                 (home_research_lines_refinement, home_research_lines_refinement.V154_ADDITIONS),
                 (home_research_lines_validation, home_research_lines_validation.V155_ADDITIONS),
                 (home_research_lines_routes, home_research_lines_routes.V156_ADDITIONS),
                 (home_heritage_summary, home_heritage_summary.V157_ADDITIONS),
                 (home_reference_catalog, home_reference_catalog.V158_ADDITIONS),
                 (home_achievement_diagram, home_achievement_diagram.V159_ADDITIONS),
                 (international_evidence, international_evidence.V160_ADDITIONS),
                 (international_evidence_followup, international_evidence_followup.V161_ADDITIONS),
                 (home_international_citation_links, home_international_citation_links.V162_ADDITIONS),
                 (international_review_archive, international_review_archive.V163_ADDITIONS),
                 (home_honors_five_sections, home_honors_five_sections.V164_ADDITIONS),
                 (contemporary_extensions_archive, contemporary_extensions_archive.V165_ADDITIONS),
                 (awards_archive, awards_archive.V166_ADDITIONS),
                 (awards_archive_asset_identity, awards_archive_asset_identity.V167_ADDITIONS),
                 (biography_publications_archive, biography_publications_archive.V168_ADDITIONS),
                 (biography_publications_labels, biography_publications_labels.V169_ADDITIONS),
                 (openalex_archive_overview, openalex_archive_overview.V170_ADDITIONS),
                 (honors_citations_consistency, honors_citations_consistency.V171_ADDITIONS),
                 (home_color_portrait, home_color_portrait.V172_ADDITIONS),
                 (home_color_portrait_caption, home_color_portrait_caption.V173_ADDITIONS),
                 (sioc_academic_achievements, sioc_academic_achievements.V174_ADDITIONS),
                 (home_research_lines_diagram, home_research_lines_diagram.V175_ADDITIONS),
                 (home_research_lines_source_review, home_research_lines_source_review.V176_ADDITIONS),
                 (sioc_scientist_spirit_entry, sioc_scientist_spirit_entry.V177_ADDITIONS),
                 (sioc_spirit_people, sioc_spirit_people.V178_ADDITIONS),
                 (sioc_spirit_visit_wording, sioc_spirit_visit_wording.V179_ADDITIONS),
                 (home_echo_publications_layout, home_echo_publications_layout.V180_ADDITIONS),
                 (home_echo_cover, home_echo_cover.V181_ADDITIONS),
                 (home_echo_inline_cover, home_echo_inline_cover.V182_ADDITIONS),
                 (home_reference_links, home_reference_links.V183_ADDITIONS),
                 (home_chem_publisher_note, home_chem_publisher_note.V184_ADDITIONS),
                 (home_chem_access_status, home_chem_access_status.V185_ADDITIONS),
                 (publications_chem_access_status, publications_chem_access_status.V186_ADDITIONS),
                 (site_chem_citation_access, site_chem_citation_access.V187_ADDITIONS),
                 (home_biography_chronicle, home_biography_chronicle.V188_ADDITIONS),
                 (home_biography_source_audit, home_biography_source_audit.V189_ADDITIONS),
                 (a01_first_report_access, a01_first_report_access.V190_ADDITIONS),
                 (f53_source_precision, f53_source_precision.V191_ADDITIONS),
                 (f53_paragraph_locator, f53_paragraph_locator.V192_ADDITIONS),
                 (f53_reference_alias, f53_reference_alias.V193_ADDITIONS),
                 (home_major_review, home_major_review.V194_ADDITIONS),
                 (major_review_replay, major_review_replay.V195_ADDITIONS),
                 (major_review_navigation, major_review_navigation.V196_ADDITIONS),
                 (home_review_final_copy, home_review_final_copy.V197_ADDITIONS),
                 (home_memorial_intro, home_memorial_intro.V198_ADDITIONS),
                 (f53_detail_check, f53_detail_check.V199_ADDITIONS),
                 (f53_home_overview, f53_home_overview.V200_ADDITIONS),
                 (f53_reading_consolidation, f53_reading_consolidation.V201_ADDITIONS),
                 (f53_overview_links, f53_overview_links.V202_ADDITIONS),
                 (f53_research_evidence, f53_research_evidence.V203_ADDITIONS),
                 (f53_evidence_access, f53_evidence_access.V204_ADDITIONS),
                 (f53_continuity_mobile, f53_continuity_mobile.V205_ADDITIONS),
                 (f53_section_evidence, f53_section_evidence.V206_ADDITIONS),
                 (f53_schemes, f53_schemes.V207_ADDITIONS),
                 (f53_workorder_completion, f53_workorder_completion.V208_ADDITIONS),
                 (chen_reagent_topic, chen_reagent_topic.V209_ADDITIONS),
                 (chen_reagent_impact, chen_reagent_impact.V210_ADDITIONS),
                 (chen_reagent_schemes, chen_reagent_schemes.V211_ADDITIONS),
                 (chen_reagent_impact_evidence, chen_reagent_impact_evidence.V212_ADDITIONS),
                 (set_topic_refinement, set_topic_refinement.V213_ADDITIONS),
                 (set_topic_evidence, set_topic_evidence.V214_ADDITIONS),
                 (set_schemes, set_schemes.V215_ADDITIONS),
                 (chen_reagent_reception, chen_reagent_reception.V216_ADDITIONS),
                 (fluoroporphyrin_focus, fluoroporphyrin_focus.V217_ADDITIONS),
                 (fluoroporphyrin_schemes, fluoroporphyrin_schemes.V218_ADDITIONS),
                 (major_topics_link_review, major_topics_link_review.V219_ADDITIONS),
                 (major_topics_nav_style, major_topics_nav_style.V220_ADDITIONS),
                 (people_biography, people_biography.V221_ADDITIONS),
                 (people_life_sources, people_life_sources.V222_ADDITIONS),
                 (home_biography_details, home_biography_details.V223_ADDITIONS),
                 (diagram_loading, diagram_loading.V224_ADDITIONS),
                 (fluoroketone_reader, fluoroketone_reader.V225_ADDITIONS),
                 (fluoromonomer_reader, fluoromonomer_reader.V226_ADDITIONS),
                 (pftb_reader, pftb_reader.V227_ADDITIONS),
                 (refrigerant_reader, refrigerant_reader.V228_ADDITIONS),
                 (chapter_navigation, chapter_navigation.V229_ADDITIONS),
                 (tongji_catalogue, tongji_catalogue.V230_ADDITIONS),
                 (topic_editorial, topic_editorial.V231_ADDITIONS),
                 (mathnet_catalogue, mathnet_catalogue.V232_ADDITIONS),
                 (doklady_holdings, doklady_holdings.V233_ADDITIONS),
                 (topic_structure, topic_structure.V234_ADDITIONS),
                 (vdf_paper_fold, vdf_paper_fold.V235_ADDITIONS),
                 (vdf_paper_source, vdf_paper_source.V236_ADDITIONS),
                 (topic_evidence_folds, topic_evidence_folds.V237_ADDITIONS),
                 (home_heritage_consolidation, home_heritage_consolidation.V238_ADDITIONS),
                 (home_lineage_destinations, home_lineage_destinations.V239_ADDITIONS),
                 (people_story_routes, people_story_routes.V240_ADDITIONS),
                 (people_table_reflow, people_table_reflow.V241_ADDITIONS),
                 (verified_citation_contexts, verified_citation_contexts.V242_ADDITIONS),
                 (home_citation_highlights, home_citation_highlights.V243_ADDITIONS),
                 (academic_heritage_landing, academic_heritage_landing.V244_ADDITIONS),
                 (home_section_footers, home_section_footers.V245_ADDITIONS),
                 (people_teaching_service, people_teaching_service.V246_ADDITIONS),
                 (review_battery_evidence, review_battery_evidence.V247_ADDITIONS),
                 (xie_hu_access, xie_hu_access.V248_ADDITIONS),
                 (reviewed_search, reviewed_search.V249_ADDITIONS),
                 (doi_lookup, doi_lookup.V250_ADDITIONS),
                 (life_graphic, life_graphic.V251_ADDITIONS),
                 (life_graphic_revision, life_graphic_revision.V252_ADDITIONS),
                 (mentorship_graphic, mentorship_graphic.V253_ADDITIONS),
                 (mentorship_records, mentorship_records.V254_ADDITIONS),
                 (mentorship_revision, mentorship_revision.V255_ADDITIONS),
                 (mentorship_sources, mentorship_sources.V256_ADDITIONS),
                 (diagram_topics, diagram_topics.V257_ADDITIONS),
                 (quzhou_exchange, quzhou_exchange.V258_ADDITIONS),
                 (quzhou_filing, quzhou_filing.V259_ADDITIONS),
                 (quzhou_industry, quzhou_industry.V260_ADDITIONS),
                 (biography_award_links, biography_award_links.V261_ADDITIONS),
                 (mentorship_navigation, mentorship_navigation.V262_ADDITIONS),
                 (mentorship_reading, mentorship_reading.V263_ADDITIONS),
                 (media_guide, media_guide.V264_ADDITIONS),
                 (media_playback, media_playback.V265_ADDITIONS),
                 (epfl_citation, epfl_citation.V266_ADDITIONS),
                 (small_ring_access, small_ring_access.V267_ADDITIONS),
                 (small_ring_navigation, small_ring_navigation.V268_ADDITIONS),
                 (diagram_landings, diagram_landings.V269_ADDITIONS),
                 (ai_research_formats, ai_research_formats.V270_ADDITIONS),
                 (pftb_spectra, pftb_spectra.V271_ADDITIONS),
                 (biography_image, biography_image.V272_ADDITIONS),
                 (topic_schemes, topic_schemes.V273_ADDITIONS),
                 (home_diagrams, home_diagrams.V274_ADDITIONS),
                 (home_load, home_load.V275_ADDITIONS),
                 (home_stream, home_stream.V276_ADDITIONS),
                 (home_delivery, home_delivery.V277_ADDITIONS),
                 (organofluorine_books, organofluorine_books.V278_ADDITIONS),
                 (home_memorial, home_memorial.V279_ADDITIONS),
                 (portrait_caption, portrait_caption.V280_ADDITIONS),
                 (chen_methods, chen_methods.V281_ADDITIONS),
                 (organofluorine_reference, organofluorine_reference.V282_ADDITIONS),
                 (early_organofluorine_references, early_organofluorine_references.V283_ADDITIONS),
                 (chen_primary_evidence, chen_primary_evidence.V284_ADDITIONS),
                 (chen_reagent_sections, chen_reagent_sections.V285_ADDITIONS),
                 (chen_reagent_catalysis, chen_reagent_catalysis.V286_ADDITIONS),
                 (chen_reagent_evidence, chen_reagent_evidence.V287_ADDITIONS),
                 (chen_reagent_diagrams, chen_reagent_diagrams.V288_ADDITIONS),
                 (chen_reagent_line, chen_reagent_line.V289_ADDITIONS),
                 (chen_reagent_tfda, chen_reagent_tfda.V290_ADDITIONS),
                 (chen_reagent_tfda_access, chen_reagent_tfda_access.V291_ADDITIONS),
                 (chen_reagent_applications, chen_reagent_applications.V292_ADDITIONS),
                 (chen_reagent_applications_access, chen_reagent_applications_access.V293_ADDITIONS),
                 (chen_fluoroform_video, chen_fluoroform_video.V294_ADDITIONS),
                 (chen_indazole_sodium, chen_indazole_sodium.V295_ADDITIONS),
                 (chen_applications_references, chen_applications_references.V296_ADDITIONS),
                 (chen_reagent_pages, chen_reagent_pages.V297_ADDITIONS),
                 (chen_reagent_mechanism, chen_reagent_mechanism.V298_ADDITIONS),
                 (f53_pages, f53_pages.V299_ADDITIONS),
                 (f53_access, f53_access.V300_ADDITIONS),
                 (f53_line, f53_line.V301_ADDITIONS),
                 (f53_routes, f53_routes.V302_ADDITIONS),
                 (f53_evidence, f53_evidence.V303_ADDITIONS),
                 (f53_reading, f53_reading.V304_ADDITIONS),
                 (a07_set_pages, a07_set_pages.V305_ADDITIONS),
                 (a07_set_reading, a07_set_reading.V306_ADDITIONS),
                 (a07_set_evidence, a07_set_evidence.V307_ADDITIONS),
                 (a07_set_links, a07_set_links.V308_ADDITIONS),
                 (a07_set_line, a07_set_line.V309_ADDITIONS),
                 (mobile_navigation, mobile_navigation.V310_ADDITIONS),
                 (chen_reagent_return, chen_reagent_return.V311_ADDITIONS),
                 (map_return, map_return.V312_ADDITIONS),
                 (a08_porphyrin_pages, a08_porphyrin_pages.V313_ADDITIONS),
                 (a08_porphyrin_evidence, a08_porphyrin_evidence.V314_ADDITIONS),
                 (a08_porphyrin_map, a08_porphyrin_map.V315_ADDITIONS),
                 (f53_set_chapter_links, f53_set_chapter_links.V316_ADDITIONS),
                 (a08_chapter_links, a08_chapter_links.V317_ADDITIONS),
                 (nanotube_triazole_citations, nanotube_triazole_citations.V318_ADDITIONS),
                 (nanotube_triazole_access, nanotube_triazole_access.V319_ADDITIONS),
                 (triazole_sources, triazole_sources.V320_ADDITIONS),
                 (home_major_views, home_major_views.V321_ADDITIONS),
                 (chen_mechanism_link, chen_mechanism_link.V322_ADDITIONS),
                 (hcfc_porphyrin_evidence, hcfc_porphyrin_evidence.V323_ADDITIONS),
                 (open_research_files, open_research_files.V324_ADDITIONS),
                 (achievement_evidence_links, achievement_evidence_links.V325_ADDITIONS),
                 (fluoroketone_chapters, fluoroketone_chapters.V326_ADDITIONS),
                 (fluoroketone_readings, fluoroketone_readings.V327_ADDITIONS),
                 (fluoroketone_evidence, fluoroketone_evidence.V328_ADDITIONS),
                 (fluoroketone_table, fluoroketone_table.V329_ADDITIONS),
                 (home_panorama, home_panorama.V330_ADDITIONS),
                 (home_panorama_v8, home_panorama_v8.V331_ADDITIONS),
                 (porphyrin_pyne1, porphyrin_pyne1.V332_ADDITIONS),
                 (porphyrin_years, porphyrin_years.V333_ADDITIONS),
                 (topic_diagram_years, topic_diagram_years.V334_ADDITIONS),
                 (home_diagram_years, home_diagram_years.V335_ADDITIONS),
                 (home_panorama_brief, home_panorama_brief.V336_ADDITIONS),
                 (home_panorama_palette, home_panorama_palette.V337_ADDITIONS),
                 (fluoromonomer_chapters, fluoromonomer_chapters.V338_ADDITIONS),
                 (home_panorama_hover, home_panorama_hover.V339_ADDITIONS),
                 (fluoromonomer_review, fluoromonomer_review.V340_ADDITIONS),
                 (fluoromonomer_access, fluoromonomer_access.V341_ADDITIONS),
                 (fluoromonomer_map, fluoromonomer_map.V342_ADDITIONS),
                 (pftb_chapters, pftb_chapters.V343_ADDITIONS),
                 (pftb_access, pftb_access.V344_ADDITIONS),
                 (pftb_review, pftb_review.V345_ADDITIONS),
                 (pftb_map, pftb_map.V346_ADDITIONS),
                 (home_panorama_v9, home_panorama_v9.V347_ADDITIONS),
                 (refrigerant_chapters, refrigerant_chapters.V348_ADDITIONS),
                 (refrigerant_access, refrigerant_access.V349_ADDITIONS),
                 (refrigerant_review, refrigerant_review.V350_ADDITIONS),
                 (refrigerant_map, refrigerant_map.V351_ADDITIONS),
                 (eight_line_review, eight_line_review.V352_ADDITIONS),
                 (eight_line_literature, eight_line_literature.V353_ADDITIONS),
                 (branch_schemes, branch_schemes.V354_ADDITIONS),
                 (story_center, story_center.V355_ADDITIONS),
                 (story_reading, story_reading.V356_ADDITIONS))
    latest = next((revision for revision, _ in reversed(revisions) if (root/revision.MANIFEST).is_file()), None)
    if latest is None and not (root/MANIFEST).is_file():
        return root, None
    identities = _v49_files(root)
    data = _manifest(root)
    path, digest = MANIFEST, MANIFEST_SHA256
    if latest is not None:
        for revision, additions in revisions:
            identities.update(_revised_files(data))
            identities.update({'site/'+row['path']: (row['sha256'], row['bytes'])
                               for row in data.get('added_site_entries', ())})
            identities.update(additions)
            path, digest = revision.MANIFEST, revision.MANIFEST_SHA256
            data = _manifest(root, path, digest, revision.HTML_PATHS, revision.CHANGED_FILES,
                             getattr(revision, 'ADDED_SITE_PATHS', ()))
            if revision is latest:
                break
    return _project(root, data, identities), (path, digest, data)


def projection_root(root: Path) -> Path:
    previous, layer = _previous(root)
    if layer is None:
        raise ValueError('No page revision to project')
    return previous


def _layers(root):
    """Unwind the active revisions, returning the v49 view and oldest-first manifests."""
    layers = []
    while True:
        root, layer = _previous(root)
        if layer is None:
            return root, layers[::-1]
        layers.append(layer)


def historical_root(root: Path) -> Path:
    previous, _ = _layers(root)
    return navigation.historical_root(previous)


def _updated(entries, data):
    revised = dict(entries)
    for row in data['reversible_text_files']:
        if not row['path'].startswith('site/'):
            continue
        route = row['path'].removeprefix('site/')
        old = entries[route]
        if (old['sha256'], old['bytes']) != (row['old_sha256'], row['old_bytes']):
            raise ValueError('Page entry differs from the preceding publication: '+route)
        revised[route] = {**old, 'sha256': row['new_sha256'], 'bytes': row['new_bytes'],
                          'presentation_id': data['presentation_id']}
    for row in data.get('added_site_entries', ()):
        if row['path'] in revised:
            raise ValueError('New website member already exists: '+row['path'])
        revised[row['path']] = {**row, 'presentation_id': data['presentation_id']}
    return revised


def apply(root, baseline, callback, *, verify_current=True, revision_chain=None, include_presentation=True):
    previous, layers = _layers(root)
    entries, report = navigation._entries(previous, baseline, callback, {
        'verify_current': verify_current, 'revision_chain': revision_chain,
        'include_presentation': include_presentation})
    if not include_presentation:
        return entries, report
    for path, digest, data in layers:
        entries = _updated(entries, data)
        report = _append_report(report, path, digest, data)
    return entries, report


def _append_report(report, path, digest, data):
    summary = {key: data[key] for key in ('presentation_id', 'publication_kind',
        'previous_presentation_commit', 'scientific_review_status', 'release_eligible',
        'scientific_data_unchanged', 'historical_achievement_independent_of_AI_review',
        'M0_resumed', 'Nemotron_training_resumed')}
    changed = data['changed_html_paths']
    summary.update(path=path, sha256=digest, changed_paths=changed,
                   added_paths=[row['path'] for row in data.get('added_site_entries', ())])
    if 'changed_document_paths' in data:
        summary['changed_document_paths'] = data['changed_document_paths']
    history = report['presentation']['presentation_chain']
    return {**report, 'changed_paths': sorted(set(report['changed_paths']) | set(changed)),
            'presentation': {**summary, 'presentation_chain': [*history, summary]}}


def publication_members(root, entries, prior_entries, prior_members):
    previous, layers = _layers(root)
    baseline = json.loads(_file(previous, 'provenance/website-baseline.json').read_bytes())
    old, _ = navigation._entries(previous, baseline, prior_entries, {
        'verify_current': True, 'revision_chain': None, 'include_presentation': True})
    revised = old
    for _, _, data in layers:
        revised = _updated(revised, data)
    if entries != revised:
        raise ValueError('Page revision entries differ in identity, role or membership')
    members = prior_members(previous, old)
    if (len(members) != len(PUBLICATION_PATHS) or {row['path'] for row in members} != set(PUBLICATION_PATHS)
            or any(row != old[row['path']] for row in members)):
        raise ValueError('Story source update must preserve the preceding publication allowlist')
    added = [row['path'] for _, _, data in layers for row in data.get('added_site_entries', ())]
    return [deepcopy(entries[path]) for path in [*(row['path'] for row in members), *added]]
