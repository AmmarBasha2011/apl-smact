"""مولّد تلقائياً — مكتبة smact لـ APL.

مكتبة smact للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية smact، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SMACT_FUNCS = {
    "سماكت_ار_يق": "smact.are_eq",
    "سماكت_بروبيرتي_بريديكتيون_أساس_بريديكتور_أساس_بروبيرتي_بريديكتور": "smact.property_prediction.base_predictor.BasePropertyPredictor",
    "سماكت_بروبيرتي_بريديكتيون_أساس_بريديكتور_أساس_بروبيرتي_بريديكتور_بريديكت": "smact.property_prediction.base_predictor.BasePropertyPredictor.predict",
    "سماكت_بروبيرتي_بريديكتيون_أساس_بريديكتور_بريديكتيون_نتيجة": "smact.property_prediction.base_predictor.PredictionResult",
    "سماكت_بروبيرتي_بريديكتيون_أساس_بريديكتور_بريديكتيون_نتيجة_إلى_قاموس": "smact.property_prediction.base_predictor.PredictionResult.to_dict",
    "سماكت_بروبيرتي_بريديكتيون_روست_بريديكتور_روست_بروبيرتي_بريديكتور": "smact.property_prediction.roost.predictor.RoostPropertyPredictor",
    "سماكت_بروبيرتي_بريديكتيون_روست_بريديكتور_روست_بروبيرتي_بريديكتور_بريديكت": "smact.property_prediction.roost.predictor.RoostPropertyPredictor.predict",
    "سماكت_بروبيرتي_بريديكتيون_روست_بريديكتور_روست_بروبيرتي_بريديكتور_فروم_تشيكبوينت": "smact.property_prediction.roost.predictor.RoostPropertyPredictor.from_checkpoint",
    "سماكت_بروبيرتي_بريديكتيون_روست_ترين_ترين_روست_موديل": "smact.property_prediction.roost.train.train_roost_model",
    "سماكت_بروبيرتي_بريديكتيون_روست_ترين_مين": "smact.property_prediction.roost.train.main",
    "سماكت_بروبيرتي_بريديكتيون_ريجيستري_بارس_موديل_اسم": "smact.property_prediction.registry.parse_model_name",
    "سماكت_بروبيرتي_بريديكتيون_ريجيستري_جلب_افتراضي_موديل": "smact.property_prediction.registry.get_default_model",
    "سماكت_بروبيرتي_بريديكتيون_ريجيستري_جلب_افيلابل_موديلس": "smact.property_prediction.registry.get_available_models",
    "سماكت_بروبيرتي_بريديكتيون_ريجيستري_جلب_بروبيرتي_ديسكريبتيون": "smact.property_prediction.registry.get_property_description",
    "سماكت_بروبيرتي_بريديكتيون_ريجيستري_جلب_بروبيرتي_فيديليتيس": "smact.property_prediction.registry.get_property_fidelities",
    "سماكت_بروبيرتي_بريديكتيون_ريجيستري_جلب_بروبيرتي_ونيت": "smact.property_prediction.registry.get_property_unit",
    "سماكت_بروبيرتي_بريديكتيون_ريجيستري_جلب_سوبورتيد_بروبيرتيس": "smact.property_prediction.registry.get_supported_properties",
    "سماكت_بروبيرتي_بريديكتيون_ريجيستري_موديل_يكسيستس": "smact.property_prediction.registry.model_exists",
    "سماكت_بروبيرتي_بريديكتيون_سكريبتس_كونفيرت_تشيكبوينت_كونفيرت_تشيكبوينت": "smact.property_prediction.scripts.convert_checkpoint.convert_checkpoint",
    "سماكت_بروبيرتي_بريديكتيون_سكريبتس_كونفيرت_تشيكبوينت_مين": "smact.property_prediction.scripts.convert_checkpoint.main",
    "سماكت_بروبيرتي_بريديكتيون_كونفينينك_بريديكت_باند_جاب": "smact.property_prediction.convenience.predict_band_gap",
    "سماكت_بروبيرتي_بريديكتيون_يو_امسح_ذاكرة_مؤقتة": "smact.property_prediction.io.clear_cache",
    "سماكت_بروبيرتي_بريديكتيون_يو_جلب_ذاكرة_مؤقتة_حجم": "smact.property_prediction.io.get_cache_size",
    "سماكت_بروبيرتي_بريديكتيون_يو_حمّل_تشيكبوينت": "smact.property_prediction.io.load_checkpoint",
    "سماكت_بروبيرتي_بريديكتيون_يو_حمّل_موديل_فيليس": "smact.property_prediction.io.load_model_files",
    "سماكت_بروبيرتي_بريديكتيون_يو_ريموت_ملف": "smact.property_prediction.io.RemoteFile",
    "سماكت_بروبيرتي_بريديكتيون_يو_ساف_تشيكبوينت": "smact.property_prediction.io.save_checkpoint",
    "سماكت_بروبيرتي_بريديكتيون_يو_قائمة_مخزّن_موديلس": "smact.property_prediction.io.list_cached_models",
    "سماكت_بروبيرتيس_باند_جاب_هاريسون": "smact.properties.band_gap_Harrison",
    "سماكت_بروبيرتيس_فالينك_يليكترون_عدد": "smact.properties.valence_electron_count",
    "سماكت_بروبيرتيس_كومباوند_يليكترونيج": "smact.properties.compound_electroneg",
    "سماكت_بروبيرتيس_ينيج_موليكين": "smact.properties.eneg_mulliken",
    "سماكت_بويلدير_كوبيك_بيروفسكيت": "smact.builder.cubic_perovskite",
    "سماكت_بويلدير_ورتزيت": "smact.builder.wurtzite",
    "سماكت_بيانات_لودير_عشري_ور_لاشيء": "smact.data_loader.float_or_None",
    "سماكت_بيانات_لودير_لوكوب_يليمينت_بيانات": "smact.data_loader.lookup_element_data",
    "سماكت_بيانات_لودير_لوكوب_يليمينت_س_2015_بيانات": "smact.data_loader.lookup_element_sse2015_data",
    "سماكت_بيانات_لودير_لوكوب_يليمينت_س_باولينج_بيانات": "smact.data_loader.lookup_element_sse_pauling_data",
    "سماكت_بيانات_لودير_لوكوب_يليمينت_س_بيانات": "smact.data_loader.lookup_element_sse_data",
    "سماكت_بيانات_لودير_لوكوب_يليمينت_شانون_راديوس_بيانات": "smact.data_loader.lookup_element_shannon_radius_data",
    "سماكت_بيانات_لودير_لوكوب_يليمينت_شانون_راديوس_بيانات_يكستينديد_ML": "smact.data_loader.lookup_element_shannon_radius_data_extendedML",
    "سماكت_بيانات_لودير_لوكوب_يليمينت_فالينك_بيانات": "smact.data_loader.lookup_element_valence_data",
    "سماكت_بيانات_لودير_لوكوب_يليمينت_ماجبي_بيانات": "smact.data_loader.lookup_element_magpie_data",
    "سماكت_بيانات_لودير_لوكوب_يليمينت_هيس": "smact.data_loader.lookup_element_hhis",
    "سماكت_بيانات_لودير_لوكوب_يليمينت_وكسيداتيون_ستاتيس": "smact.data_loader.lookup_element_oxidation_states",
    "سماكت_بيانات_لودير_لوكوب_يليمينت_وكسيداتيون_ستاتيس_سب": "smact.data_loader.lookup_element_oxidation_states_sp",
    "سماكت_بيانات_لودير_لوكوب_يليمينت_وكسيداتيون_ستاتيس_كوستوم": "smact.data_loader.lookup_element_oxidation_states_custom",
    "سماكت_بيانات_لودير_لوكوب_يليمينت_وكسيداتيون_ستاتيس_ويكي": "smact.data_loader.lookup_element_oxidation_states_wiki",
    "سماكت_بيانات_لودير_لوكوب_يليمينت_وكسيداتيون_ستاتيس_يكسد": "smact.data_loader.lookup_element_oxidation_states_icsd",
    "سماكت_بيانات_لودير_لوكوب_يليمينت_وكسيداتيون_ستاتيس_يكسد_24": "smact.data_loader.lookup_element_oxidation_states_icsd24",
    "سماكت_بينتشماركينج_بيماتجين_بينتشمارك_بروبابيليتي_بينتشماركير": "smact.benchmarking.pymatgen_benchmark.ProbabilityBenchmarker",
    "سماكت_بينتشماركينج_بيماتجين_بينتشمارك_بروبابيليتي_بينتشماركير_شغّل_تيستس": "smact.benchmarking.pymatgen_benchmark.ProbabilityBenchmarker.run_tests",
    "سماكت_بينتشماركينج_بيماتجين_بينتشمارك_بروبابيليتي_تيست_شغّل": "smact.benchmarking.pymatgen_benchmark.probability_test_run",
    "سماكت_بينتشماركينج_سماكت_بينتشمارك_موتاتور_بينتشماركير": "smact.benchmarking.smact_benchmark.MutatorBenchmarker",
    "سماكت_بينتشماركينج_سماكت_بينتشمارك_موتاتور_بينتشماركير_شغّل_تيستس": "smact.benchmarking.smact_benchmark.MutatorBenchmarker.run_tests",
    "سماكت_بينتشماركينج_سماكت_بينتشمارك_موتاتور_تيست_شغّل": "smact.benchmarking.smact_benchmark.mutator_test_run",
    "سماكت_بينتشماركينج_وتيليتيس_تيميت": "smact.benchmarking.utilities.timeit",
    "سماكت_دوبانت_بريديكتيون_دوبير_دوبير": "smact.dopant_prediction.doper.Doper",
    "سماكت_دوبانت_بريديكتيون_دوبير_دوبير_بلوت_دوبانتس": "smact.dopant_prediction.doper.Doper.plot_dopants",
    "سماكت_دوبانت_بريديكتيون_دوبير_دوبير_جلب_دوبانتس": "smact.dopant_prediction.doper.Doper.get_dopants",
    "سماكت_ديستورتير_بويلد_سوب_لاتيك": "smact.distorter.build_sub_lattice",
    "سماكت_ديستورتير_جلب_سج": "smact.distorter.get_sg",
    "سماكت_ديستورتير_جلب_ينيكويفالينت_سيتيس": "smact.distorter.get_inequivalent_sites",
    "سماكت_ديستورتير_ماك_سوبستيتوتيون": "smact.distorter.make_substitution",
    "سماكت_سبيسيس": "smact.Species",
    "سماكت_ستروكتور_بريديكتيون_بروبابيليتي_موديلس_راديوس_موديل": "smact.structure_prediction.probability_models.RadiusModel",
    "سماكت_ستروكتور_بريديكتيون_بروبابيليتي_موديلس_راديوس_موديل_سوب_بروب": "smact.structure_prediction.probability_models.RadiusModel.sub_prob",
    "سماكت_ستروكتور_بريديكتيون_بروبابيليتي_موديلس_سوبستيتوتيون_موديل": "smact.structure_prediction.probability_models.SubstitutionModel",
    "سماكت_ستروكتور_بريديكتيون_بروبابيليتي_موديلس_سوبستيتوتيون_موديل_جين_لامبدا": "smact.structure_prediction.probability_models.SubstitutionModel.gen_lambda",
    "سماكت_ستروكتور_بريديكتيون_بروبابيليتي_موديلس_سوبستيتوتيون_موديل_سوب_بروب": "smact.structure_prediction.probability_models.SubstitutionModel.sub_prob",
    "سماكت_ستروكتور_بريديكتيون_بريديكتيون_ستروكتور_بريديكتور": "smact.structure_prediction.prediction.StructurePredictor",
    "سماكت_ستروكتور_بريديكتيون_بريديكتيون_ستروكتور_بريديكتور_بريديكت_ستروكتس": "smact.structure_prediction.prediction.StructurePredictor.predict_structs",
    "سماكت_ستروكتور_بريديكتيون_بريديكتيون_ستروكتور_بريديكتور_ناري_بريديكت_ستروكتس": "smact.structure_prediction.prediction.StructurePredictor.nary_predict_structs",
    "سماكت_ستروكتور_بريديكتيون_داتاباس_بارس_مبريست": "smact.structure_prediction.database.parse_mprest",
    "سماكت_ستروكتور_بريديكتيون_داتاباس_ستروكتور_DB": "smact.structure_prediction.database.StructureDB",
    "سماكت_ستروكتور_بريديكتيون_داتاباس_ستروكتور_DB_أضف_تابل": "smact.structure_prediction.database.StructureDB.add_table",
    "سماكت_ستروكتور_بريديكتيون_داتاباس_ستروكتور_DB_أضف_ستروكت": "smact.structure_prediction.database.StructureDB.add_struct",
    "سماكت_ستروكتور_بريديكتيون_داتاباس_ستروكتور_DB_أضف_ستروكتس": "smact.structure_prediction.database.StructureDB.add_structs",
    "سماكت_ستروكتور_بريديكتيون_داتاباس_ستروكتور_DB_أضف_مب_يكسد": "smact.structure_prediction.database.StructureDB.add_mp_icsd",
    "سماكت_ستروكتور_بريديكتيون_داتاباس_ستروكتور_DB_جلب_ستروكتس": "smact.structure_prediction.database.StructureDB.get_structs",
    "سماكت_ستروكتور_بريديكتيون_داتاباس_ستروكتور_DB_جلب_ويث_سبيسيس": "smact.structure_prediction.database.StructureDB.get_with_species",
    "سماكت_ستروكتور_بريديكتيون_ستروكتور_سماكت_ستروكتور": "smact.structure_prediction.structure.SmactStructure",
    "سماكت_ستروكتور_بريديكتيون_ستروكتور_سماكت_ستروكتور_اس_بوسكار": "smact.structure_prediction.structure.SmactStructure.as_poscar",
    "سماكت_ستروكتور_بريديكتيون_ستروكتور_سماكت_ستروكتور_اس_بي_ستروكت": "smact.structure_prediction.structure.SmactStructure.as_py_struct",
    "سماكت_ستروكتور_بريديكتيون_ستروكتور_سماكت_ستروكتور_جلب_سبيك_سترس": "smact.structure_prediction.structure.SmactStructure.get_spec_strs",
    "سماكت_ستروكتور_بريديكتيون_ستروكتور_سماكت_ستروكتور_ريدوسيد_فورمولا": "smact.structure_prediction.structure.SmactStructure.reduced_formula",
    "سماكت_ستروكتور_بريديكتيون_ستروكتور_سماكت_ستروكتور_فروم_بوسكار": "smact.structure_prediction.structure.SmactStructure.from_poscar",
    "سماكت_ستروكتور_بريديكتيون_ستروكتور_سماكت_ستروكتور_فروم_بي_ستروكت": "smact.structure_prediction.structure.SmactStructure.from_py_struct",
    "سماكت_ستروكتور_بريديكتيون_ستروكتور_سماكت_ستروكتور_فروم_مب": "smact.structure_prediction.structure.SmactStructure.from_mp",
    "سماكت_ستروكتور_بريديكتيون_ستروكتور_سماكت_ستروكتور_فروم_ملف": "smact.structure_prediction.structure.SmactStructure.from_file",
    "سماكت_ستروكتور_بريديكتيون_ستروكتور_سماكت_ستروكتور_كومبوسيتيون": "smact.structure_prediction.structure.SmactStructure.composition",
    "سماكت_ستروكتور_بريديكتيون_ستروكتور_سماكت_ستروكتور_يملك_سبيسيس": "smact.structure_prediction.structure.SmactStructure.has_species",
    "سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور": "smact.structure_prediction.mutation.CationMutator",
    "سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_جلب_لامبدا": "smact.structure_prediction.mutation.CationMutator.get_lambda",
    "سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_جلب_لامبداس": "smact.structure_prediction.mutation.CationMutator.get_lambdas",
    "سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_زوج_كور": "smact.structure_prediction.mutation.CationMutator.pair_corr",
    "سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_سام_سبيك_بروبس": "smact.structure_prediction.mutation.CationMutator.same_spec_probs",
    "سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_سام_سبيك_كوند_بروبس": "smact.structure_prediction.mutation.CationMutator.same_spec_cond_probs",
    "سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_سوب_بروب": "smact.structure_prediction.mutation.CationMutator.sub_prob",
    "سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_سوب_بروبس": "smact.structure_prediction.mutation.CationMutator.sub_probs",
    "سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_فروم_جسون": "smact.structure_prediction.mutation.CationMutator.from_json",
    "سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_كومبليت_زوج_كورس": "smact.structure_prediction.mutation.CationMutator.complete_pair_corrs",
    "سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_كومبليت_سوب_بروبس": "smact.structure_prediction.mutation.CationMutator.complete_sub_probs",
    "سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_كومبليت_كوند_بروبس": "smact.structure_prediction.mutation.CationMutator.complete_cond_probs",
    "سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_كوند_سوب_بروب": "smact.structure_prediction.mutation.CationMutator.cond_sub_prob",
    "سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_كوند_سوب_بروبس": "smact.structure_prediction.mutation.CationMutator.cond_sub_probs",
    "سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_وناري_سوبستيتوت": "smact.structure_prediction.mutation.CationMutator.unary_substitute",
    "سماكت_سكرينينج_ICSD_24_صفّي_إعداد": "smact.screening.ICSD24FilterConfig",
    "سماكت_سكرينينج_باولينج_تيست": "smact.screening.pauling_test",
    "سماكت_سكرينينج_سماكت_صفّي": "smact.screening.smact_filter",
    "سماكت_سكرينينج_سماكت_صفّي_اوتبوتس": "smact.screening.SmactFilterOutputs",
    "سماكت_سكرينينج_سماكت_فاليديتي": "smact.screening.smact_validity",
    "سماكت_سكرينينج_مل_ريب_جينيراتور": "smact.screening.ml_rep_generator",
    "سماكت_سكرينينج_ينيج_ستاتيس_تيست": "smact.screening.eneg_states_test",
    "سماكت_سكرينينج_ينيج_ستاتيس_تيست_ثريشولد": "smact.screening.eneg_states_test_threshold",
    "سماكت_لاتيسيس_ار_سام": "smact.lattices_are_same",
    "سماكت_لاتيك_باراميتيرس_ب_10": "smact.lattice_parameters.b10",
    "سماكت_لاتيك_باراميتيرس_ب_2": "smact.lattice_parameters.b2",
    "سماكت_لاتيك_باراميتيرس_بك": "smact.lattice_parameters.bcc",
    "سماكت_لاتيك_باراميتيرس_بكت": "smact.lattice_parameters.bct",
    "سماكت_لاتيك_باراميتيرس_دياموند": "smact.lattice_parameters.diamond",
    "سماكت_لاتيك_باراميتيرس_روكسالت": "smact.lattice_parameters.rocksalt",
    "سماكت_لاتيك_باراميتيرس_زينكبليند": "smact.lattice_parameters.zincblende",
    "سماكت_لاتيك_باراميتيرس_ستوفيد_ورتزيت": "smact.lattice_parameters.stuffed_wurtzite",
    "سماكت_لاتيك_باراميتيرس_فك": "smact.lattice_parameters.fcc",
    "سماكت_لاتيك_باراميتيرس_كوبيك_بيروفسكيت": "smact.lattice_parameters.cubic_perovskite",
    "سماكت_لاتيك_باراميتيرس_هكب": "smact.lattice_parameters.hcp",
    "سماكت_لاتيك_باراميتيرس_ورتزيت": "smact.lattice_parameters.wurtzite",
    "سماكت_لاتيك_سيت": "smact.lattice.Site",
    "سماكت_لاتيك_لاتيك": "smact.lattice.Lattice",
    "سماكت_ميتاليسيتي_جلب_باولينج_تيست_ميسماتش": "smact.metallicity.get_pauling_test_mismatch",
    "سماكت_ميتاليسيتي_جلب_د_بلوك_يليمينت_فراكتيون": "smact.metallicity.get_d_block_element_fraction",
    "سماكت_ميتاليسيتي_جلب_مميز_ميتال_عدد": "smact.metallicity.get_distinct_metal_count",
    "سماكت_ميتاليسيتي_جلب_ميتال_فراكتيون": "smact.metallicity.get_metal_fraction",
    "سماكت_ميتاليسيتي_جلب_يليمينت_فراكتيون": "smact.metallicity.get_element_fraction",
    "سماكت_ميتاليسيتي_ميتاليسيتي_سكور": "smact.metallicity.metallicity_score",
    "سماكت_نيوترال_راتيوس": "smact.neutral_ratios",
    "سماكت_نيوترال_راتيوس_تكرار": "smact.neutral_ratios_iter",
    "سماكت_وتيلس_سبيسيس_بارس_سبيك": "smact.utils.species.parse_spec",
    "سماكت_وتيلس_سبيسيس_جلب_سيجن": "smact.utils.species.get_sign",
    "سماكت_وتيلس_سبيسيس_ونبارس_سبيك": "smact.utils.species.unparse_spec",
    "سماكت_وتيلس_كريستال_سباك_بلوت_يمبيدينج_بلوت_ريدوسيرس_يمبيدينجس": "smact.utils.crystal_space.plot_embedding.plot_reducers_embeddings",
    "سماكت_وتيلس_كريستال_سباك_بلوت_يمبيدينج_حدّث_لياوت": "smact.utils.crystal_space.plot_embedding.update_layout",
    "سماكت_وتيلس_كريستال_سباك_جينيرات_كومبوسيتيون_ويث_سماكت_جينيرات_كومبوسيتيون_ويث_سماكت": "smact.utils.crystal_space.generate_composition_with_smact.generate_composition_with_smact",
    "سماكت_وتيلس_كريستال_سباك_جينيرات_كومبوسيتيون_ويث_سماكت_جينيرات_كومبوسيتيون_ويث_سماكت_كوستوم": "smact.utils.crystal_space.generate_composition_with_smact.generate_composition_with_smact_custom",
    "سماكت_وتيلس_كريستال_سباك_جينيرات_كومبوسيتيون_ويث_سماكت_كونفيرت_فورمولا": "smact.utils.crystal_space.generate_composition_with_smact.convert_formula",
    "سماكت_وتيلس_كومبوسيتيون_بارس_فورمولا": "smact.utils.composition.parse_formula",
    "سماكت_وتيلس_كومبوسيتيون_فورمولا_ماكير": "smact.utils.composition.formula_maker",
    "سماكت_وتيلس_كومبوسيتيون_كومب_ماكير": "smact.utils.composition.comp_maker",
    "سماكت_وتيلس_كومبوسيتيون_كومبوسيتيون_قاموس_ماكير": "smact.utils.composition.composition_dict_maker",
    "سماكت_وتيلس_وكسيداتيون_ICSD_24_وكس_ستاتيس_صفّي": "smact.utils.oxidation.ICSD24OxStatesFilter",
    "سماكت_وتيلس_وكسيداتيون_ICSD_24_وكس_ستاتيس_صفّي_اكتب": "smact.utils.oxidation.ICSD24OxStatesFilter.write",
    "سماكت_وتيلس_وكسيداتيون_ICSD_24_وكس_ستاتيس_صفّي_جلب_سبيسيس_قائمة": "smact.utils.oxidation.ICSD24OxStatesFilter.get_species_list",
    "سماكت_وتيلس_وكسيداتيون_ICSD_24_وكس_ستاتيس_صفّي_جلب_سبيسيس_وكورينسيس_دف": "smact.utils.oxidation.ICSD24OxStatesFilter.get_species_occurrences_df",
    "سماكت_وتيلس_وكسيداتيون_ICSD_24_وكس_ستاتيس_صفّي_صفّي": "smact.utils.oxidation.ICSD24OxStatesFilter.filter",
    "سماكت_ورديريد_يليمينتس": "smact.ordered_elements",
    "سماكت_وكسيداتيون_ستاتيس_وكسيداتيون_حالة_بروبابيليتي_فيندير": "smact.oxidation_states.OxidationStateProbabilityFinder",
    "سماكت_وكسيداتيون_ستاتيس_وكسيداتيون_حالة_بروبابيليتي_فيندير_جلب_ينكلوديد_سبيسيس": "smact.oxidation_states.OxidationStateProbabilityFinder.get_included_species",
    "سماكت_وكسيداتيون_ستاتيس_وكسيداتيون_حالة_بروبابيليتي_فيندير_زوج_بروبابيليتي": "smact.oxidation_states.OxidationStateProbabilityFinder.pair_probability",
    "سماكت_وكسيداتيون_ستاتيس_وكسيداتيون_حالة_بروبابيليتي_فيندير_كومباوند_بروبابيليتي": "smact.oxidation_states.OxidationStateProbabilityFinder.compound_probability",
    "سماكت_يليمينت": "smact.Element",
    "سماكت_يليمينت_ديكتيوناري": "smact.element_dictionary",
    "سماكت_يو_يليمينتيمبيدينجس_الويد_سبيسيس_يمبيدينجس": "smact.io.elementembeddings.AllowedSpeciesEmbeddings",
    "سماكت_يو_يليمينتيمبيدينجس_الويد_يليمينت_يمبيدينجس": "smact.io.elementembeddings.AllowedElementEmbeddings",
    "سماكت_يو_يليمينتيمبيدينجس_بولينج_إحصاءات": "smact.io.elementembeddings.PoolingStats",
    "سماكت_يو_يليمينتيمبيدينجس_سبيسيس_كومبوسيتيون_فيتوريسير": "smact.io.elementembeddings.species_composition_featuriser",
    "سماكت_يو_يليمينتيمبيدينجس_كومبوسيتيون_فيتوريسير": "smact.io.elementembeddings.composition_featuriser",
}

SMACT_CONSTS = {
    "سماكت_TYPE_تشيكينج": "smact.TYPE_CHECKING",
    "سماكت_بروبيرتي_بريديكتيون_TYPE_تشيكينج": "smact.property_prediction.TYPE_CHECKING",
    "سماكت_بروبيرتي_بريديكتيون_إعداد_بريترينيد_موديلس_BASE_URL": "smact.property_prediction.config.PRETRAINED_MODELS_BASE_URL",
    "سماكت_بروبيرتي_بريديكتيون_روست_TYPE_تشيكينج": "smact.property_prediction.roost.TYPE_CHECKING",
    "سماكت_بروبيرتي_بريديكتيون_ريجيستري_بريترينيد_موديلس_BASE_URL": "smact.property_prediction.registry.PRETRAINED_MODELS_BASE_URL",
    "سماكت_بروبيرتي_بريديكتيون_يو_بريترينيد_موديلس_BASE_URL": "smact.property_prediction.io.PRETRAINED_MODELS_BASE_URL",
    "سماكت_بويلدير_TYPE_تشيكينج": "smact.builder.TYPE_CHECKING",
    "سماكت_بيانات_لودير_TYPE_تشيكينج": "smact.data_loader.TYPE_CHECKING",
    "سماكت_بينتشماركينج_وتيليتيس_DELIM_طول": "smact.benchmarking.utilities.DELIM_LENGTH",
    "سماكت_دوبانت_بريديكتيون_دوبير_سبيسيس_م3جنيت_مب2023_EFORM_كوسين_PATH": "smact.dopant_prediction.doper.SPECIES_M3GNET_MP2023_EFORM_COSINE_PATH",
    "سماكت_دوبانت_بريديكتيون_دوبير_سبيسيس_م3جنيت_مب2023_GAP_كوسين_PATH": "smact.dopant_prediction.doper.SPECIES_M3GNET_MP2023_GAP_COSINE_PATH",
    "سماكت_دوبانت_بريديكتيون_دوبير_سكيبسبيسيس_كوسين_SIM_PATH": "smact.dopant_prediction.doper.SKIPSPECIES_COSINE_SIM_PATH",
    "سماكت_دوبانت_بريديكتيون_دوبير_سكيبسبيسيس_كوسين_SIM_PATH_2": "smact.dopant_prediction.doper.SKIPSSPECIES_COSINE_SIM_PATH",
    "سماكت_ديستورتير_TYPE_تشيكينج": "smact.distorter.TYPE_CHECKING",
    "سماكت_ستروكتور_بريديكتيون_بريديكتيون_TYPE_تشيكينج": "smact.structure_prediction.prediction.TYPE_CHECKING",
    "سماكت_ستروكتور_بريديكتيون_داتاباس_HAS_MP_API": "smact.structure_prediction.database.HAS_MP_API",
    "سماكت_ستروكتور_بريديكتيون_داتاباس_TYPE_تشيكينج": "smact.structure_prediction.database.TYPE_CHECKING",
    "سماكت_ستروكتور_بريديكتيون_ستروكتور_HAS_MP_API": "smact.structure_prediction.structure.HAS_MP_API",
    "سماكت_ستروكتور_بريديكتيون_ستروكتور_HAS_ليجاسي_مبريستير": "smact.structure_prediction.structure.HAS_LEGACY_MPRESTER",
    "سماكت_ستروكتور_بريديكتيون_ستروكتور_TYPE_تشيكينج": "smact.structure_prediction.structure.TYPE_CHECKING",
    "سماكت_ستروكتور_بريديكتيون_موتاتيون_TYPE_تشيكينج": "smact.structure_prediction.mutation.TYPE_CHECKING",
    "سماكت_سكرينينج_TYPE_تشيكينج": "smact.screening.TYPE_CHECKING",
    "سماكت_ميتاليسيتي_TYPE_تشيكينج": "smact.metallicity.TYPE_CHECKING",
    "سماكت_وتيلس_كريستال_سباك_بلوت_يمبيدينج_TYPE_تشيكينج": "smact.utils.crystal_space.plot_embedding.TYPE_CHECKING",
    "سماكت_وتيلس_كريستال_سباك_جينيرات_كومبوسيتيون_ويث_سماكت_TYPE_تشيكينج": "smact.utils.crystal_space.generate_composition_with_smact.TYPE_CHECKING",
    "سماكت_يو_يليمينتيمبيدينجس_TYPE_تشيكينج": "smact.io.elementembeddings.TYPE_CHECKING",
}

IMPORT_MODULES = ['smact', 'smact.benchmarking.pymatgen_benchmark', 'smact.benchmarking.smact_benchmark', 'smact.benchmarking.utilities', 'smact.builder', 'smact.data_loader', 'smact.distorter', 'smact.dopant_prediction.doper', 'smact.io.elementembeddings', 'smact.lattice', 'smact.lattice_parameters', 'smact.metallicity', 'smact.oxidation_states', 'smact.properties', 'smact.property_prediction', 'smact.property_prediction.base_predictor', 'smact.property_prediction.config', 'smact.property_prediction.convenience', 'smact.property_prediction.io', 'smact.property_prediction.registry', 'smact.property_prediction.roost', 'smact.property_prediction.roost.predictor', 'smact.property_prediction.roost.train', 'smact.property_prediction.scripts.convert_checkpoint', 'smact.screening', 'smact.structure_prediction.database', 'smact.structure_prediction.mutation', 'smact.structure_prediction.prediction', 'smact.structure_prediction.probability_models', 'smact.structure_prediction.structure', 'smact.utils.composition', 'smact.utils.crystal_space.generate_composition_with_smact', 'smact.utils.crystal_space.plot_embedding', 'smact.utils.oxidation', 'smact.utils.species']
IMPORT_CHECK = r"(?<![\w.])(?:smact)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SMACT_HELP = [
    "# smact - مكتبة smact للغة APL",
]

_SMACT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _smact_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SMACT_CONSTS:
        return SMACT_CONSTS[word]
    if word in SMACT_FUNCS:
        return SMACT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SMACT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SMACT_TOKEN.sub(_smact_replace, text)
