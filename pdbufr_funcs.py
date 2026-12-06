"""مولّد تلقائياً — مكتبة pdbufr لـ APL.

مكتبة pdbufr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pdbufr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PDBUFR_FUNCS = {
    "بدبوفر_بوفر_اقرأ_اقرأ_بوفر": "pdbufr.bufr_read.read_bufr",
    "بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير": "pdbufr.readers.tropical_cyclone.TropicalCycloneReader",
    "بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير_ادجوست_داتافرام": "pdbufr.readers.tropical_cyclone.TropicalCycloneReader.adjust_dataframe",
    "بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير_اقرأ_سوبسيت": "pdbufr.readers.tropical_cyclone.TropicalCycloneReader.read_subset",
    "بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير_اقرأ_ميساج": "pdbufr.readers.tropical_cyclone.TropicalCycloneReader.read_message",
    "بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير_بارس_كولومنس": "pdbufr.readers.tropical_cyclone.TropicalCycloneReader.parse_columns",
    "بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير_تشيك_فيلتيرس": "pdbufr.readers.tropical_cyclone.TropicalCycloneReader.check_filters",
    "بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير_جلب_ساورك_ونيتس": "pdbufr.readers.tropical_cyclone.TropicalCycloneReader.get_source_units",
    "بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير_صفّي_هيدير": "pdbufr.readers.tropical_cyclone.TropicalCycloneReader.filter_header",
    "بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير_طابق": "pdbufr.readers.tropical_cyclone.TropicalCycloneReader.match",
    "بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير_كونفيرت_ونيتس": "pdbufr.readers.tropical_cyclone.TropicalCycloneReader.convert_units",
    "بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير_ماك_ستورم": "pdbufr.readers.tropical_cyclone.TropicalCycloneReader.make_storm",
    "بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير_والك_سوبسيت": "pdbufr.readers.tropical_cyclone.TropicalCycloneReader.walk_subset",
    "بدبوفر_ريديرس_تيمب_بريسور_ليفيل_اكسيسور": "pdbufr.readers.temp.PressureLevelAccessor",
    "بدبوفر_ريديرس_تيمب_بريسور_ليفيل_اكسيسور_كوليكت": "pdbufr.readers.temp.PressureLevelAccessor.collect",
    "بدبوفر_ريديرس_تيمب_بريسور_ليفيل_اكسيسور_يمبتي_نتيجة": "pdbufr.readers.temp.PressureLevelAccessor.empty_result",
    "بدبوفر_ريديرس_تيمب_تيمب_اكسيسور_ماناجير_ذاكرة_مؤقتة": "pdbufr.readers.temp.TempAccessorManagerCache",
    "بدبوفر_ريديرس_تيمب_تيمب_اكسيسور_ماناجير_ذاكرة_مؤقتة_ماك": "pdbufr.readers.temp.TempAccessorManagerCache.make",
    "بدبوفر_ريديرس_تيمب_تيمب_ريدير": "pdbufr.readers.temp.TempReader",
    "بدبوفر_ريديرس_تيمب_تيمب_ريدير_ادجوست_داتافرام": "pdbufr.readers.temp.TempReader.adjust_dataframe",
    "بدبوفر_ريديرس_تيمب_تيمب_ريدير_اقرأ_ميساج": "pdbufr.readers.temp.TempReader.read_message",
    "بدبوفر_ريديرس_تيمب_تيمب_ريدير_جلب_وبير_اكسيسور": "pdbufr.readers.temp.TempReader.get_upper_accessor",
    "بدبوفر_ريديرس_تيمب_تيمب_ريدير_صفّي_هيدير": "pdbufr.readers.temp.TempReader.filter_header",
    "بدبوفر_ريديرس_تيمب_وفسيت_بريسور_ليفيل_اكسيسور": "pdbufr.readers.temp.OffsetPressureLevelAccessor",
    "بدبوفر_ريديرس_تيمب_وفسيت_بريسور_ليفيل_اكسيسور_بارس_كوليكتيد": "pdbufr.readers.temp.OffsetPressureLevelAccessor.parse_collected",
    "بدبوفر_ريديرس_تيمب_وفسيت_بريسور_ليفيل_اكسيسور_كوليكت": "pdbufr.readers.temp.OffsetPressureLevelAccessor.collect",
    "بدبوفر_ريديرس_جينيريك_أضف_كومبوتيد_مفاتيح": "pdbufr.readers.generic.add_computed_keys",
    "بدبوفر_ريديرس_جينيريك_تدفق_بوفر": "pdbufr.readers.generic.stream_bufr",
    "بدبوفر_ريديرس_جينيريك_تيست_كومبوتيد_مفاتيح": "pdbufr.readers.generic.test_computed_keys",
    "بدبوفر_ريديرس_جينيريك_جينيريك_ريدير": "pdbufr.readers.generic.GenericReader",
    "بدبوفر_ريديرس_جينيريك_جينيريك_ريدير_ادجوست_داتافرام": "pdbufr.readers.generic.GenericReader.adjust_dataframe",
    "بدبوفر_ريديرس_جينيريك_جينيريك_ريدير_اقرأ_ريكوردس": "pdbufr.readers.generic.GenericReader.read_records",
    "بدبوفر_ريديرس_جينيريك_يكستراكت_وبسيرفاتيونس": "pdbufr.readers.generic.extract_observations",
    "بدبوفر_ريديرس_جيوبوت_جيوبوتينتيال_هاندلير": "pdbufr.readers.geopot.GeopotentialHandler",
    "بدبوفر_ريديرس_جيوبوت_كومبوت_ز": "pdbufr.readers.geopot.compute_z",
    "بدبوفر_ريديرس_جيوبوت_كومبوت_زه": "pdbufr.readers.geopot.compute_zh",
    "بدبوفر_ريديرس_ريدير": "pdbufr.readers.Reader",
    "بدبوفر_ريديرس_ريدير_ادجوست_داتافرام": "pdbufr.readers.Reader.adjust_dataframe",
    "بدبوفر_ريديرس_ريدير_اقرأ_ريكوردس": "pdbufr.readers.Reader.read_records",
    "بدبوفر_ريديرس_ريدير_ماكير": "pdbufr.readers.ReaderMaker",
    "بدبوفر_ريديرس_ريدير_ماكير_جلب": "pdbufr.readers.ReaderMaker.get",
    "بدبوفر_ريديرس_ريدير_يكسيكوت": "pdbufr.readers.Reader.execute",
    "بدبوفر_ريديرس_سينوب_Q_2_م_اكسيسور": "pdbufr.readers.synop.Q2mAccessor",
    "بدبوفر_ريديرس_سينوب_RHU_2_م_اكسيسور": "pdbufr.readers.synop.RHU2mAccessor",
    "بدبوفر_ريديرس_سينوب_TWB_2_م_اكسيسور": "pdbufr.readers.synop.TWB2mAccessor",
    "بدبوفر_ريديرس_سينوب_T_2_م_اكسيسور": "pdbufr.readers.synop.T2mAccessor",
    "بدبوفر_ريديرس_سينوب_أدنى_T_اكسيسور": "pdbufr.readers.synop.MinTAccessor",
    "بدبوفر_ريديرس_سينوب_أقصى_T_اكسيسور": "pdbufr.readers.synop.MaxTAccessor",
    "بدبوفر_ريديرس_سينوب_إجمالي_بريسيب_اكسيسور": "pdbufr.readers.synop.TotalPrecipAccessor",
    "بدبوفر_ريديرس_سينوب_إجمالي_سونشين_اكسيسور": "pdbufr.readers.synop.TotalSunshineAccessor",
    "بدبوفر_ريديرس_سينوب_باست_ويثير_اكسيسور": "pdbufr.readers.synop.PastWeatherAccessor",
    "بدبوفر_ريديرس_سينوب_بريسور_اكسيسور": "pdbufr.readers.synop.PressureAccessor",
    "بدبوفر_ريديرس_سينوب_بريسور_تشانج_اكسيسور": "pdbufr.readers.synop.PressureChangeAccessor",
    "بدبوفر_ريديرس_سينوب_بريسينت_ويثير_اكسيسور": "pdbufr.readers.synop.PresentWeatherAccessor",
    "بدبوفر_ريديرس_سينوب_تد_2_م_اكسيسور": "pdbufr.readers.synop.Td2mAccessor",
    "بدبوفر_ريديرس_سينوب_جلوبال_سولار_رادياتيون_اكسيسور": "pdbufr.readers.synop.GlobalSolarRadiationAccessor",
    "بدبوفر_ريديرس_سينوب_ديريكت_سولار_رادياتيون_اكسيسور": "pdbufr.readers.synop.DirectSolarRadiationAccessor",
    "بدبوفر_ريديرس_سينوب_ديفوس_سولار_رادياتيون_اكسيسور": "pdbufr.readers.synop.DiffuseSolarRadiationAccessor",
    "بدبوفر_ريديرس_سينوب_سنو_ديبث_اكسيسور": "pdbufr.readers.synop.SnowDepthAccessor",
    "بدبوفر_ريديرس_سينوب_سينوب_اكسيسور_ماناجير_ذاكرة_مؤقتة": "pdbufr.readers.synop.SynopAccessorManagerCache",
    "بدبوفر_ريديرس_سينوب_سينوب_اكسيسور_ماناجير_ذاكرة_مؤقتة_ماك": "pdbufr.readers.synop.SynopAccessorManagerCache.make",
    "بدبوفر_ريديرس_سينوب_سينوب_ريدير": "pdbufr.readers.synop.SynopReader",
    "بدبوفر_ريديرس_سينوب_سينوب_ريدير_ادجوست_داتافرام": "pdbufr.readers.synop.SynopReader.adjust_dataframe",
    "بدبوفر_ريديرس_سينوب_سينوب_ريدير_اقرأ_ميساج": "pdbufr.readers.synop.SynopReader.read_message",
    "بدبوفر_ريديرس_سينوب_سينوب_ريدير_ريوردير_كولومنس": "pdbufr.readers.synop.SynopReader.reorder_columns",
    "بدبوفر_ريديرس_سينوب_سينوب_ريدير_صفّي_هيدير": "pdbufr.readers.synop.SynopReader.filter_header",
    "بدبوفر_ريديرس_سينوب_شورت_واف_رادياتيون_اكسيسور": "pdbufr.readers.synop.ShortWaveRadiationAccessor",
    "بدبوفر_ريديرس_سينوب_كلاود_أساس_لويست_اكسيسور": "pdbufr.readers.synop.CloudBaseLowestAccessor",
    "بدبوفر_ريديرس_سينوب_كلاود_أساس_لويست_اكسيسور_يكستراكت": "pdbufr.readers.synop.CloudBaseLowestAccessor.extract",
    "بدبوفر_ريديرس_سينوب_كلاود_اماونت_نه_اكسيسور": "pdbufr.readers.synop.CloudAmountNhAccessor",
    "بدبوفر_ريديرس_سينوب_كلاود_اماونت_نه_اكسيسور_يكستراكت": "pdbufr.readers.synop.CloudAmountNhAccessor.extract",
    "بدبوفر_ريديرس_سينوب_كلاود_سوماري_اكسيسور": "pdbufr.readers.synop.CloudSummaryAccessor",
    "بدبوفر_ريديرس_سينوب_كلاود_سوماري_اكسيسور_كوليكت": "pdbufr.readers.synop.CloudSummaryAccessor.collect",
    "بدبوفر_ريديرس_سينوب_كلاود_سوماري_اكسيسور_يكستراكت": "pdbufr.readers.synop.CloudSummaryAccessor.extract",
    "بدبوفر_ريديرس_سينوب_كلاود_سوماري_اكسيسور_يمبتي_نتيجة": "pdbufr.readers.synop.CloudSummaryAccessor.empty_result",
    "بدبوفر_ريديرس_سينوب_كلاود_كوفير_اكسيسور": "pdbufr.readers.synop.CloudCoverAccessor",
    "بدبوفر_ريديرس_سينوب_كلاود_كوفير_اكسيسور_كوليكت": "pdbufr.readers.synop.CloudCoverAccessor.collect",
    "بدبوفر_ريديرس_سينوب_كلاود_نوع_اكسيسور": "pdbufr.readers.synop.CloudTypeAccessor",
    "بدبوفر_ريديرس_سينوب_كلاود_نوع_اكسيسور_يكستراكت": "pdbufr.readers.synop.CloudTypeAccessor.extract",
    "بدبوفر_ريديرس_سينوب_كلاود_نوع_لو_اكسيسور": "pdbufr.readers.synop.CloudTypeLowAccessor",
    "بدبوفر_ريديرس_سينوب_كلاود_نوع_ميدل_اكسيسور": "pdbufr.readers.synop.CloudTypeMiddleAccessor",
    "بدبوفر_ريديرس_سينوب_كلاود_نوع_هيغ_اكسيسور": "pdbufr.readers.synop.CloudTypeHighAccessor",
    "بدبوفر_ريديرس_سينوب_لونج_واف_رادياتيون_اكسيسور": "pdbufr.readers.synop.LongWaveRadiationAccessor",
    "بدبوفر_ريديرس_سينوب_مسلب_اكسيسور": "pdbufr.readers.synop.MslpAccessor",
    "بدبوفر_ريديرس_سينوب_نيت_رادياتيون_اكسيسور": "pdbufr.readers.synop.NetRadiationAccessor",
    "بدبوفر_ريديرس_سينوب_هوريزونتال_فيسيبيليتي_اكسيسور": "pdbufr.readers.synop.HorizontalVisibilityAccessor",
    "بدبوفر_ريديرس_سينوب_ويند_10_م_اكسيسور": "pdbufr.readers.synop.Wind10mAccessor",
    "بدبوفر_ريديرس_سينوب_ويند_10_م_دير_اكسيسور": "pdbufr.readers.synop.Wind10mDirAccessor",
    "بدبوفر_ريديرس_سينوب_ويند_10_م_سبيد_اكسيسور": "pdbufr.readers.synop.Wind10mSpeedAccessor",
    "بدبوفر_ريديرس_سينوب_ويند_جوست_اكسيسور": "pdbufr.readers.synop.WindGustAccessor",
    "بدبوفر_ريديرس_سينوب_ويند_جوست_دير_اكسيسور": "pdbufr.readers.synop.WindGustDirAccessor",
    "بدبوفر_ريديرس_سينوب_ويند_جوست_سبيد_اكسيسور": "pdbufr.readers.synop.WindGustSpeedAccessor",
    "بدبوفر_ريديرس_فلات_بلوك_يكستراكت_بلوكس": "pdbufr.readers.flat.block.extract_blocks",
    "بدبوفر_ريديرس_فلات_بلوك_يكستراكت_بلوكس_ستاندارد": "pdbufr.readers.flat.block.extract_blocks_standard",
    "بدبوفر_ريديرس_فلات_بلوك_يكستراكت_بلوكس_كومبريسيد": "pdbufr.readers.flat.block.extract_blocks_compressed",
    "بدبوفر_ريديرس_فلات_بلوك_يكستراكت_بلوكس_ونكومبريسيد": "pdbufr.readers.flat.block.extract_blocks_uncompressed",
    "بدبوفر_ريديرس_فلات_فلات_ريدير": "pdbufr.readers.flat.FlatReader",
    "بدبوفر_ريديرس_فلات_فلات_ريدير_ادجوست_داتافرام": "pdbufr.readers.flat.FlatReader.adjust_dataframe",
    "بدبوفر_ريديرس_فلات_فلات_ريدير_اقرأ_بلوكس": "pdbufr.readers.flat.FlatReader.read_blocks",
    "بدبوفر_ريديرس_فلات_فلات_ريدير_اقرأ_ريكوردس": "pdbufr.readers.flat.FlatReader.read_records",
    "بدبوفر_ريديرس_فلات_فلات_ريدير_اقرأ_مفاتيح": "pdbufr.readers.flat.FlatReader.read_keys",
    "بدبوفر_ريديرس_فلات_فلات_ريدير_بريبار_ريكويريد_كولومنس": "pdbufr.readers.flat.FlatReader.prepare_required_columns",
    "بدبوفر_ريديرس_فلات_فلات_ريدير_يكسيكوت": "pdbufr.readers.flat.FlatReader.execute",
    "بدبوفر_ريديرس_فلات_كولومن_أساس_كولومن": "pdbufr.readers.flat.column.BaseColumn",
    "بدبوفر_ريديرس_فلات_كولومن_أساس_كولومن_جلب_قيمة": "pdbufr.readers.flat.column.BaseColumn.get_value",
    "بدبوفر_ريديرس_فلات_كولومن_إنشاء_صفّي": "pdbufr.readers.flat.column.create_filter",
    "بدبوفر_ريديرس_فلات_كولومن_إنشاء_كولومن": "pdbufr.readers.flat.column.create_column",
    "بدبوفر_ريديرس_فلات_كولومن_راو_مفتاح_صفّي": "pdbufr.readers.flat.column.RawKeyFilter",
    "بدبوفر_ريديرس_فلات_كولومن_راو_مفتاح_صفّي_طابق_اكسيسور": "pdbufr.readers.flat.column.RawKeyFilter.match_accessor",
    "بدبوفر_ريديرس_فلات_كولومن_سيمبل_كولومن": "pdbufr.readers.flat.column.SimpleColumn",
    "بدبوفر_ريديرس_فلات_كولومن_سيمبل_كولومن_جلب_قيمة": "pdbufr.readers.flat.column.SimpleColumn.get_value",
    "بدبوفر_ريديرس_فلات_كولومن_كومبوتيد_كولومن": "pdbufr.readers.flat.column.ComputedColumn",
    "بدبوفر_ريديرس_فلات_كولومن_كومبوتيد_كولومن_جلب_قيمة": "pdbufr.readers.flat.column.ComputedColumn.get_value",
    "بدبوفر_ريديرس_فلات_كولومن_كومبوتيد_كولومن_جلب_قيمة_اري": "pdbufr.readers.flat.column.ComputedColumn.get_value_array",
    "بدبوفر_ريديرس_فلات_كولومن_كومبوتيد_مفتاح_صفّي": "pdbufr.readers.flat.column.ComputedKeyFilter",
    "بدبوفر_ريديرس_فلات_كولومن_كومبوتيد_مفتاح_صفّي_طابق_اكسيسور": "pdbufr.readers.flat.column.ComputedKeyFilter.match_accessor",
    "بدبوفر_ريديرس_فلات_كولومن_مولتي_رانك_كولومن": "pdbufr.readers.flat.column.MultiRankColumn",
    "بدبوفر_ريديرس_فلات_كولومن_مولتي_رانك_كولومن_جلب_رانكيد_عناصر": "pdbufr.readers.flat.column.MultiRankColumn.get_ranked_items",
    "بدبوفر_ريديرس_فلات_كولومن_مولتي_رانك_كولومن_جلب_قيمة": "pdbufr.readers.flat.column.MultiRankColumn.get_value",
    "بدبوفر_ريديرس_فلات_كولومن_مولتي_رانك_كولومن_رانكيد_ناميس": "pdbufr.readers.flat.column.MultiRankColumn.ranked_names",
    "بدبوفر_ريديرس_فلات_كولومن_هيغ_ليفيل_صفّي": "pdbufr.readers.flat.column.HighLevelFilter",
    "بدبوفر_ريديرس_فلات_كولومن_هيغ_ليفيل_صفّي_طابق": "pdbufr.readers.flat.column.HighLevelFilter.match",
    "بدبوفر_ريديرس_فلات_كولومن_هيغ_ليفيل_صفّي_طابق_اكسيسور": "pdbufr.readers.flat.column.HighLevelFilter.match_accessor",
    "بدبوفر_ريديرس_فلات_كومبريسيد_كومبريسيد_قيمة_ذاكرة_مؤقتة": "pdbufr.readers.flat.compressed.CompressedValueCache",
    "بدبوفر_ريديرس_فلات_كومبريسيد_كومبريسيد_قيمة_ذاكرة_مؤقتة_جلب": "pdbufr.readers.flat.compressed.CompressedValueCache.get",
    "بدبوفر_ريديرس_فلات_كومبريسيد_كومبريسيد_قيمة_ذاكرة_مؤقتة_جلب_كل_سوبسيتس": "pdbufr.readers.flat.compressed.CompressedValueCache.get_all_subsets",
    "بدبوفر_ريديرس_فلات_كومبريسيد_كومبريسيد_قيمة_ذاكرة_مؤقتة_جلب_كل_سوبسيتس_راو": "pdbufr.readers.flat.compressed.CompressedValueCache.get_all_subsets_raw",
    "بدبوفر_ريديرس_فلات_كومبريسيد_كومبريسيد_قيمة_ذاكرة_مؤقتة_جلب_كل_سوبسيتس_مولتي": "pdbufr.readers.flat.compressed.CompressedValueCache.get_all_subsets_multi",
    "بدبوفر_ريديرس_فلات_كومبريسيد_كومبريسيد_قيمة_ذاكرة_مؤقتة_جلب_كل_سوبسيتس_مولتي_راو": "pdbufr.readers.flat.compressed.CompressedValueCache.get_all_subsets_multi_raw",
    "بدبوفر_ريديرس_فلات_كومبريسيد_كومبريسيد_قيمة_ذاكرة_مؤقتة_جلب_مولتي_رانك_قيمة": "pdbufr.readers.flat.compressed.CompressedValueCache.get_multi_rank_value",
    "بدبوفر_ريديرس_فلات_مفتاح_يكستراكت_مفاتيح": "pdbufr.readers.flat.key.extract_keys",
    "بدبوفر_ريديرس_فلات_مفتاح_يكستراكت_مفاتيح_ستاندارد": "pdbufr.readers.flat.key.extract_keys_standard",
    "بدبوفر_ريديرس_فلات_مفتاح_يكستراكت_مفاتيح_كومبريسيد": "pdbufr.readers.flat.key.extract_keys_compressed",
    "بدبوفر_ريديرس_فلات_مفتاح_يكستراكت_مفاتيح_ونكومبريسيد": "pdbufr.readers.flat.key.extract_keys_uncompressed",
    "بدبوفر_ريديرس_فلات_ميسينج_كونفيرت_ميسينج": "pdbufr.readers.flat.missing.convert_missing",
    "بدبوفر_ريديرس_فلات_ميسينج_كونفيرت_ميسينج_سكالار": "pdbufr.readers.flat.missing.convert_missing_scalar",
    "بدبوفر_ريديرس_فلات_هيدير_بوفر_هيدير": "pdbufr.readers.flat.header.BufrHeader",
    "بدبوفر_ريديرس_فلات_هيدير_بوفر_هيدير_آخر_مفتاح": "pdbufr.readers.flat.header.BufrHeader.last_key",
    "بدبوفر_ريديرس_فلات_هيدير_بوفر_هيدير_بويلد_مفاتيح": "pdbufr.readers.flat.header.BufrHeader.build_keys",
    "بدبوفر_ريديرس_فلات_هيدير_بوفر_هيدير_بويلد_مفاتيح_فروم_ميساج_مفاتيح": "pdbufr.readers.flat.header.BufrHeader.build_keys_from_message_keys",
    "بدبوفر_ريديرس_فلات_هيدير_بوفر_هيدير_رانكيد_مفاتيح_ار_بيانات": "pdbufr.readers.flat.header.BufrHeader.ranked_keys_are_data",
    "بدبوفر_ريديرس_فلات_هيدير_بوفر_هيدير_طابق_فيلتيرس": "pdbufr.readers.flat.header.BufrHeader.match_filters",
    "بدبوفر_ريديرس_فلات_هيدير_بوفر_هيدير_فيلتيرس_قيم": "pdbufr.readers.flat.header.BufrHeader.filters_values",
    "بدبوفر_ريديرس_فلات_هيدير_بوفر_هيدير_قيم": "pdbufr.readers.flat.header.BufrHeader.values",
    "بدبوفر_ريديرس_فلات_هيدير_بوفر_هيدير_كولومنس_قيم": "pdbufr.readers.flat.header.BufrHeader.columns_values",
    "بدبوفر_ريديرس_فلات_ونكومبريسيد_ريف_رانك": "pdbufr.readers.flat.uncompressed.RefRank",
    "بدبوفر_ريديرس_فلات_ونكومبريسيد_ريف_رانك_ريسيت": "pdbufr.readers.flat.uncompressed.RefRank.reset",
    "بدبوفر_ريديرس_فلات_ونكومبريسيد_ريف_رانك_ضبط": "pdbufr.readers.flat.uncompressed.RefRank.set",
    "بدبوفر_ريديرس_فلات_ونكومبريسيد_ونكومبريسيد_بوفر_مفتاح": "pdbufr.readers.flat.uncompressed.UncompressedBufrKey",
    "بدبوفر_ريديرس_فلات_ونكومبريسيد_ونكومبريسيد_بوفر_مفتاح_ريرانك": "pdbufr.readers.flat.uncompressed.UncompressedBufrKey.rerank",
    "بدبوفر_ريديرس_فلات_ونكومبريسيد_ونكومبريسيد_بوفر_مفتاح_فروم_مفتاح": "pdbufr.readers.flat.uncompressed.UncompressedBufrKey.from_key",
    "بدبوفر_ريديرس_فلات_ونكومبريسيد_ونكومبريسيد_يكستراكتور": "pdbufr.readers.flat.uncompressed.UncompressedExtractor",
    "بدبوفر_ريديرس_فلات_ونكومبريسيد_ونكومبريسيد_يكستراكتور_بروسيس_مفتاح": "pdbufr.readers.flat.uncompressed.UncompressedExtractor.process_key",
    "بدبوفر_ريديرس_فلات_ونكومبريسيد_ونكومبريسيد_يكستراكتور_جينيرات_سوبسيت_نتيجة": "pdbufr.readers.flat.uncompressed.UncompressedExtractor.generate_subset_result",
    "بدبوفر_ريديرس_فلات_ونكومبريسيد_ونكومبريسيد_يكستراكتور_كل": "pdbufr.readers.flat.uncompressed.UncompressedExtractorAll",
    "بدبوفر_ريديرس_فلات_ونكومبريسيد_ونكومبريسيد_يكستراكتور_كل_بروسيس_مفتاح": "pdbufr.readers.flat.uncompressed.UncompressedExtractorAll.process_key",
    "بدبوفر_ريديرس_فلات_ونكومبريسيد_ونكومبريسيد_يكستراكتور_كل_جينيرات_سوبسيت_نتيجة": "pdbufr.readers.flat.uncompressed.UncompressedExtractorAll.generate_subset_result",
    "بدبوفر_ريديرس_فلات_ونكومبريسيد_ونكومبريسيد_يكستراكتور_كل_يكستراكت": "pdbufr.readers.flat.uncompressed.UncompressedExtractorAll.extract",
    "بدبوفر_ريديرس_فلات_ونكومبريسيد_ونكومبريسيد_يكستراكتور_يكستراكت": "pdbufr.readers.flat.uncompressed.UncompressedExtractor.extract",
    "بدبوفر_ريديرس_كوستوم_ستاتيون_ريدير": "pdbufr.readers.custom.StationReader",
    "بدبوفر_ريديرس_كوستوم_ستاتيون_ريدير_ماك_ماناجير": "pdbufr.readers.custom.StationReader.make_manager",
    "بدبوفر_ريديرس_كوستوم_كوستوم_ريدير": "pdbufr.readers.custom.CustomReader",
    "بدبوفر_ريديرس_كوستوم_كوستوم_ريدير_إنشاء_فيلتيرس": "pdbufr.readers.custom.CustomReader.create_filters",
    "بدبوفر_ريديرس_كوستوم_كوستوم_ريدير_إنشاء_ونيتس_كونفيرتير": "pdbufr.readers.custom.CustomReader.create_units_converter",
    "بدبوفر_ريديرس_كوستوم_كوستوم_ريدير_ادجوست_داتافرام": "pdbufr.readers.custom.CustomReader.adjust_dataframe",
    "بدبوفر_ريديرس_كوستوم_كوستوم_ريدير_اقرأ_ريكوردس": "pdbufr.readers.custom.CustomReader.read_records",
    "بدبوفر_ريديرس_كوستوم_كوستوم_ريدير_اقرأ_ميساج": "pdbufr.readers.custom.CustomReader.read_message",
    "بدبوفر_ريديرس_كوستوم_كوستوم_ريدير_جلب_فيلتيريد_مفاتيح": "pdbufr.readers.custom.CustomReader.get_filtered_keys",
    "بدبوفر_ريديرس_كوستوم_كوستوم_ريدير_صفّي_هيدير": "pdbufr.readers.custom.CustomReader.filter_header",
    "بدبوفر_هيغ_ليفيل_بوفر_بوفر_بوفر_كود_هل_كورد": "pdbufr.high_level_bufr.bufr.bufr_code_is_coord",
    "بدبوفر_هيغ_ليفيل_بوفر_بوفر_بوفر_ملف": "pdbufr.high_level_bufr.bufr.BufrFile",
    "بدبوفر_هيغ_ليفيل_بوفر_بوفر_بوفر_ميساج": "pdbufr.high_level_bufr.bufr.BufrMessage",
    "بدبوفر_هيغ_ليفيل_بوفر_بوفر_بوفر_ميساج_انسخ_بيانات": "pdbufr.high_level_bufr.bufr.BufrMessage.copy_data",
    "بدبوفر_هيغ_ليفيل_بوفر_بوفر_بوفر_ميساج_باك": "pdbufr.high_level_bufr.bufr.BufrMessage.pack",
    "بدبوفر_هيغ_ليفيل_بوفر_بوفر_بوفر_ميساج_مفاتيح": "pdbufr.high_level_bufr.bufr.BufrMessage.keys",
    "بدبوفر_هيغ_ليفيل_بوفر_بوفر_بوفر_ميساج_هل_كورد": "pdbufr.high_level_bufr.bufr.BufrMessage.is_coord",
    "بدبوفر_هيغ_ليفيل_بوفر_بوفر_بوفر_ميساج_ونباك": "pdbufr.high_level_bufr.bufr.BufrMessage.unpack",
    "بدبوفر_هيغ_ليفيل_بوفر_كوديسفيل_كوديس_ملف": "pdbufr.high_level_bufr.codesfile.CodesFile",
    "بدبوفر_هيغ_ليفيل_بوفر_كوديسفيل_كوديس_ملف_أغلق": "pdbufr.high_level_bufr.codesfile.CodesFile.close",
    "بدبوفر_هيغ_ليفيل_بوفر_كوديسفيل_كوديس_ملف_التالي": "pdbufr.high_level_bufr.codesfile.CodesFile.next",
    "بدبوفر_هيغ_ليفيل_بوفر_كوديسميساج_ريس_كيرور": "pdbufr.high_level_bufr.codesmessage.raise_keyerror",
    "بدبوفر_هيغ_ليفيل_بوفر_كوديسميساج_كوديس_ميساج": "pdbufr.high_level_bufr.codesmessage.CodesMessage",
    "بدبوفر_هيغ_ليفيل_بوفر_كوديسميساج_كوديس_ميساج_أغلق": "pdbufr.high_level_bufr.codesmessage.CodesMessage.close",
    "بدبوفر_هيغ_ليفيل_بوفر_كوديسميساج_كوديس_ميساج_اكتب": "pdbufr.high_level_bufr.codesmessage.CodesMessage.write",
    "بدبوفر_هيغ_ليفيل_بوفر_كوديسميساج_كوديس_ميساج_جلب": "pdbufr.high_level_bufr.codesmessage.CodesMessage.get",
    "بدبوفر_هيغ_ليفيل_بوفر_كوديسميساج_كوديس_ميساج_حجم": "pdbufr.high_level_bufr.codesmessage.CodesMessage.size",
    "بدبوفر_هيغ_ليفيل_بوفر_كوديسميساج_كوديس_ميساج_عناصر": "pdbufr.high_level_bufr.codesmessage.CodesMessage.items",
    "بدبوفر_هيغ_ليفيل_بوفر_كوديسميساج_كوديس_ميساج_فرّغ": "pdbufr.high_level_bufr.codesmessage.CodesMessage.dump",
    "بدبوفر_هيغ_ليفيل_بوفر_كوديسميساج_كوديس_ميساج_مفاتيح": "pdbufr.high_level_bufr.codesmessage.CodesMessage.keys",
}

PDBUFR_CONSTS = {
    "بدبوفر_بوفر_اقرأ_TYPE_تشيكينج": "pdbufr.bufr_read.TYPE_CHECKING",
    "بدبوفر_ريديرس_تروبيكال_سيكلون_BUFR_هيدير_سينتر": "pdbufr.readers.tropical_cyclone.BUFR_HEADER_CENTRE",
    "بدبوفر_ريديرس_تروبيكال_سيكلون_DATA_SUB_كاتيجوري": "pdbufr.readers.tropical_cyclone.DATA_SUB_CATEGORY",
    "بدبوفر_ريديرس_تروبيكال_سيكلون_DATA_كاتيجوري": "pdbufr.readers.tropical_cyclone.DATA_CATEGORY",
    "بدبوفر_ريديرس_تروبيكال_سيكلون_راديوس_KEY": "pdbufr.readers.tropical_cyclone.RADIUS_KEY",
    "بدبوفر_ريديرس_تروبيكال_سيكلون_سيجنيفيكانك_MAX_WIND": "pdbufr.readers.tropical_cyclone.SIGNIFICANCE_MAX_WIND",
    "بدبوفر_ريديرس_تروبيكال_سيكلون_سيجنيفيكانك_وبسيرفيد": "pdbufr.readers.tropical_cyclone.SIGNIFICANCE_OBSERVED",
    "بدبوفر_ريديرس_جيوبوت_G": "pdbufr.readers.geopot.G",
    "بدبوفر_ريديرس_جيوبوت_Z": "pdbufr.readers.geopot.Z",
    "بدبوفر_ريديرس_جيوبوت_ZH": "pdbufr.readers.geopot.ZH",
    "بدبوفر_ريديرس_فلات_هيدير_بوفر_هيدير_LAST_هيدير_KEY": "pdbufr.readers.flat.header.BufrHeader.LAST_HEADER_KEY",
    "بدبوفر_ريديرس_فلات_هيدير_بوفر_هيدير_LOCAL_سيكتيون_FLAG": "pdbufr.readers.flat.header.BufrHeader.LOCAL_SECTION_FLAG",
    "بدبوفر_ريديرس_فلات_هيدير_ميسينج_LONG": "pdbufr.readers.flat.header.MISSING_LONG",
    "بدبوفر_ريديرس_فلات_هيدير_ميسينج_داوبل": "pdbufr.readers.flat.header.MISSING_DOUBLE",
}

IMPORT_MODULES = ['pdbufr', 'pdbufr.bufr_read', 'pdbufr.high_level_bufr.bufr', 'pdbufr.high_level_bufr.codesfile', 'pdbufr.high_level_bufr.codesmessage', 'pdbufr.readers', 'pdbufr.readers.custom', 'pdbufr.readers.flat', 'pdbufr.readers.flat.block', 'pdbufr.readers.flat.column', 'pdbufr.readers.flat.compressed', 'pdbufr.readers.flat.header', 'pdbufr.readers.flat.key', 'pdbufr.readers.flat.missing', 'pdbufr.readers.flat.uncompressed', 'pdbufr.readers.generic', 'pdbufr.readers.geopot', 'pdbufr.readers.synop', 'pdbufr.readers.temp', 'pdbufr.readers.tropical_cyclone']
IMPORT_CHECK = r"(?<![\w.])(?:pdbufr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PDBUFR_HELP = [
    "# pdbufr - مكتبة pdbufr للغة APL",
]

_PDBUFR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pdbufr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PDBUFR_CONSTS:
        return PDBUFR_CONSTS[word]
    if word in PDBUFR_FUNCS:
        return PDBUFR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PDBUFR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PDBUFR_TOKEN.sub(_pdbufr_replace, text)
