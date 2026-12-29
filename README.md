Last updated: 2026-12-08

# مكتبة wam2layers للغة APL

مكتبة wam2layers للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `wam2layers`.

## التثبيت

```
عمار مكتبة تحميل wam2layers
```

أو من داخل مشروعك:

```apl
استورد wam2layers
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `wam2layers`، فلازم تكون متسطبة:

```
pip install wam2layers
```

## الكلمات اللي بتضيفها

**133 عنصراً عربياً** (الدوال: 128، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وام_2_ليرس_إعداد_إعداد` | `wam2layers.config.Config` | دالة |
| `وام_2_ليرس_إعداد_إعداد_إلى_ملف` | `wam2layers.config.Config.to_file` | دالة |
| `وام_2_ليرس_إعداد_إعداد_إلى_نص` | `wam2layers.config.Config.to_string` | دالة |
| `وام_2_ليرس_إعداد_إعداد_تشيك_تاريخ_وردير` | `wam2layers.config.Config.check_date_order` | دالة |
| `وام_2_ليرس_إعداد_إعداد_فروم_يامل` | `wam2layers.config.Config.from_yaml` | دالة |
| `وام_2_ليرس_إعداد_إعداد_كونفيرت_داتيس` | `wam2layers.config.Config.convert_dates` | دالة |
| `وام_2_ليرس_إعداد_باوندينج_بوكس` | `wam2layers.config.BoundingBox` | دالة |
| `وام_2_ليرس_إعداد_فاليدات_ريجيون` | `wam2layers.config.validate_region` | دالة |
| `وام_2_ليرس_اناليسيس_تشيكس_تشيك_بوسيتيف` | `wam2layers.analysis.checks.check_positive` | دالة |
| `وام_2_ليرس_اناليسيس_تشيكس_تشيك_شاب` | `wam2layers.analysis.checks.check_shape` | دالة |
| `وام_2_ليرس_اناليسيس_تشيكس_تشيك_فريكوينسي` | `wam2layers.analysis.checks.check_frequency` | دالة |
| `وام_2_ليرس_اناليسيس_تشيكس_تشيك_كوردس` | `wam2layers.analysis.checks.check_coords` | دالة |
| `وام_2_ليرس_اناليسيس_تشيكس_تشيك_مدى` | `wam2layers.analysis.checks.check_range` | دالة |
| `وام_2_ليرس_اناليسيس_تشيكس_تشيك_مونوتونيك_ديكريس` | `wam2layers.analysis.checks.check_monotonic_decrease` | دالة |
| `وام_2_ليرس_اناليسيس_تشيكس_تشيك_مونوتونيك_ينكريس` | `wam2layers.analysis.checks.check_monotonic_increase` | دالة |
| `وام_2_ليرس_اناليسيس_تشيكس_تشيك_نونيجاتيف` | `wam2layers.analysis.checks.check_nonnegative` | دالة |
| `وام_2_ليرس_اناليسيس_تشيكس_تشيك_نيجاتيف` | `wam2layers.analysis.checks.check_negative` | دالة |
| `وام_2_ليرس_اناليسيس_تشيكس_تشيك_وردير_من_ماجنيتود` | `wam2layers.analysis.checks.check_order_of_magnitude` | دالة |
| `وام_2_ليرس_اناليسيس_تشيكس_تشيك_ونيتس` | `wam2layers.analysis.checks.check_units` | دالة |
| `وام_2_ليرس_اناليسيس_تشيكس_تشيك_ونيفورم` | `wam2layers.analysis.checks.check_uniform` | دالة |
| `وام_2_ليرس_اناليسيس_تشيكس_تشيك_ينبوت` | `wam2layers.analysis.checks.check_input` | دالة |
| `وام_2_ليرس_اناليسيس_فيسواليزاتيون_باكاج_افيلابل` | `wam2layers.analysis.visualization.package_available` | دالة |
| `وام_2_ليرس_اناليسيس_فيسواليزاتيون_بوليش` | `wam2layers.analysis.visualization.polish` | دالة |
| `وام_2_ليرس_اناليسيس_فيسواليزاتيون_جلب_بروجيكتيون` | `wam2layers.analysis.visualization.get_projection` | دالة |
| `وام_2_ليرس_اناليسيس_فيسواليزاتيون_فيسواليز_اوتبوت_بيانات` | `wam2layers.analysis.visualization.visualize_output_data` | دالة |
| `وام_2_ليرس_اناليسيس_فيسواليزاتيون_فيسواليز_بوث` | `wam2layers.analysis.visualization.visualize_both` | دالة |
| `وام_2_ليرس_اناليسيس_فيسواليزاتيون_فيسواليز_ينبوت_بيانات` | `wam2layers.analysis.visualization.visualize_input_data` | دالة |
| `وام_2_ليرس_بريبروسيسينج_اركو_جلب_ينبوت_بيانات` | `wam2layers.preprocessing.arco.get_input_data` | دالة |
| `وام_2_ليرس_بريبروسيسينج_بريسور_ليفيلس_ماسك_بيلو_سورفاك_بيانات` | `wam2layers.preprocessing.pressure_levels.mask_below_surface_data` | دالة |
| `وام_2_ليرس_بريبروسيسينج_بريسور_ليفيلس_مدّد_بريسوريليفيلس` | `wam2layers.preprocessing.pressure_levels.extend_pressurelevels` | دالة |
| `وام_2_ليرس_بريبروسيسينج_بريسور_ليفيلس_ينتيرب_دب_ميدبوينتس` | `wam2layers.preprocessing.pressure_levels.interp_dp_midpoints` | دالة |
| `وام_2_ليرس_بريبروسيسينج_شاريد_باراليل_بريبروسيس` | `wam2layers.preprocessing.shared.parallel_preprocess` | دالة |
| `وام_2_ليرس_بريبروسيسينج_شاريد_بريب_يكسبيريمينت` | `wam2layers.preprocessing.shared.prep_experiment` | دالة |
| `وام_2_ليرس_بريبروسيسينج_شاريد_بريبروسيس` | `wam2layers.preprocessing.shared.preprocess` | دالة |
| `وام_2_ليرس_بريبروسيسينج_شاريد_جلب_ينبوت_بيانات` | `wam2layers.preprocessing.shared.get_input_data` | دالة |
| `وام_2_ليرس_بريبروسيسينج_شاريد_جلب_ينبوت_داتيس` | `wam2layers.preprocessing.shared.get_input_dates` | دالة |
| `وام_2_ليرس_بريبروسيسينج_شاريد_جمّع_تيميستامبس_حسب_يوم` | `wam2layers.preprocessing.shared.group_timestamps_by_day` | دالة |
| `وام_2_ليرس_بريبروسيسينج_شاريد_شيفت_لونجيتود` | `wam2layers.preprocessing.shared.shift_longitude` | دالة |
| `وام_2_ليرس_بريبروسيسينج_كساري_ألحق_ألحق_إلى_نيتكدف` | `wam2layers.preprocessing.xarray_append.append_to_netcdf` | دالة |
| `وام_2_ليرس_بريبروسيسينج_كميب_اسيرت_كوريكت_ستارتيم` | `wam2layers.preprocessing.cmip.assert_correct_starttime` | دالة |
| `وام_2_ليرس_بريبروسيسينج_كميب_جلب_ينبوت_بيانات` | `wam2layers.preprocessing.cmip.get_input_data` | دالة |
| `وام_2_ليرس_بريبروسيسينج_كميب_حمّل_كميب_فار` | `wam2layers.preprocessing.cmip.load_cmip_var` | دالة |
| `وام_2_ليرس_بريبروسيسينج_كميب_ريسامبل_3_هر_فار` | `wam2layers.preprocessing.cmip.resample_3hr_var` | دالة |
| `وام_2_ليرس_بريبروسيسينج_كميب_كومون_ليفيلس` | `wam2layers.preprocessing.cmip.common_levels` | دالة |
| `وام_2_ليرس_بريبروسيسينج_وتيلس_أضف_باوندس` | `wam2layers.preprocessing.utils.add_bounds` | دالة |
| `وام_2_ليرس_بريبروسيسينج_وتيلس_اربط_ليفيلس` | `wam2layers.preprocessing.utils.join_levels` | دالة |
| `وام_2_ليرس_بريبروسيسينج_وتيلس_اكومولاتيون_إلى_فلوكس` | `wam2layers.preprocessing.utils.accumulation_to_flux` | دالة |
| `وام_2_ليرس_بريبروسيسينج_وتيلس_جلب_جديد_تارجيت_ليفيلس` | `wam2layers.preprocessing.utils.get_new_target_levels` | دالة |
| `وام_2_ليرس_بريبروسيسينج_وتيلس_سورتبي_نداري` | `wam2layers.preprocessing.utils.sortby_ndarray` | دالة |
| `وام_2_ليرس_بريبروسيسينج_وتيلس_كالكولات_هوميديتي` | `wam2layers.preprocessing.utils.calculate_humidity` | دالة |
| `وام_2_ليرس_بريبروسيسينج_وتيلس_كرر_وبير_ليفيل` | `wam2layers.preprocessing.utils.repeat_upper_level` | دالة |
| `وام_2_ليرس_بريبروسيسينج_وتيلس_ميدبوينتس` | `wam2layers.preprocessing.utils.midpoints` | دالة |
| `وام_2_ليرس_بريبروسيسينج_وتيلس_ينتيربولات` | `wam2layers.preprocessing.utils.interpolate` | دالة |
| `وام_2_ليرس_بريبروسيسينج_وتيلس_ينتيربولات_ولد` | `wam2layers.preprocessing.utils.interpolate_old` | دالة |
| `وام_2_ليرس_بريبروسيسينج_يرا_5_بريبروسيس_بريسيب_اند_يفاب` | `wam2layers.preprocessing.era5.preprocess_precip_and_evap` | دالة |
| `وام_2_ليرس_بريبروسيسينج_يرا_5_جلب_دب_موديليفيلس` | `wam2layers.preprocessing.era5.get_dp_modellevels` | دالة |
| `وام_2_ليرس_بريبروسيسينج_يرا_5_جلب_يدجيس` | `wam2layers.preprocessing.era5.get_edges` | دالة |
| `وام_2_ليرس_بريبروسيسينج_يرا_5_جلب_ينبوت_بيانات` | `wam2layers.preprocessing.era5.get_input_data` | دالة |
| `وام_2_ليرس_بريبروسيسينج_يرا_5_حمّل_بيانات` | `wam2layers.preprocessing.era5.load_data` | دالة |
| `وام_2_ليرس_بريبروسيسينج_يرا_5_حمّل_يرا_5_اب` | `wam2layers.preprocessing.era5.load_era5_ab` | دالة |
| `وام_2_ليرس_بريبروسيسينج_ينبوت_فاليداتيون_تشيك_نانس` | `wam2layers.preprocessing.input_validation.check_nans` | دالة |
| `وام_2_ليرس_بريبروسيسينج_ينبوت_فاليداتيون_فاليدات_ديمس` | `wam2layers.preprocessing.input_validation.validate_dims` | دالة |
| `وام_2_ليرس_بريبروسيسينج_ينبوت_فاليداتيون_فاليدات_فارس` | `wam2layers.preprocessing.input_validation.validate_vars` | دالة |
| `وام_2_ليرس_بريبروسيسينج_ينبوت_فاليداتيون_فاليدات_ينبوت` | `wam2layers.preprocessing.input_validation.validate_input` | دالة |
| `وام_2_ليرس_بريبروسيسينج_ينبوت_فاليداتيون_فاليداتيون_خطأ` | `wam2layers.preprocessing.input_validation.ValidationError` | دالة |
| `وام_2_ليرس_تراكينج_باكتراك_باكتراك` | `wam2layers.tracking.backtrack.backtrack` | دالة |
| `وام_2_ليرس_تراكينج_باكتراك_شغّل_يكسبيريمينت` | `wam2layers.tracking.backtrack.run_experiment` | دالة |
| `وام_2_ليرس_تراكينج_باكتراك_ينيتياليز` | `wam2layers.tracking.backtrack.initialize` | دالة |
| `وام_2_ليرس_تراكينج_شاريد_ينيتياليز_تاجينج_ريجيون` | `wam2layers.tracking.shared.initialize_tagging_region` | دالة |
| `وام_2_ليرس_تراكينج_شاريد_ينيتياليز_وقت` | `wam2layers.tracking.shared.initialize_time` | دالة |
| `وام_2_ليرس_تراكينج_فورواردتراك_شغّل_يكسبيريمينت` | `wam2layers.tracking.forwardtrack.run_experiment` | دالة |
| `وام_2_ليرس_تراكينج_فورواردتراك_فورواردتراك` | `wam2layers.tracking.forwardtrack.forwardtrack` | دالة |
| `وام_2_ليرس_تراكينج_فورواردتراك_ينيتياليز` | `wam2layers.tracking.forwardtrack.initialize` | دالة |
| `وام_2_ليرس_تراكينج_كور_ديفيرجينك` | `wam2layers.tracking.core.divergence` | دالة |
| `وام_2_ليرس_تراكينج_كور_ستابيليز_فلوكسيس` | `wam2layers.tracking.core.stabilize_fluxes` | دالة |
| `وام_2_ليرس_تراكينج_كور_فيرتيكال_ادفيكتيون` | `wam2layers.tracking.core.vertical_advection` | دالة |
| `وام_2_ليرس_تراكينج_كور_فيرتيكال_ديسبيرسيون` | `wam2layers.tracking.core.vertical_dispersion` | دالة |
| `وام_2_ليرس_تراكينج_كور_كالكولات_فز` | `wam2layers.tracking.core.calculate_fz` | دالة |
| `وام_2_ليرس_تراكينج_كور_هوريزونتال_ادفيكتيون` | `wam2layers.tracking.core.horizontal_advection` | دالة |
| `وام_2_ليرس_تراكينج_يو_أضف_وقت_باوندس` | `wam2layers.tracking.io.add_time_bounds` | دالة |
| `وام_2_ليرس_تراكينج_يو_اقرأ_ور_إعادة_محاولة` | `wam2layers.tracking.io.read_or_retry` | دالة |
| `وام_2_ليرس_تراكينج_يو_اكتب_اوتبوت` | `wam2layers.tracking.io.write_output` | دالة |
| `وام_2_ليرس_تراكينج_يو_اوتبوت_مسار` | `wam2layers.tracking.io.output_path` | دالة |
| `وام_2_ليرس_تراكينج_يو_جلب_مين_اترس` | `wam2layers.tracking.io.get_main_attrs` | دالة |
| `وام_2_ليرس_تراكينج_يو_حمّل_بيانات` | `wam2layers.tracking.io.load_data` | دالة |
| `وام_2_ليرس_تراكينج_يو_حمّل_تاجينج_ريجيون` | `wam2layers.tracking.io.load_tagging_region` | دالة |
| `وام_2_ليرس_تراكينج_يو_حمّل_شريحة` | `wam2layers.tracking.io.load_slice` | دالة |
| `وام_2_ليرس_تراكينج_يو_سيليكت_سوبدومين` | `wam2layers.tracking.io.select_subdomain` | دالة |
| `وام_2_ليرس_تراكينج_يو_فولي_حمّل_اند_ديتاتش` | `wam2layers.tracking.io.fully_load_and_detach` | دالة |
| `وام_2_ليرس_تراكينج_يو_ينبوت_مسار` | `wam2layers.tracking.io.input_path` | دالة |
| `وام_2_ليرس_دونلود_إنشاء_تارجيت_ديريكتوري` | `wam2layers.download.create_target_directory` | دالة |
| `وام_2_ليرس_دونلود_بارس_دوي` | `wam2layers.download.parse_doi` | دالة |
| `وام_2_ليرس_دونلود_بريبروسيسيد_جلب_فيلينام` | `wam2layers.download_preprocessed.get_filename` | دالة |
| `وام_2_ليرس_دونلود_بريبروسيسيد_دونلود_داب_4` | `wam2layers.download_preprocessed.download_dap4` | دالة |
| `وام_2_ليرس_دونلود_بريبروسيسيد_دونلود_فروم_إعداد` | `wam2layers.download_preprocessed.download_from_config` | دالة |
| `وام_2_ليرس_دونلود_بريبروسيسيد_دونلود_هتب` | `wam2layers.download_preprocessed.download_http` | دالة |
| `وام_2_ليرس_دونلود_جلب_4_تو_فيليس` | `wam2layers.download.get_4tu_files` | دالة |
| `وام_2_ليرس_دونلود_جلب_4_تو_كاتالوج` | `wam2layers.download.get_4tu_catalog` | دالة |
| `وام_2_ليرس_دونلود_جلب_4_تو_يد` | `wam2layers.download.get_4tu_id` | دالة |
| `وام_2_ليرس_دونلود_دونلود` | `wam2layers.download.download` | دالة |
| `وام_2_ليرس_دونلود_دونلود_فروم_4_تو` | `wam2layers.download.download_from_4tu` | دالة |
| `وام_2_ليرس_دونلود_دونلود_فروم_دوي` | `wam2layers.download.download_from_doi` | دالة |
| `وام_2_ليرس_كلي_جلب_وام_فيرسيون` | `wam2layers.cli.get_wam_version` | دالة |
| `وام_2_ليرس_كلي_سيتوب_تسجيل` | `wam2layers.cli.setup_logging` | دالة |
| `وام_2_ليرس_وتيلس_بروفيلينج_بروجريس_تراكير` | `wam2layers.utils.profiling.ProgressTracker` | دالة |
| `وام_2_ليرس_وتيلس_بروفيلينج_بروجريس_تراكير_برينت_بروجريس` | `wam2layers.utils.profiling.ProgressTracker.print_progress` | دالة |
| `وام_2_ليرس_وتيلس_بروفيلينج_بروجريس_تراكير_تراك_ستابيليتي_كوريكتيون` | `wam2layers.utils.profiling.ProgressTracker.track_stability_correction` | دالة |
| `وام_2_ليرس_وتيلس_بروفيلينج_بروجريس_تراكير_ستور_ينتيرميديات_ستاتيس` | `wam2layers.utils.profiling.ProgressTracker.store_intermediate_states` | دالة |
| `وام_2_ليرس_وتيلس_بروفيلينج_بروفيلير` | `wam2layers.utils.profiling.Profiler` | دالة |
| `وام_2_ليرس_وتيلس_جريد_تدرّج_كس` | `wam2layers.utils.grid.stagger_x` | دالة |
| `وام_2_ليرس_وتيلس_جريد_تدرّج_ي` | `wam2layers.utils.grid.stagger_y` | دالة |
| `وام_2_ليرس_وتيلس_جريد_جلب_باونداري` | `wam2layers.utils.grid.get_boundary` | دالة |
| `وام_2_ليرس_وتيلس_جريد_جلب_جريد_معلومات` | `wam2layers.utils.grid.get_grid_info` | دالة |
| `وام_2_ليرس_وتيلس_شابيفيل_ماسك_إنشاء_ماسك` | `wam2layers.utils.shapefile_mask.create_mask` | دالة |
| `وام_2_ليرس_وتيلس_شابيفيل_ماسك_جينيرات_بوكسيس` | `wam2layers.utils.shapefile_mask.generate_boxes` | دالة |
| `وام_2_ليرس_وتيلس_شابيفيل_ماسك_حمّل_شابيفيل` | `wam2layers.utils.shapefile_mask.load_shapefile` | دالة |
| `وام_2_ليرس_وتيلس_شابيفيل_ماسك_ريسولوتيون` | `wam2layers.utils.shapefile_mask.Resolution` | دالة |
| `وام_2_ليرس_وتيلس_شابيفيل_ماسك_ينسور_مونوتونيك` | `wam2layers.utils.shapefile_mask.ensure_monotonic` | دالة |
| `وام_2_ليرس_وتيلس_شابيفيل_ماسك_ينفير_ريسولوتيون` | `wam2layers.utils.shapefile_mask.infer_resolution` | دالة |
| `وام_2_ليرس_وتيلس_كاليندار_تيمبلات_إلى_فيليس` | `wam2layers.utils.calendar.template_to_files` | دالة |
| `وام_2_ليرس_وتيلس_كاليندار_جلب_كاليندار_نوع` | `wam2layers.utils.calendar.get_calendar_type` | دالة |
| `وام_2_ليرس_وتيلس_كاليندار_راوند_كفتيم` | `wam2layers.utils.calendar.round_cftime` | دالة |
| `وام_2_ليرس_وتيلس_كاليندار_سوبكلاس_كفتيم` | `wam2layers.utils.calendar.subclass_cftime` | دالة |
| `وام_2_ليرس_وتيلس_كاليندار_فاليدات_كاليندار_نوع` | `wam2layers.utils.calendar.validate_calendar_type` | دالة |
| `وام_2_ليرس_وتيلس_كاليندار_فيكس_ديبريكاتيد_فريكوينسي` | `wam2layers.utils.calendar.fix_deprecated_frequency` | دالة |
| `وام_2_ليرس_وتيلس_كاليندار_كفتيم_فروم_تيميستامب` | `wam2layers.utils.calendar.cftime_from_timestamp` | دالة |
| `وام_2_ليرس_وتيلس_كاليندار_كفتيم_فروم_يسو` | `wam2layers.utils.calendar.cftime_from_iso` | دالة |
| `وام_2_ليرس_وتيلس_كاليندار_يملك_كفتيم` | `wam2layers.utils.calendar.has_cftime` | دالة |
| `وام_2_ليرس_اناليسيس_فيسواليزاتيون_ميسينج_كارتوبي_MSG` | `wam2layers.analysis.visualization.MISSING_CARTOPY_MSG` | ثابت |
| `وام_2_ليرس_بريبروسيسينج_كميب_لاتينت_HEAT` | `wam2layers.preprocessing.cmip.LATENT_HEAT` | ثابت |
| `وام_2_ليرس_دونلود_بريبروسيسيد_يندبوينت_DAP4` | `wam2layers.download_preprocessed.ENDPOINT_DAP4` | ثابت |
| `وام_2_ليرس_دونلود_بريبروسيسيد_يندبوينت_HTTP` | `wam2layers.download_preprocessed.ENDPOINT_HTTP` | ثابت |
| `وام_2_ليرس_وتيلس_كاليندار_TYPE_تشيكينج` | `wam2layers.utils.calendar.TYPE_CHECKING` | ثابت |
