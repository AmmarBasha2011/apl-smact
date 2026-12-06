# مكتبة smact للغة APL

مكتبة smact للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `smact`.

## التثبيت

```
عمار مكتبة تحميل smact
```

أو من داخل مشروعك:

```apl
استورد smact
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `smact`، فلازم تكون متسطبة:

```
pip install SMACT
```

## الكلمات اللي بتضيفها

**193 عنصراً عربياً** (الدوال: 167، الثوابت: 26).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سماكت_ار_يق` | `smact.are_eq` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_أساس_بريديكتور_أساس_بروبيرتي_بريديكتور` | `smact.property_prediction.base_predictor.BasePropertyPredictor` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_أساس_بريديكتور_أساس_بروبيرتي_بريديكتور_بريديكت` | `smact.property_prediction.base_predictor.BasePropertyPredictor.predict` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_أساس_بريديكتور_بريديكتيون_نتيجة` | `smact.property_prediction.base_predictor.PredictionResult` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_أساس_بريديكتور_بريديكتيون_نتيجة_إلى_قاموس` | `smact.property_prediction.base_predictor.PredictionResult.to_dict` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_روست_بريديكتور_روست_بروبيرتي_بريديكتور` | `smact.property_prediction.roost.predictor.RoostPropertyPredictor` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_روست_بريديكتور_روست_بروبيرتي_بريديكتور_بريديكت` | `smact.property_prediction.roost.predictor.RoostPropertyPredictor.predict` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_روست_بريديكتور_روست_بروبيرتي_بريديكتور_فروم_تشيكبوينت` | `smact.property_prediction.roost.predictor.RoostPropertyPredictor.from_checkpoint` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_روست_ترين_ترين_روست_موديل` | `smact.property_prediction.roost.train.train_roost_model` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_روست_ترين_مين` | `smact.property_prediction.roost.train.main` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_ريجيستري_بارس_موديل_اسم` | `smact.property_prediction.registry.parse_model_name` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_ريجيستري_جلب_افتراضي_موديل` | `smact.property_prediction.registry.get_default_model` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_ريجيستري_جلب_افيلابل_موديلس` | `smact.property_prediction.registry.get_available_models` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_ريجيستري_جلب_بروبيرتي_ديسكريبتيون` | `smact.property_prediction.registry.get_property_description` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_ريجيستري_جلب_بروبيرتي_فيديليتيس` | `smact.property_prediction.registry.get_property_fidelities` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_ريجيستري_جلب_بروبيرتي_ونيت` | `smact.property_prediction.registry.get_property_unit` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_ريجيستري_جلب_سوبورتيد_بروبيرتيس` | `smact.property_prediction.registry.get_supported_properties` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_ريجيستري_موديل_يكسيستس` | `smact.property_prediction.registry.model_exists` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_سكريبتس_كونفيرت_تشيكبوينت_كونفيرت_تشيكبوينت` | `smact.property_prediction.scripts.convert_checkpoint.convert_checkpoint` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_سكريبتس_كونفيرت_تشيكبوينت_مين` | `smact.property_prediction.scripts.convert_checkpoint.main` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_كونفينينك_بريديكت_باند_جاب` | `smact.property_prediction.convenience.predict_band_gap` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_يو_امسح_ذاكرة_مؤقتة` | `smact.property_prediction.io.clear_cache` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_يو_جلب_ذاكرة_مؤقتة_حجم` | `smact.property_prediction.io.get_cache_size` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_يو_حمّل_تشيكبوينت` | `smact.property_prediction.io.load_checkpoint` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_يو_حمّل_موديل_فيليس` | `smact.property_prediction.io.load_model_files` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_يو_ريموت_ملف` | `smact.property_prediction.io.RemoteFile` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_يو_ساف_تشيكبوينت` | `smact.property_prediction.io.save_checkpoint` | دالة |
| `سماكت_بروبيرتي_بريديكتيون_يو_قائمة_مخزّن_موديلس` | `smact.property_prediction.io.list_cached_models` | دالة |
| `سماكت_بروبيرتيس_باند_جاب_هاريسون` | `smact.properties.band_gap_Harrison` | دالة |
| `سماكت_بروبيرتيس_فالينك_يليكترون_عدد` | `smact.properties.valence_electron_count` | دالة |
| `سماكت_بروبيرتيس_كومباوند_يليكترونيج` | `smact.properties.compound_electroneg` | دالة |
| `سماكت_بروبيرتيس_ينيج_موليكين` | `smact.properties.eneg_mulliken` | دالة |
| `سماكت_بويلدير_كوبيك_بيروفسكيت` | `smact.builder.cubic_perovskite` | دالة |
| `سماكت_بويلدير_ورتزيت` | `smact.builder.wurtzite` | دالة |
| `سماكت_بيانات_لودير_عشري_ور_لاشيء` | `smact.data_loader.float_or_None` | دالة |
| `سماكت_بيانات_لودير_لوكوب_يليمينت_بيانات` | `smact.data_loader.lookup_element_data` | دالة |
| `سماكت_بيانات_لودير_لوكوب_يليمينت_س_2015_بيانات` | `smact.data_loader.lookup_element_sse2015_data` | دالة |
| `سماكت_بيانات_لودير_لوكوب_يليمينت_س_باولينج_بيانات` | `smact.data_loader.lookup_element_sse_pauling_data` | دالة |
| `سماكت_بيانات_لودير_لوكوب_يليمينت_س_بيانات` | `smact.data_loader.lookup_element_sse_data` | دالة |
| `سماكت_بيانات_لودير_لوكوب_يليمينت_شانون_راديوس_بيانات` | `smact.data_loader.lookup_element_shannon_radius_data` | دالة |
| `سماكت_بيانات_لودير_لوكوب_يليمينت_شانون_راديوس_بيانات_يكستينديد_ML` | `smact.data_loader.lookup_element_shannon_radius_data_extendedML` | دالة |
| `سماكت_بيانات_لودير_لوكوب_يليمينت_فالينك_بيانات` | `smact.data_loader.lookup_element_valence_data` | دالة |
| `سماكت_بيانات_لودير_لوكوب_يليمينت_ماجبي_بيانات` | `smact.data_loader.lookup_element_magpie_data` | دالة |
| `سماكت_بيانات_لودير_لوكوب_يليمينت_هيس` | `smact.data_loader.lookup_element_hhis` | دالة |
| `سماكت_بيانات_لودير_لوكوب_يليمينت_وكسيداتيون_ستاتيس` | `smact.data_loader.lookup_element_oxidation_states` | دالة |
| `سماكت_بيانات_لودير_لوكوب_يليمينت_وكسيداتيون_ستاتيس_سب` | `smact.data_loader.lookup_element_oxidation_states_sp` | دالة |
| `سماكت_بيانات_لودير_لوكوب_يليمينت_وكسيداتيون_ستاتيس_كوستوم` | `smact.data_loader.lookup_element_oxidation_states_custom` | دالة |
| `سماكت_بيانات_لودير_لوكوب_يليمينت_وكسيداتيون_ستاتيس_ويكي` | `smact.data_loader.lookup_element_oxidation_states_wiki` | دالة |
| `سماكت_بيانات_لودير_لوكوب_يليمينت_وكسيداتيون_ستاتيس_يكسد` | `smact.data_loader.lookup_element_oxidation_states_icsd` | دالة |
| `سماكت_بيانات_لودير_لوكوب_يليمينت_وكسيداتيون_ستاتيس_يكسد_24` | `smact.data_loader.lookup_element_oxidation_states_icsd24` | دالة |
| `سماكت_بينتشماركينج_بيماتجين_بينتشمارك_بروبابيليتي_بينتشماركير` | `smact.benchmarking.pymatgen_benchmark.ProbabilityBenchmarker` | دالة |
| `سماكت_بينتشماركينج_بيماتجين_بينتشمارك_بروبابيليتي_بينتشماركير_شغّل_تيستس` | `smact.benchmarking.pymatgen_benchmark.ProbabilityBenchmarker.run_tests` | دالة |
| `سماكت_بينتشماركينج_بيماتجين_بينتشمارك_بروبابيليتي_تيست_شغّل` | `smact.benchmarking.pymatgen_benchmark.probability_test_run` | دالة |
| `سماكت_بينتشماركينج_سماكت_بينتشمارك_موتاتور_بينتشماركير` | `smact.benchmarking.smact_benchmark.MutatorBenchmarker` | دالة |
| `سماكت_بينتشماركينج_سماكت_بينتشمارك_موتاتور_بينتشماركير_شغّل_تيستس` | `smact.benchmarking.smact_benchmark.MutatorBenchmarker.run_tests` | دالة |
| `سماكت_بينتشماركينج_سماكت_بينتشمارك_موتاتور_تيست_شغّل` | `smact.benchmarking.smact_benchmark.mutator_test_run` | دالة |
| `سماكت_بينتشماركينج_وتيليتيس_تيميت` | `smact.benchmarking.utilities.timeit` | دالة |
| `سماكت_دوبانت_بريديكتيون_دوبير_دوبير` | `smact.dopant_prediction.doper.Doper` | دالة |
| `سماكت_دوبانت_بريديكتيون_دوبير_دوبير_بلوت_دوبانتس` | `smact.dopant_prediction.doper.Doper.plot_dopants` | دالة |
| `سماكت_دوبانت_بريديكتيون_دوبير_دوبير_جلب_دوبانتس` | `smact.dopant_prediction.doper.Doper.get_dopants` | دالة |
| `سماكت_ديستورتير_بويلد_سوب_لاتيك` | `smact.distorter.build_sub_lattice` | دالة |
| `سماكت_ديستورتير_جلب_سج` | `smact.distorter.get_sg` | دالة |
| `سماكت_ديستورتير_جلب_ينيكويفالينت_سيتيس` | `smact.distorter.get_inequivalent_sites` | دالة |
| `سماكت_ديستورتير_ماك_سوبستيتوتيون` | `smact.distorter.make_substitution` | دالة |
| `سماكت_سبيسيس` | `smact.Species` | دالة |
| `سماكت_ستروكتور_بريديكتيون_بروبابيليتي_موديلس_راديوس_موديل` | `smact.structure_prediction.probability_models.RadiusModel` | دالة |
| `سماكت_ستروكتور_بريديكتيون_بروبابيليتي_موديلس_راديوس_موديل_سوب_بروب` | `smact.structure_prediction.probability_models.RadiusModel.sub_prob` | دالة |
| `سماكت_ستروكتور_بريديكتيون_بروبابيليتي_موديلس_سوبستيتوتيون_موديل` | `smact.structure_prediction.probability_models.SubstitutionModel` | دالة |
| `سماكت_ستروكتور_بريديكتيون_بروبابيليتي_موديلس_سوبستيتوتيون_موديل_جين_لامبدا` | `smact.structure_prediction.probability_models.SubstitutionModel.gen_lambda` | دالة |
| `سماكت_ستروكتور_بريديكتيون_بروبابيليتي_موديلس_سوبستيتوتيون_موديل_سوب_بروب` | `smact.structure_prediction.probability_models.SubstitutionModel.sub_prob` | دالة |
| `سماكت_ستروكتور_بريديكتيون_بريديكتيون_ستروكتور_بريديكتور` | `smact.structure_prediction.prediction.StructurePredictor` | دالة |
| `سماكت_ستروكتور_بريديكتيون_بريديكتيون_ستروكتور_بريديكتور_بريديكت_ستروكتس` | `smact.structure_prediction.prediction.StructurePredictor.predict_structs` | دالة |
| `سماكت_ستروكتور_بريديكتيون_بريديكتيون_ستروكتور_بريديكتور_ناري_بريديكت_ستروكتس` | `smact.structure_prediction.prediction.StructurePredictor.nary_predict_structs` | دالة |
| `سماكت_ستروكتور_بريديكتيون_داتاباس_بارس_مبريست` | `smact.structure_prediction.database.parse_mprest` | دالة |
| `سماكت_ستروكتور_بريديكتيون_داتاباس_ستروكتور_DB` | `smact.structure_prediction.database.StructureDB` | دالة |
| `سماكت_ستروكتور_بريديكتيون_داتاباس_ستروكتور_DB_أضف_تابل` | `smact.structure_prediction.database.StructureDB.add_table` | دالة |
| `سماكت_ستروكتور_بريديكتيون_داتاباس_ستروكتور_DB_أضف_ستروكت` | `smact.structure_prediction.database.StructureDB.add_struct` | دالة |
| `سماكت_ستروكتور_بريديكتيون_داتاباس_ستروكتور_DB_أضف_ستروكتس` | `smact.structure_prediction.database.StructureDB.add_structs` | دالة |
| `سماكت_ستروكتور_بريديكتيون_داتاباس_ستروكتور_DB_أضف_مب_يكسد` | `smact.structure_prediction.database.StructureDB.add_mp_icsd` | دالة |
| `سماكت_ستروكتور_بريديكتيون_داتاباس_ستروكتور_DB_جلب_ستروكتس` | `smact.structure_prediction.database.StructureDB.get_structs` | دالة |
| `سماكت_ستروكتور_بريديكتيون_داتاباس_ستروكتور_DB_جلب_ويث_سبيسيس` | `smact.structure_prediction.database.StructureDB.get_with_species` | دالة |
| `سماكت_ستروكتور_بريديكتيون_ستروكتور_سماكت_ستروكتور` | `smact.structure_prediction.structure.SmactStructure` | دالة |
| `سماكت_ستروكتور_بريديكتيون_ستروكتور_سماكت_ستروكتور_اس_بوسكار` | `smact.structure_prediction.structure.SmactStructure.as_poscar` | دالة |
| `سماكت_ستروكتور_بريديكتيون_ستروكتور_سماكت_ستروكتور_اس_بي_ستروكت` | `smact.structure_prediction.structure.SmactStructure.as_py_struct` | دالة |
| `سماكت_ستروكتور_بريديكتيون_ستروكتور_سماكت_ستروكتور_جلب_سبيك_سترس` | `smact.structure_prediction.structure.SmactStructure.get_spec_strs` | دالة |
| `سماكت_ستروكتور_بريديكتيون_ستروكتور_سماكت_ستروكتور_ريدوسيد_فورمولا` | `smact.structure_prediction.structure.SmactStructure.reduced_formula` | دالة |
| `سماكت_ستروكتور_بريديكتيون_ستروكتور_سماكت_ستروكتور_فروم_بوسكار` | `smact.structure_prediction.structure.SmactStructure.from_poscar` | دالة |
| `سماكت_ستروكتور_بريديكتيون_ستروكتور_سماكت_ستروكتور_فروم_بي_ستروكت` | `smact.structure_prediction.structure.SmactStructure.from_py_struct` | دالة |
| `سماكت_ستروكتور_بريديكتيون_ستروكتور_سماكت_ستروكتور_فروم_مب` | `smact.structure_prediction.structure.SmactStructure.from_mp` | دالة |
| `سماكت_ستروكتور_بريديكتيون_ستروكتور_سماكت_ستروكتور_فروم_ملف` | `smact.structure_prediction.structure.SmactStructure.from_file` | دالة |
| `سماكت_ستروكتور_بريديكتيون_ستروكتور_سماكت_ستروكتور_كومبوسيتيون` | `smact.structure_prediction.structure.SmactStructure.composition` | دالة |
| `سماكت_ستروكتور_بريديكتيون_ستروكتور_سماكت_ستروكتور_يملك_سبيسيس` | `smact.structure_prediction.structure.SmactStructure.has_species` | دالة |
| `سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور` | `smact.structure_prediction.mutation.CationMutator` | دالة |
| `سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_جلب_لامبدا` | `smact.structure_prediction.mutation.CationMutator.get_lambda` | دالة |
| `سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_جلب_لامبداس` | `smact.structure_prediction.mutation.CationMutator.get_lambdas` | دالة |
| `سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_زوج_كور` | `smact.structure_prediction.mutation.CationMutator.pair_corr` | دالة |
| `سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_سام_سبيك_بروبس` | `smact.structure_prediction.mutation.CationMutator.same_spec_probs` | دالة |
| `سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_سام_سبيك_كوند_بروبس` | `smact.structure_prediction.mutation.CationMutator.same_spec_cond_probs` | دالة |
| `سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_سوب_بروب` | `smact.structure_prediction.mutation.CationMutator.sub_prob` | دالة |
| `سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_سوب_بروبس` | `smact.structure_prediction.mutation.CationMutator.sub_probs` | دالة |
| `سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_فروم_جسون` | `smact.structure_prediction.mutation.CationMutator.from_json` | دالة |
| `سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_كومبليت_زوج_كورس` | `smact.structure_prediction.mutation.CationMutator.complete_pair_corrs` | دالة |
| `سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_كومبليت_سوب_بروبس` | `smact.structure_prediction.mutation.CationMutator.complete_sub_probs` | دالة |
| `سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_كومبليت_كوند_بروبس` | `smact.structure_prediction.mutation.CationMutator.complete_cond_probs` | دالة |
| `سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_كوند_سوب_بروب` | `smact.structure_prediction.mutation.CationMutator.cond_sub_prob` | دالة |
| `سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_كوند_سوب_بروبس` | `smact.structure_prediction.mutation.CationMutator.cond_sub_probs` | دالة |
| `سماكت_ستروكتور_بريديكتيون_موتاتيون_كاتيون_موتاتور_وناري_سوبستيتوت` | `smact.structure_prediction.mutation.CationMutator.unary_substitute` | دالة |
| `سماكت_سكرينينج_ICSD_24_صفّي_إعداد` | `smact.screening.ICSD24FilterConfig` | دالة |
| `سماكت_سكرينينج_باولينج_تيست` | `smact.screening.pauling_test` | دالة |
| `سماكت_سكرينينج_سماكت_صفّي` | `smact.screening.smact_filter` | دالة |
| `سماكت_سكرينينج_سماكت_صفّي_اوتبوتس` | `smact.screening.SmactFilterOutputs` | دالة |
| `سماكت_سكرينينج_سماكت_فاليديتي` | `smact.screening.smact_validity` | دالة |
| `سماكت_سكرينينج_مل_ريب_جينيراتور` | `smact.screening.ml_rep_generator` | دالة |
| `سماكت_سكرينينج_ينيج_ستاتيس_تيست` | `smact.screening.eneg_states_test` | دالة |
| `سماكت_سكرينينج_ينيج_ستاتيس_تيست_ثريشولد` | `smact.screening.eneg_states_test_threshold` | دالة |
| `سماكت_لاتيسيس_ار_سام` | `smact.lattices_are_same` | دالة |
| `سماكت_لاتيك_باراميتيرس_ب_10` | `smact.lattice_parameters.b10` | دالة |
| `سماكت_لاتيك_باراميتيرس_ب_2` | `smact.lattice_parameters.b2` | دالة |
| `سماكت_لاتيك_باراميتيرس_بك` | `smact.lattice_parameters.bcc` | دالة |
| `سماكت_لاتيك_باراميتيرس_بكت` | `smact.lattice_parameters.bct` | دالة |
| `سماكت_لاتيك_باراميتيرس_دياموند` | `smact.lattice_parameters.diamond` | دالة |
| `سماكت_لاتيك_باراميتيرس_روكسالت` | `smact.lattice_parameters.rocksalt` | دالة |
| `سماكت_لاتيك_باراميتيرس_زينكبليند` | `smact.lattice_parameters.zincblende` | دالة |
| `سماكت_لاتيك_باراميتيرس_ستوفيد_ورتزيت` | `smact.lattice_parameters.stuffed_wurtzite` | دالة |
| `سماكت_لاتيك_باراميتيرس_فك` | `smact.lattice_parameters.fcc` | دالة |
| `سماكت_لاتيك_باراميتيرس_كوبيك_بيروفسكيت` | `smact.lattice_parameters.cubic_perovskite` | دالة |
| `سماكت_لاتيك_باراميتيرس_هكب` | `smact.lattice_parameters.hcp` | دالة |
| `سماكت_لاتيك_باراميتيرس_ورتزيت` | `smact.lattice_parameters.wurtzite` | دالة |
| `سماكت_لاتيك_سيت` | `smact.lattice.Site` | دالة |
| `سماكت_لاتيك_لاتيك` | `smact.lattice.Lattice` | دالة |
| `سماكت_ميتاليسيتي_جلب_باولينج_تيست_ميسماتش` | `smact.metallicity.get_pauling_test_mismatch` | دالة |
| `سماكت_ميتاليسيتي_جلب_د_بلوك_يليمينت_فراكتيون` | `smact.metallicity.get_d_block_element_fraction` | دالة |
| `سماكت_ميتاليسيتي_جلب_مميز_ميتال_عدد` | `smact.metallicity.get_distinct_metal_count` | دالة |
| `سماكت_ميتاليسيتي_جلب_ميتال_فراكتيون` | `smact.metallicity.get_metal_fraction` | دالة |
| `سماكت_ميتاليسيتي_جلب_يليمينت_فراكتيون` | `smact.metallicity.get_element_fraction` | دالة |
| `سماكت_ميتاليسيتي_ميتاليسيتي_سكور` | `smact.metallicity.metallicity_score` | دالة |
| `سماكت_نيوترال_راتيوس` | `smact.neutral_ratios` | دالة |
| `سماكت_نيوترال_راتيوس_تكرار` | `smact.neutral_ratios_iter` | دالة |
| `سماكت_وتيلس_سبيسيس_بارس_سبيك` | `smact.utils.species.parse_spec` | دالة |
| `سماكت_وتيلس_سبيسيس_جلب_سيجن` | `smact.utils.species.get_sign` | دالة |
| `سماكت_وتيلس_سبيسيس_ونبارس_سبيك` | `smact.utils.species.unparse_spec` | دالة |
| `سماكت_وتيلس_كريستال_سباك_بلوت_يمبيدينج_بلوت_ريدوسيرس_يمبيدينجس` | `smact.utils.crystal_space.plot_embedding.plot_reducers_embeddings` | دالة |
| `سماكت_وتيلس_كريستال_سباك_بلوت_يمبيدينج_حدّث_لياوت` | `smact.utils.crystal_space.plot_embedding.update_layout` | دالة |
| `سماكت_وتيلس_كريستال_سباك_جينيرات_كومبوسيتيون_ويث_سماكت_جينيرات_كومبوسيتيون_ويث_سماكت` | `smact.utils.crystal_space.generate_composition_with_smact.generate_composition_with_smact` | دالة |
| `سماكت_وتيلس_كريستال_سباك_جينيرات_كومبوسيتيون_ويث_سماكت_جينيرات_كومبوسيتيون_ويث_سماكت_كوستوم` | `smact.utils.crystal_space.generate_composition_with_smact.generate_composition_with_smact_custom` | دالة |
| `سماكت_وتيلس_كريستال_سباك_جينيرات_كومبوسيتيون_ويث_سماكت_كونفيرت_فورمولا` | `smact.utils.crystal_space.generate_composition_with_smact.convert_formula` | دالة |
| `سماكت_وتيلس_كومبوسيتيون_بارس_فورمولا` | `smact.utils.composition.parse_formula` | دالة |
| `سماكت_وتيلس_كومبوسيتيون_فورمولا_ماكير` | `smact.utils.composition.formula_maker` | دالة |
| `سماكت_وتيلس_كومبوسيتيون_كومب_ماكير` | `smact.utils.composition.comp_maker` | دالة |
| `سماكت_وتيلس_كومبوسيتيون_كومبوسيتيون_قاموس_ماكير` | `smact.utils.composition.composition_dict_maker` | دالة |
| `سماكت_وتيلس_وكسيداتيون_ICSD_24_وكس_ستاتيس_صفّي` | `smact.utils.oxidation.ICSD24OxStatesFilter` | دالة |
| `سماكت_وتيلس_وكسيداتيون_ICSD_24_وكس_ستاتيس_صفّي_اكتب` | `smact.utils.oxidation.ICSD24OxStatesFilter.write` | دالة |
| `سماكت_وتيلس_وكسيداتيون_ICSD_24_وكس_ستاتيس_صفّي_جلب_سبيسيس_قائمة` | `smact.utils.oxidation.ICSD24OxStatesFilter.get_species_list` | دالة |
| `سماكت_وتيلس_وكسيداتيون_ICSD_24_وكس_ستاتيس_صفّي_جلب_سبيسيس_وكورينسيس_دف` | `smact.utils.oxidation.ICSD24OxStatesFilter.get_species_occurrences_df` | دالة |
| `سماكت_وتيلس_وكسيداتيون_ICSD_24_وكس_ستاتيس_صفّي_صفّي` | `smact.utils.oxidation.ICSD24OxStatesFilter.filter` | دالة |
| `سماكت_ورديريد_يليمينتس` | `smact.ordered_elements` | دالة |
| `سماكت_وكسيداتيون_ستاتيس_وكسيداتيون_حالة_بروبابيليتي_فيندير` | `smact.oxidation_states.OxidationStateProbabilityFinder` | دالة |
| `سماكت_وكسيداتيون_ستاتيس_وكسيداتيون_حالة_بروبابيليتي_فيندير_جلب_ينكلوديد_سبيسيس` | `smact.oxidation_states.OxidationStateProbabilityFinder.get_included_species` | دالة |
| `سماكت_وكسيداتيون_ستاتيس_وكسيداتيون_حالة_بروبابيليتي_فيندير_زوج_بروبابيليتي` | `smact.oxidation_states.OxidationStateProbabilityFinder.pair_probability` | دالة |
| `سماكت_وكسيداتيون_ستاتيس_وكسيداتيون_حالة_بروبابيليتي_فيندير_كومباوند_بروبابيليتي` | `smact.oxidation_states.OxidationStateProbabilityFinder.compound_probability` | دالة |
| `سماكت_يليمينت` | `smact.Element` | دالة |
| `سماكت_يليمينت_ديكتيوناري` | `smact.element_dictionary` | دالة |
| `سماكت_يو_يليمينتيمبيدينجس_الويد_سبيسيس_يمبيدينجس` | `smact.io.elementembeddings.AllowedSpeciesEmbeddings` | دالة |
| `سماكت_يو_يليمينتيمبيدينجس_الويد_يليمينت_يمبيدينجس` | `smact.io.elementembeddings.AllowedElementEmbeddings` | دالة |
| `سماكت_يو_يليمينتيمبيدينجس_بولينج_إحصاءات` | `smact.io.elementembeddings.PoolingStats` | دالة |
| `سماكت_يو_يليمينتيمبيدينجس_سبيسيس_كومبوسيتيون_فيتوريسير` | `smact.io.elementembeddings.species_composition_featuriser` | دالة |
| `سماكت_يو_يليمينتيمبيدينجس_كومبوسيتيون_فيتوريسير` | `smact.io.elementembeddings.composition_featuriser` | دالة |
| `سماكت_TYPE_تشيكينج` | `smact.TYPE_CHECKING` | ثابت |
| `سماكت_بروبيرتي_بريديكتيون_TYPE_تشيكينج` | `smact.property_prediction.TYPE_CHECKING` | ثابت |
| `سماكت_بروبيرتي_بريديكتيون_إعداد_بريترينيد_موديلس_BASE_URL` | `smact.property_prediction.config.PRETRAINED_MODELS_BASE_URL` | ثابت |
| `سماكت_بروبيرتي_بريديكتيون_روست_TYPE_تشيكينج` | `smact.property_prediction.roost.TYPE_CHECKING` | ثابت |
| `سماكت_بروبيرتي_بريديكتيون_ريجيستري_بريترينيد_موديلس_BASE_URL` | `smact.property_prediction.registry.PRETRAINED_MODELS_BASE_URL` | ثابت |
| `سماكت_بروبيرتي_بريديكتيون_يو_بريترينيد_موديلس_BASE_URL` | `smact.property_prediction.io.PRETRAINED_MODELS_BASE_URL` | ثابت |
| `سماكت_بويلدير_TYPE_تشيكينج` | `smact.builder.TYPE_CHECKING` | ثابت |
| `سماكت_بيانات_لودير_TYPE_تشيكينج` | `smact.data_loader.TYPE_CHECKING` | ثابت |
| `سماكت_بينتشماركينج_وتيليتيس_DELIM_طول` | `smact.benchmarking.utilities.DELIM_LENGTH` | ثابت |
| `سماكت_دوبانت_بريديكتيون_دوبير_سبيسيس_م3جنيت_مب2023_EFORM_كوسين_PATH` | `smact.dopant_prediction.doper.SPECIES_M3GNET_MP2023_EFORM_COSINE_PATH` | ثابت |
| `سماكت_دوبانت_بريديكتيون_دوبير_سبيسيس_م3جنيت_مب2023_GAP_كوسين_PATH` | `smact.dopant_prediction.doper.SPECIES_M3GNET_MP2023_GAP_COSINE_PATH` | ثابت |
| `سماكت_دوبانت_بريديكتيون_دوبير_سكيبسبيسيس_كوسين_SIM_PATH` | `smact.dopant_prediction.doper.SKIPSPECIES_COSINE_SIM_PATH` | ثابت |
| `سماكت_دوبانت_بريديكتيون_دوبير_سكيبسبيسيس_كوسين_SIM_PATH_2` | `smact.dopant_prediction.doper.SKIPSSPECIES_COSINE_SIM_PATH` | ثابت |
| `سماكت_ديستورتير_TYPE_تشيكينج` | `smact.distorter.TYPE_CHECKING` | ثابت |
| `سماكت_ستروكتور_بريديكتيون_بريديكتيون_TYPE_تشيكينج` | `smact.structure_prediction.prediction.TYPE_CHECKING` | ثابت |
| `سماكت_ستروكتور_بريديكتيون_داتاباس_HAS_MP_API` | `smact.structure_prediction.database.HAS_MP_API` | ثابت |
| `سماكت_ستروكتور_بريديكتيون_داتاباس_TYPE_تشيكينج` | `smact.structure_prediction.database.TYPE_CHECKING` | ثابت |
| `سماكت_ستروكتور_بريديكتيون_ستروكتور_HAS_MP_API` | `smact.structure_prediction.structure.HAS_MP_API` | ثابت |
| `سماكت_ستروكتور_بريديكتيون_ستروكتور_HAS_ليجاسي_مبريستير` | `smact.structure_prediction.structure.HAS_LEGACY_MPRESTER` | ثابت |
| `سماكت_ستروكتور_بريديكتيون_ستروكتور_TYPE_تشيكينج` | `smact.structure_prediction.structure.TYPE_CHECKING` | ثابت |
| `سماكت_ستروكتور_بريديكتيون_موتاتيون_TYPE_تشيكينج` | `smact.structure_prediction.mutation.TYPE_CHECKING` | ثابت |
| `سماكت_سكرينينج_TYPE_تشيكينج` | `smact.screening.TYPE_CHECKING` | ثابت |
| `سماكت_ميتاليسيتي_TYPE_تشيكينج` | `smact.metallicity.TYPE_CHECKING` | ثابت |
| `سماكت_وتيلس_كريستال_سباك_بلوت_يمبيدينج_TYPE_تشيكينج` | `smact.utils.crystal_space.plot_embedding.TYPE_CHECKING` | ثابت |
| `سماكت_وتيلس_كريستال_سباك_جينيرات_كومبوسيتيون_ويث_سماكت_TYPE_تشيكينج` | `smact.utils.crystal_space.generate_composition_with_smact.TYPE_CHECKING` | ثابت |
| `سماكت_يو_يليمينتيمبيدينجس_TYPE_تشيكينج` | `smact.io.elementembeddings.TYPE_CHECKING` | ثابت |
