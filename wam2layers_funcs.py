"""مولّد تلقائياً — مكتبة wam2layers لـ APL.

مكتبة wam2layers للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wam2layers، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WAM2LAYERS_FUNCS = {
    "وام_2_ليرس_إعداد_إعداد": "wam2layers.config.Config",
    "وام_2_ليرس_إعداد_إعداد_إلى_ملف": "wam2layers.config.Config.to_file",
    "وام_2_ليرس_إعداد_إعداد_إلى_نص": "wam2layers.config.Config.to_string",
    "وام_2_ليرس_إعداد_إعداد_تشيك_تاريخ_وردير": "wam2layers.config.Config.check_date_order",
    "وام_2_ليرس_إعداد_إعداد_فروم_يامل": "wam2layers.config.Config.from_yaml",
    "وام_2_ليرس_إعداد_إعداد_كونفيرت_داتيس": "wam2layers.config.Config.convert_dates",
    "وام_2_ليرس_إعداد_باوندينج_بوكس": "wam2layers.config.BoundingBox",
    "وام_2_ليرس_إعداد_فاليدات_ريجيون": "wam2layers.config.validate_region",
    "وام_2_ليرس_اناليسيس_تشيكس_تشيك_بوسيتيف": "wam2layers.analysis.checks.check_positive",
    "وام_2_ليرس_اناليسيس_تشيكس_تشيك_شاب": "wam2layers.analysis.checks.check_shape",
    "وام_2_ليرس_اناليسيس_تشيكس_تشيك_فريكوينسي": "wam2layers.analysis.checks.check_frequency",
    "وام_2_ليرس_اناليسيس_تشيكس_تشيك_كوردس": "wam2layers.analysis.checks.check_coords",
    "وام_2_ليرس_اناليسيس_تشيكس_تشيك_مدى": "wam2layers.analysis.checks.check_range",
    "وام_2_ليرس_اناليسيس_تشيكس_تشيك_مونوتونيك_ديكريس": "wam2layers.analysis.checks.check_monotonic_decrease",
    "وام_2_ليرس_اناليسيس_تشيكس_تشيك_مونوتونيك_ينكريس": "wam2layers.analysis.checks.check_monotonic_increase",
    "وام_2_ليرس_اناليسيس_تشيكس_تشيك_نونيجاتيف": "wam2layers.analysis.checks.check_nonnegative",
    "وام_2_ليرس_اناليسيس_تشيكس_تشيك_نيجاتيف": "wam2layers.analysis.checks.check_negative",
    "وام_2_ليرس_اناليسيس_تشيكس_تشيك_وردير_من_ماجنيتود": "wam2layers.analysis.checks.check_order_of_magnitude",
    "وام_2_ليرس_اناليسيس_تشيكس_تشيك_ونيتس": "wam2layers.analysis.checks.check_units",
    "وام_2_ليرس_اناليسيس_تشيكس_تشيك_ونيفورم": "wam2layers.analysis.checks.check_uniform",
    "وام_2_ليرس_اناليسيس_تشيكس_تشيك_ينبوت": "wam2layers.analysis.checks.check_input",
    "وام_2_ليرس_اناليسيس_فيسواليزاتيون_باكاج_افيلابل": "wam2layers.analysis.visualization.package_available",
    "وام_2_ليرس_اناليسيس_فيسواليزاتيون_بوليش": "wam2layers.analysis.visualization.polish",
    "وام_2_ليرس_اناليسيس_فيسواليزاتيون_جلب_بروجيكتيون": "wam2layers.analysis.visualization.get_projection",
    "وام_2_ليرس_اناليسيس_فيسواليزاتيون_فيسواليز_اوتبوت_بيانات": "wam2layers.analysis.visualization.visualize_output_data",
    "وام_2_ليرس_اناليسيس_فيسواليزاتيون_فيسواليز_بوث": "wam2layers.analysis.visualization.visualize_both",
    "وام_2_ليرس_اناليسيس_فيسواليزاتيون_فيسواليز_ينبوت_بيانات": "wam2layers.analysis.visualization.visualize_input_data",
    "وام_2_ليرس_بريبروسيسينج_اركو_جلب_ينبوت_بيانات": "wam2layers.preprocessing.arco.get_input_data",
    "وام_2_ليرس_بريبروسيسينج_بريسور_ليفيلس_ماسك_بيلو_سورفاك_بيانات": "wam2layers.preprocessing.pressure_levels.mask_below_surface_data",
    "وام_2_ليرس_بريبروسيسينج_بريسور_ليفيلس_مدّد_بريسوريليفيلس": "wam2layers.preprocessing.pressure_levels.extend_pressurelevels",
    "وام_2_ليرس_بريبروسيسينج_بريسور_ليفيلس_ينتيرب_دب_ميدبوينتس": "wam2layers.preprocessing.pressure_levels.interp_dp_midpoints",
    "وام_2_ليرس_بريبروسيسينج_شاريد_باراليل_بريبروسيس": "wam2layers.preprocessing.shared.parallel_preprocess",
    "وام_2_ليرس_بريبروسيسينج_شاريد_بريب_يكسبيريمينت": "wam2layers.preprocessing.shared.prep_experiment",
    "وام_2_ليرس_بريبروسيسينج_شاريد_بريبروسيس": "wam2layers.preprocessing.shared.preprocess",
    "وام_2_ليرس_بريبروسيسينج_شاريد_جلب_ينبوت_بيانات": "wam2layers.preprocessing.shared.get_input_data",
    "وام_2_ليرس_بريبروسيسينج_شاريد_جلب_ينبوت_داتيس": "wam2layers.preprocessing.shared.get_input_dates",
    "وام_2_ليرس_بريبروسيسينج_شاريد_جمّع_تيميستامبس_حسب_يوم": "wam2layers.preprocessing.shared.group_timestamps_by_day",
    "وام_2_ليرس_بريبروسيسينج_شاريد_شيفت_لونجيتود": "wam2layers.preprocessing.shared.shift_longitude",
    "وام_2_ليرس_بريبروسيسينج_كساري_ألحق_ألحق_إلى_نيتكدف": "wam2layers.preprocessing.xarray_append.append_to_netcdf",
    "وام_2_ليرس_بريبروسيسينج_كميب_اسيرت_كوريكت_ستارتيم": "wam2layers.preprocessing.cmip.assert_correct_starttime",
    "وام_2_ليرس_بريبروسيسينج_كميب_جلب_ينبوت_بيانات": "wam2layers.preprocessing.cmip.get_input_data",
    "وام_2_ليرس_بريبروسيسينج_كميب_حمّل_كميب_فار": "wam2layers.preprocessing.cmip.load_cmip_var",
    "وام_2_ليرس_بريبروسيسينج_كميب_ريسامبل_3_هر_فار": "wam2layers.preprocessing.cmip.resample_3hr_var",
    "وام_2_ليرس_بريبروسيسينج_كميب_كومون_ليفيلس": "wam2layers.preprocessing.cmip.common_levels",
    "وام_2_ليرس_بريبروسيسينج_وتيلس_أضف_باوندس": "wam2layers.preprocessing.utils.add_bounds",
    "وام_2_ليرس_بريبروسيسينج_وتيلس_اربط_ليفيلس": "wam2layers.preprocessing.utils.join_levels",
    "وام_2_ليرس_بريبروسيسينج_وتيلس_اكومولاتيون_إلى_فلوكس": "wam2layers.preprocessing.utils.accumulation_to_flux",
    "وام_2_ليرس_بريبروسيسينج_وتيلس_جلب_جديد_تارجيت_ليفيلس": "wam2layers.preprocessing.utils.get_new_target_levels",
    "وام_2_ليرس_بريبروسيسينج_وتيلس_سورتبي_نداري": "wam2layers.preprocessing.utils.sortby_ndarray",
    "وام_2_ليرس_بريبروسيسينج_وتيلس_كالكولات_هوميديتي": "wam2layers.preprocessing.utils.calculate_humidity",
    "وام_2_ليرس_بريبروسيسينج_وتيلس_كرر_وبير_ليفيل": "wam2layers.preprocessing.utils.repeat_upper_level",
    "وام_2_ليرس_بريبروسيسينج_وتيلس_ميدبوينتس": "wam2layers.preprocessing.utils.midpoints",
    "وام_2_ليرس_بريبروسيسينج_وتيلس_ينتيربولات": "wam2layers.preprocessing.utils.interpolate",
    "وام_2_ليرس_بريبروسيسينج_وتيلس_ينتيربولات_ولد": "wam2layers.preprocessing.utils.interpolate_old",
    "وام_2_ليرس_بريبروسيسينج_يرا_5_بريبروسيس_بريسيب_اند_يفاب": "wam2layers.preprocessing.era5.preprocess_precip_and_evap",
    "وام_2_ليرس_بريبروسيسينج_يرا_5_جلب_دب_موديليفيلس": "wam2layers.preprocessing.era5.get_dp_modellevels",
    "وام_2_ليرس_بريبروسيسينج_يرا_5_جلب_يدجيس": "wam2layers.preprocessing.era5.get_edges",
    "وام_2_ليرس_بريبروسيسينج_يرا_5_جلب_ينبوت_بيانات": "wam2layers.preprocessing.era5.get_input_data",
    "وام_2_ليرس_بريبروسيسينج_يرا_5_حمّل_بيانات": "wam2layers.preprocessing.era5.load_data",
    "وام_2_ليرس_بريبروسيسينج_يرا_5_حمّل_يرا_5_اب": "wam2layers.preprocessing.era5.load_era5_ab",
    "وام_2_ليرس_بريبروسيسينج_ينبوت_فاليداتيون_تشيك_نانس": "wam2layers.preprocessing.input_validation.check_nans",
    "وام_2_ليرس_بريبروسيسينج_ينبوت_فاليداتيون_فاليدات_ديمس": "wam2layers.preprocessing.input_validation.validate_dims",
    "وام_2_ليرس_بريبروسيسينج_ينبوت_فاليداتيون_فاليدات_فارس": "wam2layers.preprocessing.input_validation.validate_vars",
    "وام_2_ليرس_بريبروسيسينج_ينبوت_فاليداتيون_فاليدات_ينبوت": "wam2layers.preprocessing.input_validation.validate_input",
    "وام_2_ليرس_بريبروسيسينج_ينبوت_فاليداتيون_فاليداتيون_خطأ": "wam2layers.preprocessing.input_validation.ValidationError",
    "وام_2_ليرس_تراكينج_باكتراك_باكتراك": "wam2layers.tracking.backtrack.backtrack",
    "وام_2_ليرس_تراكينج_باكتراك_شغّل_يكسبيريمينت": "wam2layers.tracking.backtrack.run_experiment",
    "وام_2_ليرس_تراكينج_باكتراك_ينيتياليز": "wam2layers.tracking.backtrack.initialize",
    "وام_2_ليرس_تراكينج_شاريد_ينيتياليز_تاجينج_ريجيون": "wam2layers.tracking.shared.initialize_tagging_region",
    "وام_2_ليرس_تراكينج_شاريد_ينيتياليز_وقت": "wam2layers.tracking.shared.initialize_time",
    "وام_2_ليرس_تراكينج_فورواردتراك_شغّل_يكسبيريمينت": "wam2layers.tracking.forwardtrack.run_experiment",
    "وام_2_ليرس_تراكينج_فورواردتراك_فورواردتراك": "wam2layers.tracking.forwardtrack.forwardtrack",
    "وام_2_ليرس_تراكينج_فورواردتراك_ينيتياليز": "wam2layers.tracking.forwardtrack.initialize",
    "وام_2_ليرس_تراكينج_كور_ديفيرجينك": "wam2layers.tracking.core.divergence",
    "وام_2_ليرس_تراكينج_كور_ستابيليز_فلوكسيس": "wam2layers.tracking.core.stabilize_fluxes",
    "وام_2_ليرس_تراكينج_كور_فيرتيكال_ادفيكتيون": "wam2layers.tracking.core.vertical_advection",
    "وام_2_ليرس_تراكينج_كور_فيرتيكال_ديسبيرسيون": "wam2layers.tracking.core.vertical_dispersion",
    "وام_2_ليرس_تراكينج_كور_كالكولات_فز": "wam2layers.tracking.core.calculate_fz",
    "وام_2_ليرس_تراكينج_كور_هوريزونتال_ادفيكتيون": "wam2layers.tracking.core.horizontal_advection",
    "وام_2_ليرس_تراكينج_يو_أضف_وقت_باوندس": "wam2layers.tracking.io.add_time_bounds",
    "وام_2_ليرس_تراكينج_يو_اقرأ_ور_إعادة_محاولة": "wam2layers.tracking.io.read_or_retry",
    "وام_2_ليرس_تراكينج_يو_اكتب_اوتبوت": "wam2layers.tracking.io.write_output",
    "وام_2_ليرس_تراكينج_يو_اوتبوت_مسار": "wam2layers.tracking.io.output_path",
    "وام_2_ليرس_تراكينج_يو_جلب_مين_اترس": "wam2layers.tracking.io.get_main_attrs",
    "وام_2_ليرس_تراكينج_يو_حمّل_بيانات": "wam2layers.tracking.io.load_data",
    "وام_2_ليرس_تراكينج_يو_حمّل_تاجينج_ريجيون": "wam2layers.tracking.io.load_tagging_region",
    "وام_2_ليرس_تراكينج_يو_حمّل_شريحة": "wam2layers.tracking.io.load_slice",
    "وام_2_ليرس_تراكينج_يو_سيليكت_سوبدومين": "wam2layers.tracking.io.select_subdomain",
    "وام_2_ليرس_تراكينج_يو_فولي_حمّل_اند_ديتاتش": "wam2layers.tracking.io.fully_load_and_detach",
    "وام_2_ليرس_تراكينج_يو_ينبوت_مسار": "wam2layers.tracking.io.input_path",
    "وام_2_ليرس_دونلود_إنشاء_تارجيت_ديريكتوري": "wam2layers.download.create_target_directory",
    "وام_2_ليرس_دونلود_بارس_دوي": "wam2layers.download.parse_doi",
    "وام_2_ليرس_دونلود_بريبروسيسيد_جلب_فيلينام": "wam2layers.download_preprocessed.get_filename",
    "وام_2_ليرس_دونلود_بريبروسيسيد_دونلود_داب_4": "wam2layers.download_preprocessed.download_dap4",
    "وام_2_ليرس_دونلود_بريبروسيسيد_دونلود_فروم_إعداد": "wam2layers.download_preprocessed.download_from_config",
    "وام_2_ليرس_دونلود_بريبروسيسيد_دونلود_هتب": "wam2layers.download_preprocessed.download_http",
    "وام_2_ليرس_دونلود_جلب_4_تو_فيليس": "wam2layers.download.get_4tu_files",
    "وام_2_ليرس_دونلود_جلب_4_تو_كاتالوج": "wam2layers.download.get_4tu_catalog",
    "وام_2_ليرس_دونلود_جلب_4_تو_يد": "wam2layers.download.get_4tu_id",
    "وام_2_ليرس_دونلود_دونلود": "wam2layers.download.download",
    "وام_2_ليرس_دونلود_دونلود_فروم_4_تو": "wam2layers.download.download_from_4tu",
    "وام_2_ليرس_دونلود_دونلود_فروم_دوي": "wam2layers.download.download_from_doi",
    "وام_2_ليرس_كلي_جلب_وام_فيرسيون": "wam2layers.cli.get_wam_version",
    "وام_2_ليرس_كلي_سيتوب_تسجيل": "wam2layers.cli.setup_logging",
    "وام_2_ليرس_وتيلس_بروفيلينج_بروجريس_تراكير": "wam2layers.utils.profiling.ProgressTracker",
    "وام_2_ليرس_وتيلس_بروفيلينج_بروجريس_تراكير_برينت_بروجريس": "wam2layers.utils.profiling.ProgressTracker.print_progress",
    "وام_2_ليرس_وتيلس_بروفيلينج_بروجريس_تراكير_تراك_ستابيليتي_كوريكتيون": "wam2layers.utils.profiling.ProgressTracker.track_stability_correction",
    "وام_2_ليرس_وتيلس_بروفيلينج_بروجريس_تراكير_ستور_ينتيرميديات_ستاتيس": "wam2layers.utils.profiling.ProgressTracker.store_intermediate_states",
    "وام_2_ليرس_وتيلس_بروفيلينج_بروفيلير": "wam2layers.utils.profiling.Profiler",
    "وام_2_ليرس_وتيلس_جريد_تدرّج_كس": "wam2layers.utils.grid.stagger_x",
    "وام_2_ليرس_وتيلس_جريد_تدرّج_ي": "wam2layers.utils.grid.stagger_y",
    "وام_2_ليرس_وتيلس_جريد_جلب_باونداري": "wam2layers.utils.grid.get_boundary",
    "وام_2_ليرس_وتيلس_جريد_جلب_جريد_معلومات": "wam2layers.utils.grid.get_grid_info",
    "وام_2_ليرس_وتيلس_شابيفيل_ماسك_إنشاء_ماسك": "wam2layers.utils.shapefile_mask.create_mask",
    "وام_2_ليرس_وتيلس_شابيفيل_ماسك_جينيرات_بوكسيس": "wam2layers.utils.shapefile_mask.generate_boxes",
    "وام_2_ليرس_وتيلس_شابيفيل_ماسك_حمّل_شابيفيل": "wam2layers.utils.shapefile_mask.load_shapefile",
    "وام_2_ليرس_وتيلس_شابيفيل_ماسك_ريسولوتيون": "wam2layers.utils.shapefile_mask.Resolution",
    "وام_2_ليرس_وتيلس_شابيفيل_ماسك_ينسور_مونوتونيك": "wam2layers.utils.shapefile_mask.ensure_monotonic",
    "وام_2_ليرس_وتيلس_شابيفيل_ماسك_ينفير_ريسولوتيون": "wam2layers.utils.shapefile_mask.infer_resolution",
    "وام_2_ليرس_وتيلس_كاليندار_تيمبلات_إلى_فيليس": "wam2layers.utils.calendar.template_to_files",
    "وام_2_ليرس_وتيلس_كاليندار_جلب_كاليندار_نوع": "wam2layers.utils.calendar.get_calendar_type",
    "وام_2_ليرس_وتيلس_كاليندار_راوند_كفتيم": "wam2layers.utils.calendar.round_cftime",
    "وام_2_ليرس_وتيلس_كاليندار_سوبكلاس_كفتيم": "wam2layers.utils.calendar.subclass_cftime",
    "وام_2_ليرس_وتيلس_كاليندار_فاليدات_كاليندار_نوع": "wam2layers.utils.calendar.validate_calendar_type",
    "وام_2_ليرس_وتيلس_كاليندار_فيكس_ديبريكاتيد_فريكوينسي": "wam2layers.utils.calendar.fix_deprecated_frequency",
    "وام_2_ليرس_وتيلس_كاليندار_كفتيم_فروم_تيميستامب": "wam2layers.utils.calendar.cftime_from_timestamp",
    "وام_2_ليرس_وتيلس_كاليندار_كفتيم_فروم_يسو": "wam2layers.utils.calendar.cftime_from_iso",
    "وام_2_ليرس_وتيلس_كاليندار_يملك_كفتيم": "wam2layers.utils.calendar.has_cftime",
}

WAM2LAYERS_CONSTS = {
    "وام_2_ليرس_اناليسيس_فيسواليزاتيون_ميسينج_كارتوبي_MSG": "wam2layers.analysis.visualization.MISSING_CARTOPY_MSG",
    "وام_2_ليرس_بريبروسيسينج_كميب_لاتينت_HEAT": "wam2layers.preprocessing.cmip.LATENT_HEAT",
    "وام_2_ليرس_دونلود_بريبروسيسيد_يندبوينت_DAP4": "wam2layers.download_preprocessed.ENDPOINT_DAP4",
    "وام_2_ليرس_دونلود_بريبروسيسيد_يندبوينت_HTTP": "wam2layers.download_preprocessed.ENDPOINT_HTTP",
    "وام_2_ليرس_وتيلس_كاليندار_TYPE_تشيكينج": "wam2layers.utils.calendar.TYPE_CHECKING",
}

IMPORT_MODULES = ['wam2layers', 'wam2layers.analysis.checks', 'wam2layers.analysis.visualization', 'wam2layers.cli', 'wam2layers.config', 'wam2layers.download', 'wam2layers.download_preprocessed', 'wam2layers.preprocessing.arco', 'wam2layers.preprocessing.cmip', 'wam2layers.preprocessing.era5', 'wam2layers.preprocessing.input_validation', 'wam2layers.preprocessing.pressure_levels', 'wam2layers.preprocessing.shared', 'wam2layers.preprocessing.utils', 'wam2layers.preprocessing.xarray_append', 'wam2layers.tracking.backtrack', 'wam2layers.tracking.core', 'wam2layers.tracking.forwardtrack', 'wam2layers.tracking.io', 'wam2layers.tracking.shared', 'wam2layers.utils.calendar', 'wam2layers.utils.grid', 'wam2layers.utils.profiling', 'wam2layers.utils.shapefile_mask']
IMPORT_CHECK = r"(?<![\w.])(?:wam2layers)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WAM2LAYERS_HELP = [
    "# wam2layers - مكتبة wam2layers للغة APL",
]

_WAM2LAYERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wam2layers_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WAM2LAYERS_CONSTS:
        return WAM2LAYERS_CONSTS[word]
    if word in WAM2LAYERS_FUNCS:
        return WAM2LAYERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WAM2LAYERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WAM2LAYERS_TOKEN.sub(_wam2layers_replace, text)
