"""مولّد تلقائياً — مكتبة kgcl_rdflib لـ APL.

مكتبة kgcl_rdflib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kgcl_rdflib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KGCL_RDFLIB_FUNCS = {
    "كجكل_ردفليب_ابلي_جراف_ترانسفورمير_ابلي_باتش": "kgcl_rdflib.apply.graph_transformer.apply_patch",
    "كجكل_ردفليب_ابلي_جراف_ترانسفورمير_ابلي_كوماند": "kgcl_rdflib.apply.graph_transformer.apply_command",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_إنشاء_كلاس": "kgcl_rdflib.apply.kgcl_2_sparql.create_class",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_إنشاء_نود": "kgcl_rdflib.apply.kgcl_2_sparql.create_node",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_إنشاء_يكسيستينتيال_ريستريكتيون": "kgcl_rdflib.apply.kgcl_2_sparql.create_existential_restriction",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_احذف_حسب_لابيل": "kgcl_rdflib.apply.kgcl_2_sparql.delete_by_label",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_احذف_حسب_يد": "kgcl_rdflib.apply.kgcl_2_sparql.delete_by_id",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_احذف_كوري": "kgcl_rdflib.apply.kgcl_2_sparql.delete_curie",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_احذف_نود_فروم_سوبسيت": "kgcl_rdflib.apply.kgcl_2_sparql.remove_node_from_subset",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_احذف_يكسيستينتيال_ريستريكتيون": "kgcl_rdflib.apply.kgcl_2_sparql.delete_existential_restriction",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_بويلد_كوري_بريفيكس": "kgcl_rdflib.apply.kgcl_2_sparql.build_curie_prefix",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_تريبل_ديليتيون": "kgcl_rdflib.apply.kgcl_2_sparql.triple_deletion",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_تريبل_كريتيون": "kgcl_rdflib.apply.kgcl_2_sparql.triple_creation",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_تشانج_محمول": "kgcl_rdflib.apply.kgcl_2_sparql.change_predicate",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_جديد_سينونيم_فور_كوري": "kgcl_rdflib.apply.kgcl_2_sparql.new_synonym_for_curie",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_جديد_سينونيم_فور_لابيل": "kgcl_rdflib.apply.kgcl_2_sparql.new_synonym_for_label",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_جديد_سينونيم_فور_وري": "kgcl_rdflib.apply.kgcl_2_sparql.new_synonym_for_uri",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_جلب_بريفيكس": "kgcl_rdflib.apply.kgcl_2_sparql.get_prefix",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_جلب_ريبريسينتاتيون": "kgcl_rdflib.apply.kgcl_2_sparql.get_representation",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_جلب_سبارقل_بريفيكس_هيدير": "kgcl_rdflib.apply.kgcl_2_sparql.get_sparql_prefix_header",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_رينام": "kgcl_rdflib.apply.kgcl_2_sparql.rename",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_رينام_بريسيرف": "kgcl_rdflib.apply.kgcl_2_sparql.rename_preserve",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_كونفيرت": "kgcl_rdflib.apply.kgcl_2_sparql.convert",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_نود_انوتاتيون_تشانج": "kgcl_rdflib.apply.kgcl_2_sparql.node_annotation_change",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_نود_ديبينينج": "kgcl_rdflib.apply.kgcl_2_sparql.node_deepening",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_نود_شالوينج": "kgcl_rdflib.apply.kgcl_2_sparql.node_shallowing",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_نود_موف": "kgcl_rdflib.apply.kgcl_2_sparql.node_move",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_هل_لابيل": "kgcl_rdflib.apply.kgcl_2_sparql.is_label",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_هل_يد": "kgcl_rdflib.apply.kgcl_2_sparql.is_id",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_وبسوليت_حسب_لابيل": "kgcl_rdflib.apply.kgcl_2_sparql.obsolete_by_label",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_وبسوليت_حسب_يد": "kgcl_rdflib.apply.kgcl_2_sparql.obsolete_by_id",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_وبسوليت_كوري": "kgcl_rdflib.apply.kgcl_2_sparql.obsolete_curie",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_ونوبسوليت_حسب_لابيل": "kgcl_rdflib.apply.kgcl_2_sparql.unobsolete_by_label",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_ونوبسوليت_حسب_يد": "kgcl_rdflib.apply.kgcl_2_sparql.unobsolete_by_id",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_ونوبسوليت_كوري": "kgcl_rdflib.apply.kgcl_2_sparql.unobsolete_curie",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_يدج_انوتاتيون_ديليتيون": "kgcl_rdflib.apply.kgcl_2_sparql.edge_annotation_deletion",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_يدج_انوتاتيون_كريتيون": "kgcl_rdflib.apply.kgcl_2_sparql.edge_annotation_creation",
    "كجكل_ردفليب_ابلي_كجكل_2_سبارقل_يسكاب_ليتيرال": "kgcl_rdflib.apply.kgcl_2_sparql.escape_literal",
    "كجكل_ردفليب_ديف_بريتي_برينت_كجكل_جلب_لابيلس": "kgcl_rdflib.diff.pretty_print_kgcl.get_labels",
    "كجكل_ردفليب_ديف_بريتي_برينت_كجكل_ريندير_يدج_ديليتيون": "kgcl_rdflib.diff.pretty_print_kgcl.render_edge_deletion",
    "كجكل_ردفليب_ديف_بريتي_برينت_كجكل_ريندير_يدج_كريتيون": "kgcl_rdflib.diff.pretty_print_kgcl.render_edge_creation",
    "كجكل_ردفليب_ديف_بريتي_برينت_كجكل_ريندير_ينتيتي": "kgcl_rdflib.diff.pretty_print_kgcl.render_entity",
    "كجكل_ردفليب_ديف_بريتي_برينت_كجكل_ريندير_ينستانسيس": "kgcl_rdflib.diff.pretty_print_kgcl.render_instances",
    "كجكل_ردفليب_ديف_بريتي_برينت_كجكل_ريندير_ينستانك": "kgcl_rdflib.diff.pretty_print_kgcl.render_instance",
    "كجكل_ردفليب_ديف_بريتي_برينت_كجكل_كوري_ينتيتي": "kgcl_rdflib.diff.pretty_print_kgcl.curie_entity",
    "كجكل_ردفليب_ديف_بريتي_برينت_كجكل_يملك_لابيل": "kgcl_rdflib.diff.pretty_print_kgcl.has_label",
    "كجكل_ردفليب_ديف_تشانج_ديتيكتيون_جلب_نوع": "kgcl_rdflib.diff.change_detection.get_type",
    "كجكل_ردفليب_ديف_تشانج_ديتيكتيون_ديتيكت_انوتاتيون_تشانجيس": "kgcl_rdflib.diff.change_detection.detect_annotation_changes",
    "كجكل_ردفليب_ديف_تشانج_ديتيكتيون_ديتيكت_رينامينجس": "kgcl_rdflib.diff.change_detection.detect_renamings",
    "كجكل_ردفليب_ديف_تشانج_ديتيكتيون_ديتيكت_محمول_تشانجيس": "kgcl_rdflib.diff.change_detection.detect_predicate_changes",
    "كجكل_ردفليب_ديف_تشانج_ديتيكتيون_ديتيكت_نود_موفيس": "kgcl_rdflib.diff.change_detection.detect_node_moves",
    "كجكل_ردفليب_ديف_تشانج_ديتيكتيون_يد_جينيراتور": "kgcl_rdflib.diff.change_detection.id_generator",
    "كجكل_ردفليب_ديف_جراف_ديف_جلب_اديد_تريبل_انوتاتيونس": "kgcl_rdflib.diff.graph_diff.get_added_triple_annotations",
    "كجكل_ردفليب_ديف_جراف_ديف_جلب_اديد_ثين_تريبليس": "kgcl_rdflib.diff.graph_diff.get_added_thin_triples",
    "كجكل_ردفليب_ديف_جراف_ديف_جلب_اديد_سوبسومبتيونس": "kgcl_rdflib.diff.graph_diff.get_added_subsumptions",
    "كجكل_ردفليب_ديف_جراف_ديف_جلب_اديد_يكسيستينتيالس": "kgcl_rdflib.diff.graph_diff.get_added_existentials",
    "كجكل_ردفليب_ديف_جراف_ديف_جلب_ديليتيد_تريبل_انوتاتيونس": "kgcl_rdflib.diff.graph_diff.get_deleted_triple_annotations",
    "كجكل_ردفليب_ديف_جراف_ديف_جلب_ديليتيد_ثين_تريبليس": "kgcl_rdflib.diff.graph_diff.get_deleted_thin_triples",
    "كجكل_ردفليب_ديف_جراف_ديف_جلب_ديليتيد_سوبسومبتيونس": "kgcl_rdflib.diff.graph_diff.get_deleted_subsumptions",
    "كجكل_ردفليب_ديف_جراف_ديف_جلب_ديليتيد_يكسيستينتيالس": "kgcl_rdflib.diff.graph_diff.get_deleted_existentials",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_تريبل_انوتاتيون_تريبل_انوتاتيون_تشانج_سوماري": "kgcl_rdflib.diff.diff_2_kgcl_triple_annotation.TripleAnnotationChangeSummary",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_تريبل_انوتاتيون_تريبل_انوتاتيون_تشانج_سوماري_أضف_تريبل_انوتاتيون_اديتيون": "kgcl_rdflib.diff.diff_2_kgcl_triple_annotation.TripleAnnotationChangeSummary.add_triple_annotation_addition",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_تريبل_انوتاتيون_تريبل_انوتاتيون_تشانج_سوماري_أضف_تريبل_انوتاتيون_ديليتيون": "kgcl_rdflib.diff.diff_2_kgcl_triple_annotation.TripleAnnotationChangeSummary.add_triple_annotation_deletion",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_تريبل_انوتاتيون_تريبل_انوتاتيون_تشانج_سوماري_أضف_كوفيريد_تريبليس_انوتاتيون_اديتيونس": "kgcl_rdflib.diff.diff_2_kgcl_triple_annotation.TripleAnnotationChangeSummary.add_covered_triples_annotation_additions",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_تريبل_انوتاتيون_تريبل_انوتاتيون_تشانج_سوماري_أضف_كوفيريد_تريبليس_انوتاتيون_ديليتيونس": "kgcl_rdflib.diff.diff_2_kgcl_triple_annotation.TripleAnnotationChangeSummary.add_covered_triples_annotation_deletions",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_تريبل_انوتاتيون_تريبل_انوتاتيون_تشانج_سوماري_جلب_تريبل_انوتاتيون_اديتيونس": "kgcl_rdflib.diff.diff_2_kgcl_triple_annotation.TripleAnnotationChangeSummary.get_triple_annotation_additions",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_تريبل_انوتاتيون_تريبل_انوتاتيون_تشانج_سوماري_جلب_تريبل_انوتاتيون_ديليتيونس": "kgcl_rdflib.diff.diff_2_kgcl_triple_annotation.TripleAnnotationChangeSummary.get_triple_annotation_deletions",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_تريبل_انوتاتيون_تريبل_انوتاتيون_تشانج_سوماري_جلب_سوماري_ردف_تريبليس": "kgcl_rdflib.diff.diff_2_kgcl_triple_annotation.TripleAnnotationChangeSummary.get_summary_rdf_triples",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_تريبل_انوتاتيون_تريبل_انوتاتيون_تشانج_سوماري_جلب_سوماري_كجكل_كوماندس": "kgcl_rdflib.diff.diff_2_kgcl_triple_annotation.TripleAnnotationChangeSummary.get_summary_kgcl_commands",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_تريبل_انوتاتيون_تريبل_انوتاتيون_تشانج_سوماري_جلب_كوفيريد_تريبليس_انوتاتيون_اديتيونس": "kgcl_rdflib.diff.diff_2_kgcl_triple_annotation.TripleAnnotationChangeSummary.get_covered_triples_annotation_additions",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_تريبل_انوتاتيون_تريبل_انوتاتيون_تشانج_سوماري_جلب_كوفيريد_تريبليس_انوتاتيون_ديليتيونس": "kgcl_rdflib.diff.diff_2_kgcl_triple_annotation.TripleAnnotationChangeSummary.get_covered_triples_annotation_deletions",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_تريبل_انوتاتيون_تريبل_انوتاتيون_تشانج_سوماري_جلب_كوماندس": "kgcl_rdflib.diff.diff_2_kgcl_triple_annotation.TripleAnnotationChangeSummary.get_commands",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_تريبل_انوتاتيون_جلب_داتاتيب": "kgcl_rdflib.diff.diff_2_kgcl_triple_annotation.get_datatype",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_تريبل_انوتاتيون_جلب_لانجواج_تاج": "kgcl_rdflib.diff.diff_2_kgcl_triple_annotation.get_language_tag",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_تريبل_انوتاتيون_جلب_نوع": "kgcl_rdflib.diff.diff_2_kgcl_triple_annotation.get_type",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_تريبل_انوتاتيون_جينيرات_تريبل_انوتاتيون_اديتيونس": "kgcl_rdflib.diff.diff_2_kgcl_triple_annotation.generate_triple_annotation_additions",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_تريبل_انوتاتيون_جينيرات_تريبل_انوتاتيون_ديليتيونس": "kgcl_rdflib.diff.diff_2_kgcl_triple_annotation.generate_triple_annotation_deletions",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_تريبل_انوتاتيون_جينيرات_تريبل_انوتاتيون_كوماندس": "kgcl_rdflib.diff.diff_2_kgcl_triple_annotation.generate_triple_annotation_commands",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_تريبل_انوتاتيون_يد_جينيراتور": "kgcl_rdflib.diff.diff_2_kgcl_triple_annotation.id_generator",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_جلب_انوتاتيون_بروبيرتيس": "kgcl_rdflib.diff.diff_2_kgcl_single.get_annotation_properties",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_جلب_داتاتيب": "kgcl_rdflib.diff.diff_2_kgcl_single.get_datatype",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_جلب_لانجواج_تاج": "kgcl_rdflib.diff.diff_2_kgcl_single.get_language_tag",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_جلب_نوع": "kgcl_rdflib.diff.diff_2_kgcl_single.get_type",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_جينيرات_ثين_تريبل_كوماندس": "kgcl_rdflib.diff.diff_2_kgcl_single.generate_thin_triple_commands",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_جينيرات_سوبسومبتيون_ديليتيونس": "kgcl_rdflib.diff.diff_2_kgcl_single.generate_subsumption_deletions",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_جينيرات_سوبسومبتيون_كريتيونس": "kgcl_rdflib.diff.diff_2_kgcl_single.generate_subsumption_creations",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_جينيرات_سينونيم_ديليتيونس": "kgcl_rdflib.diff.diff_2_kgcl_single.generate_synonym_deletions",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_جينيرات_سينونيم_كريتيونس": "kgcl_rdflib.diff.diff_2_kgcl_single.generate_synonym_creations",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_جينيرات_كلاس_كريتيونس": "kgcl_rdflib.diff.diff_2_kgcl_single.generate_class_creations",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_انوتاتيون_تشانج": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_annotation_change",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_رينامينج": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_renaming",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_رينامينجس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_renamings",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_سوبسومبتيون_ديليتيون": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_subsumption_deletion",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_سوبسومبتيون_ديليتيونس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_subsumption_deletions",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_سوبسومبتيون_كريتيون": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_subsumption_creation",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_سوبسومبتيون_كريتيونس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_subsumption_creations",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_سينونيم_كريتيون": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_synonym_creation",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_كلاس_كريتيون": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_class_creation",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_كلاس_كريتيونس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_class_creations",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_كوفيريد_تريبليس_انوتاتيون_تشانجيس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_covered_triples_annotation_changes",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_كوفيريد_تريبليس_رينامينجس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_covered_triples_renamings",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_كوفيريد_تريبليس_سوبسومبتيون_ديليتيونس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_covered_triples_subsumption_deletions",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_كوفيريد_تريبليس_سوبسومبتيون_كريتيونس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_covered_triples_subsumption_creations",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_كوفيريد_تريبليس_سينونيم_كريتيونس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_covered_triples_synonym_creations",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_كوفيريد_تريبليس_كلاس_كريتيونس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_covered_triples_class_creations",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_كوفيريد_تريبليس_محمول_تشانجيس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_covered_triples_predicate_changes",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_كوفيريد_تريبليس_نود_موفيس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_covered_triples_node_moves",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_محمول_تشانج": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_predicate_change",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_نود_موف": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_node_move",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_نون_ديتيرمينيستيك_انوتاتيون_تشانجيس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_non_deterministic_annotation_changes",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_نون_ديتيرمينيستيك_رينامينجس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_non_deterministic_renamings",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_نون_ديتيرمينيستيك_محمول_تشانجيس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_non_deterministic_predicate_changes",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_نون_ديتيرمينيستيك_نود_موفيس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_non_deterministic_node_moves",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_يدج_ديليتيون": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_edge_deletion",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_يدج_ديليتيونس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_edge_deletions",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_يدج_كريتيون": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_edge_creation",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_أضف_يدج_كريتيونس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.add_edge_creations",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_انوتاتيون_تشانجيس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_annotation_changes",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_رينامينجس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_renamings",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_سوبسومبتيون_ديليتيونس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_subsumption_deletions",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_سوبسومبتيون_كريتيونس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_subsumption_creations",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_سوماري_ردف_تريبليس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_summary_rdf_triples",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_سوماري_كجكل_كوماندس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_summary_kgcl_commands",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_سينونيم_كريتيونس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_synonym_creations",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_كلاس_كريتيونس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_class_creations",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_كوفيريد_تريبليس_انوتاتيون_تشانجيس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_covered_triples_annotation_changes",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_كوفيريد_تريبليس_رينامينجس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_covered_triples_renamings",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_كوفيريد_تريبليس_سوبسومبتيون_ديليتيونس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_covered_triples_subsumption_deletions",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_كوفيريد_تريبليس_سوبسومبتيون_كريتيونس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_covered_triples_subsumption_creations",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_كوفيريد_تريبليس_سينونيم_كريتيونس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_covered_triples_synonym_creations",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_كوفيريد_تريبليس_كلاس_كريتيونس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_covered_triples_class_creations",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_كوفيريد_تريبليس_محمول_تشانجيس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_covered_triples_predicate_changes",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_كوفيريد_تريبليس_نود_موفيس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_covered_triples_node_moves",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_كوماندس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_commands",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_محمول_تشانجيس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_predicate_changes",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_نود_موفيس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_node_moves",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_نون_ديتيرمينيستيك_انوتاتيون_تشانجيس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_non_deterministic_annotation_changes",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_نون_ديتيرمينيستيك_رينامينجس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_non_deterministic_renamings",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_نون_ديتيرمينيستيك_محمول_تشانجيس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_non_deterministic_predicate_changes",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_سينجل_تريبل_تشانج_سوماري_جلب_نون_ديتيرمينيستيك_نود_موفيس": "kgcl_rdflib.diff.diff_2_kgcl_single.SingleTripleChangeSummary.get_non_deterministic_node_moves",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_سينجل_يد_جينيراتور": "kgcl_rdflib.diff.diff_2_kgcl_single.id_generator",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_يكسيستينتيال_جينيرات_اتوميك_يكسيستينتيال_كوماندس": "kgcl_rdflib.diff.diff_2_kgcl_existential.generate_atomic_existential_commands",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_يكسيستينتيال_جينيرات_يكسيستينتيال_اديتيونس": "kgcl_rdflib.diff.diff_2_kgcl_existential.generate_existential_additions",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_يكسيستينتيال_جينيرات_يكسيستينتيال_ديليتيونس": "kgcl_rdflib.diff.diff_2_kgcl_existential.generate_existential_deletions",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_يكسيستينتيال_يد_جينيراتور": "kgcl_rdflib.diff.diff_2_kgcl_existential.id_generator",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_يكسيستينتيال_يكسيستينتيال_تشانج_سوماري": "kgcl_rdflib.diff.diff_2_kgcl_existential.ExistentialChangeSummary",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_يكسيستينتيال_يكسيستينتيال_تشانج_سوماري_أضف_كوفيريد_تريبليس_يكسيستينتيال_اديتيونس": "kgcl_rdflib.diff.diff_2_kgcl_existential.ExistentialChangeSummary.add_covered_triples_existential_additions",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_يكسيستينتيال_يكسيستينتيال_تشانج_سوماري_أضف_كوفيريد_تريبليس_يكسيستينتيال_ديليتيونس": "kgcl_rdflib.diff.diff_2_kgcl_existential.ExistentialChangeSummary.add_covered_triples_existential_deletions",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_يكسيستينتيال_يكسيستينتيال_تشانج_سوماري_أضف_يكسيستينتيال_اديتيون": "kgcl_rdflib.diff.diff_2_kgcl_existential.ExistentialChangeSummary.add_existential_addition",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_يكسيستينتيال_يكسيستينتيال_تشانج_سوماري_أضف_يكسيستينتيال_ديليتيون": "kgcl_rdflib.diff.diff_2_kgcl_existential.ExistentialChangeSummary.add_existential_deletion",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_يكسيستينتيال_يكسيستينتيال_تشانج_سوماري_جلب_سوماري_ردف_تريبليس": "kgcl_rdflib.diff.diff_2_kgcl_existential.ExistentialChangeSummary.get_summary_rdf_triples",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_يكسيستينتيال_يكسيستينتيال_تشانج_سوماري_جلب_سوماري_كجكل_كوماندس": "kgcl_rdflib.diff.diff_2_kgcl_existential.ExistentialChangeSummary.get_summary_kgcl_commands",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_يكسيستينتيال_يكسيستينتيال_تشانج_سوماري_جلب_كوفيريد_تريبليس_يكسيستينتيال_اديتيونس": "kgcl_rdflib.diff.diff_2_kgcl_existential.ExistentialChangeSummary.get_covered_triples_existential_additions",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_يكسيستينتيال_يكسيستينتيال_تشانج_سوماري_جلب_كوفيريد_تريبليس_يكسيستينتيال_ديليتيونس": "kgcl_rdflib.diff.diff_2_kgcl_existential.ExistentialChangeSummary.get_covered_triples_existential_deletions",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_يكسيستينتيال_يكسيستينتيال_تشانج_سوماري_جلب_كوماندس": "kgcl_rdflib.diff.diff_2_kgcl_existential.ExistentialChangeSummary.get_commands",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_يكسيستينتيال_يكسيستينتيال_تشانج_سوماري_جلب_يكسيستينتيال_اديتيونس": "kgcl_rdflib.diff.diff_2_kgcl_existential.ExistentialChangeSummary.get_existential_additions",
    "كجكل_ردفليب_ديف_ديف_2_كجكل_يكسيستينتيال_يكسيستينتيال_تشانج_سوماري_جلب_يكسيستينتيال_ديليتيونس": "kgcl_rdflib.diff.diff_2_kgcl_existential.ExistentialChangeSummary.get_existential_deletions",
    "كجكل_ردفليب_ديف_ريندير_وبيراتيونس_ريندير": "kgcl_rdflib.diff.render_operations.render",
    "كجكل_ردفليب_ديف_ريندير_وبيراتيونس_ريندير_ينتيتي": "kgcl_rdflib.diff.render_operations.render_entity",
    "كجكل_ردفليب_ديف_سوماري_جينيراتيون_تس": "kgcl_rdflib.diff.summary_generation.ts",
    "كجكل_ردفليب_ديف_سوماري_جينيراتيون_ريندير_نون_ديتيرمينيستيك_ديف": "kgcl_rdflib.diff.summary_generation.render_non_deterministic_diff",
    "كجكل_ردفليب_ديف_سوماري_جينيراتيون_شغّل": "kgcl_rdflib.diff.summary_generation.run",
    "كجكل_ردفليب_ديف_ولستار_سوبلانجواج_تريبل_انوتاتيون": "kgcl_rdflib.diff.owlstar_sublanguage.TripleAnnotation",
    "كجكل_ردفليب_ديف_ولستار_سوبلانجواج_تريبل_انوتاتيون_أضف_تريبل": "kgcl_rdflib.diff.owlstar_sublanguage.TripleAnnotation.add_triple",
    "كجكل_ردفليب_ديف_ولستار_سوبلانجواج_تريبل_انوتاتيون_أضف_تريبليس": "kgcl_rdflib.diff.owlstar_sublanguage.TripleAnnotation.add_triples",
    "كجكل_ردفليب_ديف_ولستار_سوبلانجواج_جلب_اتوميك_سوبسومبتيونس": "kgcl_rdflib.diff.owlstar_sublanguage.get_atomic_subsumptions",
    "كجكل_ردفليب_ديف_ولستار_سوبلانجواج_جلب_اتوميك_يكسيستينتيالس": "kgcl_rdflib.diff.owlstar_sublanguage.get_atomic_existentials",
    "كجكل_ردفليب_ديف_ولستار_سوبلانجواج_جلب_بنوديس_2_اتوميك_يكسيستينتيالس": "kgcl_rdflib.diff.owlstar_sublanguage.get_bnodes_2_atomic_existentials",
    "كجكل_ردفليب_ديف_ولستار_سوبلانجواج_جلب_بنوديس_2_تريبل_انوتاتيونس": "kgcl_rdflib.diff.owlstar_sublanguage.get_bnodes_2_triple_annotations",
    "كجكل_ردفليب_ديف_ولستار_سوبلانجواج_جلب_تريبل_انوتاتيونس": "kgcl_rdflib.diff.owlstar_sublanguage.get_triple_annotations",
    "كجكل_ردفليب_ديف_ولستار_سوبلانجواج_جلب_ثين_تريبليس": "kgcl_rdflib.diff.owlstar_sublanguage.get_thin_triples",
    "كجكل_ردفليب_ديف_ولستار_سوبلانجواج_ريندير_اتوميك_يكسيستينتيال": "kgcl_rdflib.diff.owlstar_sublanguage.render_atomic_existential",
    "كجكل_ردفليب_ديف_ولستار_سوبلانجواج_ريندير_تريبل_انوتاتيون": "kgcl_rdflib.diff.owlstar_sublanguage.render_triple_annotation",
    "كجكل_ردفليب_ديف_ولستار_سوبلانجواج_يكسيستينتيال_ريستريكتيون": "kgcl_rdflib.diff.owlstar_sublanguage.ExistentialRestriction",
    "كجكل_ردفليب_ديف_ولستار_سوبلانجواج_يكسيستينتيال_ريستريكتيون_أضف_تريبل": "kgcl_rdflib.diff.owlstar_sublanguage.ExistentialRestriction.add_triple",
    "كجكل_ردفليب_ديف_ولستار_سوبلانجواج_يكسيستينتيال_ريستريكتيون_أضف_تريبليس": "kgcl_rdflib.diff.owlstar_sublanguage.ExistentialRestriction.add_triples",
    "كجكل_ردفليب_كجكل_ديف_اكتب_سوماريس": "kgcl_rdflib.kgcl_diff.write_summaries",
    "كجكل_ردفليب_كجكل_ديف_تس": "kgcl_rdflib.kgcl_diff.ts",
    "كجكل_ردفليب_كجكل_ديف_ديف": "kgcl_rdflib.kgcl_diff.diff",
    "كجكل_ردفليب_كجكل_ديف_ريندير_نون_ديتيرمينيستيك_ديف": "kgcl_rdflib.kgcl_diff.render_non_deterministic_diff",
}

KGCL_RDFLIB_CONSTS = {
}

IMPORT_MODULES = ['kgcl_rdflib', 'kgcl_rdflib.apply.graph_transformer', 'kgcl_rdflib.apply.kgcl_2_sparql', 'kgcl_rdflib.diff.change_detection', 'kgcl_rdflib.diff.diff_2_kgcl_existential', 'kgcl_rdflib.diff.diff_2_kgcl_single', 'kgcl_rdflib.diff.diff_2_kgcl_triple_annotation', 'kgcl_rdflib.diff.graph_diff', 'kgcl_rdflib.diff.owlstar_sublanguage', 'kgcl_rdflib.diff.pretty_print_kgcl', 'kgcl_rdflib.diff.render_operations', 'kgcl_rdflib.diff.summary_generation', 'kgcl_rdflib.kgcl_diff']
IMPORT_CHECK = r"(?<![\w.])(?:kgcl_rdflib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KGCL_RDFLIB_HELP = [
    "# kgcl_rdflib - مكتبة kgcl_rdflib للغة APL",
]

_KGCL_RDFLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kgcl_rdflib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KGCL_RDFLIB_CONSTS:
        return KGCL_RDFLIB_CONSTS[word]
    if word in KGCL_RDFLIB_FUNCS:
        return KGCL_RDFLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KGCL_RDFLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KGCL_RDFLIB_TOKEN.sub(_kgcl_rdflib_replace, text)
