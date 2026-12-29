Last updated: 2026-12-06

# مكتبة pdbufr للغة APL

مكتبة pdbufr للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pdbufr`.

## التثبيت

```
عمار مكتبة تحميل pdbufr
```

أو من داخل مشروعك:

```apl
استورد pdbufr
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pdbufr`، فلازم تكون متسطبة:

```
pip install pdbufr
```

## الكلمات اللي بتضيفها

**203 عنصراً عربياً** (الدوال: 189، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بدبوفر_بوفر_اقرأ_اقرأ_بوفر` | `pdbufr.bufr_read.read_bufr` | دالة |
| `بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير` | `pdbufr.readers.tropical_cyclone.TropicalCycloneReader` | دالة |
| `بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير_ادجوست_داتافرام` | `pdbufr.readers.tropical_cyclone.TropicalCycloneReader.adjust_dataframe` | دالة |
| `بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير_اقرأ_سوبسيت` | `pdbufr.readers.tropical_cyclone.TropicalCycloneReader.read_subset` | دالة |
| `بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير_اقرأ_ميساج` | `pdbufr.readers.tropical_cyclone.TropicalCycloneReader.read_message` | دالة |
| `بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير_بارس_كولومنس` | `pdbufr.readers.tropical_cyclone.TropicalCycloneReader.parse_columns` | دالة |
| `بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير_تشيك_فيلتيرس` | `pdbufr.readers.tropical_cyclone.TropicalCycloneReader.check_filters` | دالة |
| `بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير_جلب_ساورك_ونيتس` | `pdbufr.readers.tropical_cyclone.TropicalCycloneReader.get_source_units` | دالة |
| `بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير_صفّي_هيدير` | `pdbufr.readers.tropical_cyclone.TropicalCycloneReader.filter_header` | دالة |
| `بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير_طابق` | `pdbufr.readers.tropical_cyclone.TropicalCycloneReader.match` | دالة |
| `بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير_كونفيرت_ونيتس` | `pdbufr.readers.tropical_cyclone.TropicalCycloneReader.convert_units` | دالة |
| `بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير_ماك_ستورم` | `pdbufr.readers.tropical_cyclone.TropicalCycloneReader.make_storm` | دالة |
| `بدبوفر_ريديرس_تروبيكال_سيكلون_تروبيكال_سيكلون_ريدير_والك_سوبسيت` | `pdbufr.readers.tropical_cyclone.TropicalCycloneReader.walk_subset` | دالة |
| `بدبوفر_ريديرس_تيمب_بريسور_ليفيل_اكسيسور` | `pdbufr.readers.temp.PressureLevelAccessor` | دالة |
| `بدبوفر_ريديرس_تيمب_بريسور_ليفيل_اكسيسور_كوليكت` | `pdbufr.readers.temp.PressureLevelAccessor.collect` | دالة |
| `بدبوفر_ريديرس_تيمب_بريسور_ليفيل_اكسيسور_يمبتي_نتيجة` | `pdbufr.readers.temp.PressureLevelAccessor.empty_result` | دالة |
| `بدبوفر_ريديرس_تيمب_تيمب_اكسيسور_ماناجير_ذاكرة_مؤقتة` | `pdbufr.readers.temp.TempAccessorManagerCache` | دالة |
| `بدبوفر_ريديرس_تيمب_تيمب_اكسيسور_ماناجير_ذاكرة_مؤقتة_ماك` | `pdbufr.readers.temp.TempAccessorManagerCache.make` | دالة |
| `بدبوفر_ريديرس_تيمب_تيمب_ريدير` | `pdbufr.readers.temp.TempReader` | دالة |
| `بدبوفر_ريديرس_تيمب_تيمب_ريدير_ادجوست_داتافرام` | `pdbufr.readers.temp.TempReader.adjust_dataframe` | دالة |
| `بدبوفر_ريديرس_تيمب_تيمب_ريدير_اقرأ_ميساج` | `pdbufr.readers.temp.TempReader.read_message` | دالة |
| `بدبوفر_ريديرس_تيمب_تيمب_ريدير_جلب_وبير_اكسيسور` | `pdbufr.readers.temp.TempReader.get_upper_accessor` | دالة |
| `بدبوفر_ريديرس_تيمب_تيمب_ريدير_صفّي_هيدير` | `pdbufr.readers.temp.TempReader.filter_header` | دالة |
| `بدبوفر_ريديرس_تيمب_وفسيت_بريسور_ليفيل_اكسيسور` | `pdbufr.readers.temp.OffsetPressureLevelAccessor` | دالة |
| `بدبوفر_ريديرس_تيمب_وفسيت_بريسور_ليفيل_اكسيسور_بارس_كوليكتيد` | `pdbufr.readers.temp.OffsetPressureLevelAccessor.parse_collected` | دالة |
| `بدبوفر_ريديرس_تيمب_وفسيت_بريسور_ليفيل_اكسيسور_كوليكت` | `pdbufr.readers.temp.OffsetPressureLevelAccessor.collect` | دالة |
| `بدبوفر_ريديرس_جينيريك_أضف_كومبوتيد_مفاتيح` | `pdbufr.readers.generic.add_computed_keys` | دالة |
| `بدبوفر_ريديرس_جينيريك_تدفق_بوفر` | `pdbufr.readers.generic.stream_bufr` | دالة |
| `بدبوفر_ريديرس_جينيريك_تيست_كومبوتيد_مفاتيح` | `pdbufr.readers.generic.test_computed_keys` | دالة |
| `بدبوفر_ريديرس_جينيريك_جينيريك_ريدير` | `pdbufr.readers.generic.GenericReader` | دالة |
| `بدبوفر_ريديرس_جينيريك_جينيريك_ريدير_ادجوست_داتافرام` | `pdbufr.readers.generic.GenericReader.adjust_dataframe` | دالة |
| `بدبوفر_ريديرس_جينيريك_جينيريك_ريدير_اقرأ_ريكوردس` | `pdbufr.readers.generic.GenericReader.read_records` | دالة |
| `بدبوفر_ريديرس_جينيريك_يكستراكت_وبسيرفاتيونس` | `pdbufr.readers.generic.extract_observations` | دالة |
| `بدبوفر_ريديرس_جيوبوت_جيوبوتينتيال_هاندلير` | `pdbufr.readers.geopot.GeopotentialHandler` | دالة |
| `بدبوفر_ريديرس_جيوبوت_كومبوت_ز` | `pdbufr.readers.geopot.compute_z` | دالة |
| `بدبوفر_ريديرس_جيوبوت_كومبوت_زه` | `pdbufr.readers.geopot.compute_zh` | دالة |
| `بدبوفر_ريديرس_ريدير` | `pdbufr.readers.Reader` | دالة |
| `بدبوفر_ريديرس_ريدير_ادجوست_داتافرام` | `pdbufr.readers.Reader.adjust_dataframe` | دالة |
| `بدبوفر_ريديرس_ريدير_اقرأ_ريكوردس` | `pdbufr.readers.Reader.read_records` | دالة |
| `بدبوفر_ريديرس_ريدير_ماكير` | `pdbufr.readers.ReaderMaker` | دالة |
| `بدبوفر_ريديرس_ريدير_ماكير_جلب` | `pdbufr.readers.ReaderMaker.get` | دالة |
| `بدبوفر_ريديرس_ريدير_يكسيكوت` | `pdbufr.readers.Reader.execute` | دالة |
| `بدبوفر_ريديرس_سينوب_Q_2_م_اكسيسور` | `pdbufr.readers.synop.Q2mAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_RHU_2_م_اكسيسور` | `pdbufr.readers.synop.RHU2mAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_TWB_2_م_اكسيسور` | `pdbufr.readers.synop.TWB2mAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_T_2_م_اكسيسور` | `pdbufr.readers.synop.T2mAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_أدنى_T_اكسيسور` | `pdbufr.readers.synop.MinTAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_أقصى_T_اكسيسور` | `pdbufr.readers.synop.MaxTAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_إجمالي_بريسيب_اكسيسور` | `pdbufr.readers.synop.TotalPrecipAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_إجمالي_سونشين_اكسيسور` | `pdbufr.readers.synop.TotalSunshineAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_باست_ويثير_اكسيسور` | `pdbufr.readers.synop.PastWeatherAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_بريسور_اكسيسور` | `pdbufr.readers.synop.PressureAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_بريسور_تشانج_اكسيسور` | `pdbufr.readers.synop.PressureChangeAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_بريسينت_ويثير_اكسيسور` | `pdbufr.readers.synop.PresentWeatherAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_تد_2_م_اكسيسور` | `pdbufr.readers.synop.Td2mAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_جلوبال_سولار_رادياتيون_اكسيسور` | `pdbufr.readers.synop.GlobalSolarRadiationAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_ديريكت_سولار_رادياتيون_اكسيسور` | `pdbufr.readers.synop.DirectSolarRadiationAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_ديفوس_سولار_رادياتيون_اكسيسور` | `pdbufr.readers.synop.DiffuseSolarRadiationAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_سنو_ديبث_اكسيسور` | `pdbufr.readers.synop.SnowDepthAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_سينوب_اكسيسور_ماناجير_ذاكرة_مؤقتة` | `pdbufr.readers.synop.SynopAccessorManagerCache` | دالة |
| `بدبوفر_ريديرس_سينوب_سينوب_اكسيسور_ماناجير_ذاكرة_مؤقتة_ماك` | `pdbufr.readers.synop.SynopAccessorManagerCache.make` | دالة |
| `بدبوفر_ريديرس_سينوب_سينوب_ريدير` | `pdbufr.readers.synop.SynopReader` | دالة |
| `بدبوفر_ريديرس_سينوب_سينوب_ريدير_ادجوست_داتافرام` | `pdbufr.readers.synop.SynopReader.adjust_dataframe` | دالة |
| `بدبوفر_ريديرس_سينوب_سينوب_ريدير_اقرأ_ميساج` | `pdbufr.readers.synop.SynopReader.read_message` | دالة |
| `بدبوفر_ريديرس_سينوب_سينوب_ريدير_ريوردير_كولومنس` | `pdbufr.readers.synop.SynopReader.reorder_columns` | دالة |
| `بدبوفر_ريديرس_سينوب_سينوب_ريدير_صفّي_هيدير` | `pdbufr.readers.synop.SynopReader.filter_header` | دالة |
| `بدبوفر_ريديرس_سينوب_شورت_واف_رادياتيون_اكسيسور` | `pdbufr.readers.synop.ShortWaveRadiationAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_كلاود_أساس_لويست_اكسيسور` | `pdbufr.readers.synop.CloudBaseLowestAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_كلاود_أساس_لويست_اكسيسور_يكستراكت` | `pdbufr.readers.synop.CloudBaseLowestAccessor.extract` | دالة |
| `بدبوفر_ريديرس_سينوب_كلاود_اماونت_نه_اكسيسور` | `pdbufr.readers.synop.CloudAmountNhAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_كلاود_اماونت_نه_اكسيسور_يكستراكت` | `pdbufr.readers.synop.CloudAmountNhAccessor.extract` | دالة |
| `بدبوفر_ريديرس_سينوب_كلاود_سوماري_اكسيسور` | `pdbufr.readers.synop.CloudSummaryAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_كلاود_سوماري_اكسيسور_كوليكت` | `pdbufr.readers.synop.CloudSummaryAccessor.collect` | دالة |
| `بدبوفر_ريديرس_سينوب_كلاود_سوماري_اكسيسور_يكستراكت` | `pdbufr.readers.synop.CloudSummaryAccessor.extract` | دالة |
| `بدبوفر_ريديرس_سينوب_كلاود_سوماري_اكسيسور_يمبتي_نتيجة` | `pdbufr.readers.synop.CloudSummaryAccessor.empty_result` | دالة |
| `بدبوفر_ريديرس_سينوب_كلاود_كوفير_اكسيسور` | `pdbufr.readers.synop.CloudCoverAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_كلاود_كوفير_اكسيسور_كوليكت` | `pdbufr.readers.synop.CloudCoverAccessor.collect` | دالة |
| `بدبوفر_ريديرس_سينوب_كلاود_نوع_اكسيسور` | `pdbufr.readers.synop.CloudTypeAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_كلاود_نوع_اكسيسور_يكستراكت` | `pdbufr.readers.synop.CloudTypeAccessor.extract` | دالة |
| `بدبوفر_ريديرس_سينوب_كلاود_نوع_لو_اكسيسور` | `pdbufr.readers.synop.CloudTypeLowAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_كلاود_نوع_ميدل_اكسيسور` | `pdbufr.readers.synop.CloudTypeMiddleAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_كلاود_نوع_هيغ_اكسيسور` | `pdbufr.readers.synop.CloudTypeHighAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_لونج_واف_رادياتيون_اكسيسور` | `pdbufr.readers.synop.LongWaveRadiationAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_مسلب_اكسيسور` | `pdbufr.readers.synop.MslpAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_نيت_رادياتيون_اكسيسور` | `pdbufr.readers.synop.NetRadiationAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_هوريزونتال_فيسيبيليتي_اكسيسور` | `pdbufr.readers.synop.HorizontalVisibilityAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_ويند_10_م_اكسيسور` | `pdbufr.readers.synop.Wind10mAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_ويند_10_م_دير_اكسيسور` | `pdbufr.readers.synop.Wind10mDirAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_ويند_10_م_سبيد_اكسيسور` | `pdbufr.readers.synop.Wind10mSpeedAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_ويند_جوست_اكسيسور` | `pdbufr.readers.synop.WindGustAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_ويند_جوست_دير_اكسيسور` | `pdbufr.readers.synop.WindGustDirAccessor` | دالة |
| `بدبوفر_ريديرس_سينوب_ويند_جوست_سبيد_اكسيسور` | `pdbufr.readers.synop.WindGustSpeedAccessor` | دالة |
| `بدبوفر_ريديرس_فلات_بلوك_يكستراكت_بلوكس` | `pdbufr.readers.flat.block.extract_blocks` | دالة |
| `بدبوفر_ريديرس_فلات_بلوك_يكستراكت_بلوكس_ستاندارد` | `pdbufr.readers.flat.block.extract_blocks_standard` | دالة |
| `بدبوفر_ريديرس_فلات_بلوك_يكستراكت_بلوكس_كومبريسيد` | `pdbufr.readers.flat.block.extract_blocks_compressed` | دالة |
| `بدبوفر_ريديرس_فلات_بلوك_يكستراكت_بلوكس_ونكومبريسيد` | `pdbufr.readers.flat.block.extract_blocks_uncompressed` | دالة |
| `بدبوفر_ريديرس_فلات_فلات_ريدير` | `pdbufr.readers.flat.FlatReader` | دالة |
| `بدبوفر_ريديرس_فلات_فلات_ريدير_ادجوست_داتافرام` | `pdbufr.readers.flat.FlatReader.adjust_dataframe` | دالة |
| `بدبوفر_ريديرس_فلات_فلات_ريدير_اقرأ_بلوكس` | `pdbufr.readers.flat.FlatReader.read_blocks` | دالة |
| `بدبوفر_ريديرس_فلات_فلات_ريدير_اقرأ_ريكوردس` | `pdbufr.readers.flat.FlatReader.read_records` | دالة |
| `بدبوفر_ريديرس_فلات_فلات_ريدير_اقرأ_مفاتيح` | `pdbufr.readers.flat.FlatReader.read_keys` | دالة |
| `بدبوفر_ريديرس_فلات_فلات_ريدير_بريبار_ريكويريد_كولومنس` | `pdbufr.readers.flat.FlatReader.prepare_required_columns` | دالة |
| `بدبوفر_ريديرس_فلات_فلات_ريدير_يكسيكوت` | `pdbufr.readers.flat.FlatReader.execute` | دالة |
| `بدبوفر_ريديرس_فلات_كولومن_أساس_كولومن` | `pdbufr.readers.flat.column.BaseColumn` | دالة |
| `بدبوفر_ريديرس_فلات_كولومن_أساس_كولومن_جلب_قيمة` | `pdbufr.readers.flat.column.BaseColumn.get_value` | دالة |
| `بدبوفر_ريديرس_فلات_كولومن_إنشاء_صفّي` | `pdbufr.readers.flat.column.create_filter` | دالة |
| `بدبوفر_ريديرس_فلات_كولومن_إنشاء_كولومن` | `pdbufr.readers.flat.column.create_column` | دالة |
| `بدبوفر_ريديرس_فلات_كولومن_راو_مفتاح_صفّي` | `pdbufr.readers.flat.column.RawKeyFilter` | دالة |
| `بدبوفر_ريديرس_فلات_كولومن_راو_مفتاح_صفّي_طابق_اكسيسور` | `pdbufr.readers.flat.column.RawKeyFilter.match_accessor` | دالة |
| `بدبوفر_ريديرس_فلات_كولومن_سيمبل_كولومن` | `pdbufr.readers.flat.column.SimpleColumn` | دالة |
| `بدبوفر_ريديرس_فلات_كولومن_سيمبل_كولومن_جلب_قيمة` | `pdbufr.readers.flat.column.SimpleColumn.get_value` | دالة |
| `بدبوفر_ريديرس_فلات_كولومن_كومبوتيد_كولومن` | `pdbufr.readers.flat.column.ComputedColumn` | دالة |
| `بدبوفر_ريديرس_فلات_كولومن_كومبوتيد_كولومن_جلب_قيمة` | `pdbufr.readers.flat.column.ComputedColumn.get_value` | دالة |
| `بدبوفر_ريديرس_فلات_كولومن_كومبوتيد_كولومن_جلب_قيمة_اري` | `pdbufr.readers.flat.column.ComputedColumn.get_value_array` | دالة |
| `بدبوفر_ريديرس_فلات_كولومن_كومبوتيد_مفتاح_صفّي` | `pdbufr.readers.flat.column.ComputedKeyFilter` | دالة |
| `بدبوفر_ريديرس_فلات_كولومن_كومبوتيد_مفتاح_صفّي_طابق_اكسيسور` | `pdbufr.readers.flat.column.ComputedKeyFilter.match_accessor` | دالة |
| `بدبوفر_ريديرس_فلات_كولومن_مولتي_رانك_كولومن` | `pdbufr.readers.flat.column.MultiRankColumn` | دالة |
| `بدبوفر_ريديرس_فلات_كولومن_مولتي_رانك_كولومن_جلب_رانكيد_عناصر` | `pdbufr.readers.flat.column.MultiRankColumn.get_ranked_items` | دالة |
| `بدبوفر_ريديرس_فلات_كولومن_مولتي_رانك_كولومن_جلب_قيمة` | `pdbufr.readers.flat.column.MultiRankColumn.get_value` | دالة |
| `بدبوفر_ريديرس_فلات_كولومن_مولتي_رانك_كولومن_رانكيد_ناميس` | `pdbufr.readers.flat.column.MultiRankColumn.ranked_names` | دالة |
| `بدبوفر_ريديرس_فلات_كولومن_هيغ_ليفيل_صفّي` | `pdbufr.readers.flat.column.HighLevelFilter` | دالة |
| `بدبوفر_ريديرس_فلات_كولومن_هيغ_ليفيل_صفّي_طابق` | `pdbufr.readers.flat.column.HighLevelFilter.match` | دالة |
| `بدبوفر_ريديرس_فلات_كولومن_هيغ_ليفيل_صفّي_طابق_اكسيسور` | `pdbufr.readers.flat.column.HighLevelFilter.match_accessor` | دالة |
| `بدبوفر_ريديرس_فلات_كومبريسيد_كومبريسيد_قيمة_ذاكرة_مؤقتة` | `pdbufr.readers.flat.compressed.CompressedValueCache` | دالة |
| `بدبوفر_ريديرس_فلات_كومبريسيد_كومبريسيد_قيمة_ذاكرة_مؤقتة_جلب` | `pdbufr.readers.flat.compressed.CompressedValueCache.get` | دالة |
| `بدبوفر_ريديرس_فلات_كومبريسيد_كومبريسيد_قيمة_ذاكرة_مؤقتة_جلب_كل_سوبسيتس` | `pdbufr.readers.flat.compressed.CompressedValueCache.get_all_subsets` | دالة |
| `بدبوفر_ريديرس_فلات_كومبريسيد_كومبريسيد_قيمة_ذاكرة_مؤقتة_جلب_كل_سوبسيتس_راو` | `pdbufr.readers.flat.compressed.CompressedValueCache.get_all_subsets_raw` | دالة |
| `بدبوفر_ريديرس_فلات_كومبريسيد_كومبريسيد_قيمة_ذاكرة_مؤقتة_جلب_كل_سوبسيتس_مولتي` | `pdbufr.readers.flat.compressed.CompressedValueCache.get_all_subsets_multi` | دالة |
| `بدبوفر_ريديرس_فلات_كومبريسيد_كومبريسيد_قيمة_ذاكرة_مؤقتة_جلب_كل_سوبسيتس_مولتي_راو` | `pdbufr.readers.flat.compressed.CompressedValueCache.get_all_subsets_multi_raw` | دالة |
| `بدبوفر_ريديرس_فلات_كومبريسيد_كومبريسيد_قيمة_ذاكرة_مؤقتة_جلب_مولتي_رانك_قيمة` | `pdbufr.readers.flat.compressed.CompressedValueCache.get_multi_rank_value` | دالة |
| `بدبوفر_ريديرس_فلات_مفتاح_يكستراكت_مفاتيح` | `pdbufr.readers.flat.key.extract_keys` | دالة |
| `بدبوفر_ريديرس_فلات_مفتاح_يكستراكت_مفاتيح_ستاندارد` | `pdbufr.readers.flat.key.extract_keys_standard` | دالة |
| `بدبوفر_ريديرس_فلات_مفتاح_يكستراكت_مفاتيح_كومبريسيد` | `pdbufr.readers.flat.key.extract_keys_compressed` | دالة |
| `بدبوفر_ريديرس_فلات_مفتاح_يكستراكت_مفاتيح_ونكومبريسيد` | `pdbufr.readers.flat.key.extract_keys_uncompressed` | دالة |
| `بدبوفر_ريديرس_فلات_ميسينج_كونفيرت_ميسينج` | `pdbufr.readers.flat.missing.convert_missing` | دالة |
| `بدبوفر_ريديرس_فلات_ميسينج_كونفيرت_ميسينج_سكالار` | `pdbufr.readers.flat.missing.convert_missing_scalar` | دالة |
| `بدبوفر_ريديرس_فلات_هيدير_بوفر_هيدير` | `pdbufr.readers.flat.header.BufrHeader` | دالة |
| `بدبوفر_ريديرس_فلات_هيدير_بوفر_هيدير_آخر_مفتاح` | `pdbufr.readers.flat.header.BufrHeader.last_key` | دالة |
| `بدبوفر_ريديرس_فلات_هيدير_بوفر_هيدير_بويلد_مفاتيح` | `pdbufr.readers.flat.header.BufrHeader.build_keys` | دالة |
| `بدبوفر_ريديرس_فلات_هيدير_بوفر_هيدير_بويلد_مفاتيح_فروم_ميساج_مفاتيح` | `pdbufr.readers.flat.header.BufrHeader.build_keys_from_message_keys` | دالة |
| `بدبوفر_ريديرس_فلات_هيدير_بوفر_هيدير_رانكيد_مفاتيح_ار_بيانات` | `pdbufr.readers.flat.header.BufrHeader.ranked_keys_are_data` | دالة |
| `بدبوفر_ريديرس_فلات_هيدير_بوفر_هيدير_طابق_فيلتيرس` | `pdbufr.readers.flat.header.BufrHeader.match_filters` | دالة |
| `بدبوفر_ريديرس_فلات_هيدير_بوفر_هيدير_فيلتيرس_قيم` | `pdbufr.readers.flat.header.BufrHeader.filters_values` | دالة |
| `بدبوفر_ريديرس_فلات_هيدير_بوفر_هيدير_قيم` | `pdbufr.readers.flat.header.BufrHeader.values` | دالة |
| `بدبوفر_ريديرس_فلات_هيدير_بوفر_هيدير_كولومنس_قيم` | `pdbufr.readers.flat.header.BufrHeader.columns_values` | دالة |
| `بدبوفر_ريديرس_فلات_ونكومبريسيد_ريف_رانك` | `pdbufr.readers.flat.uncompressed.RefRank` | دالة |
| `بدبوفر_ريديرس_فلات_ونكومبريسيد_ريف_رانك_ريسيت` | `pdbufr.readers.flat.uncompressed.RefRank.reset` | دالة |
| `بدبوفر_ريديرس_فلات_ونكومبريسيد_ريف_رانك_ضبط` | `pdbufr.readers.flat.uncompressed.RefRank.set` | دالة |
| `بدبوفر_ريديرس_فلات_ونكومبريسيد_ونكومبريسيد_بوفر_مفتاح` | `pdbufr.readers.flat.uncompressed.UncompressedBufrKey` | دالة |
| `بدبوفر_ريديرس_فلات_ونكومبريسيد_ونكومبريسيد_بوفر_مفتاح_ريرانك` | `pdbufr.readers.flat.uncompressed.UncompressedBufrKey.rerank` | دالة |
| `بدبوفر_ريديرس_فلات_ونكومبريسيد_ونكومبريسيد_بوفر_مفتاح_فروم_مفتاح` | `pdbufr.readers.flat.uncompressed.UncompressedBufrKey.from_key` | دالة |
| `بدبوفر_ريديرس_فلات_ونكومبريسيد_ونكومبريسيد_يكستراكتور` | `pdbufr.readers.flat.uncompressed.UncompressedExtractor` | دالة |
| `بدبوفر_ريديرس_فلات_ونكومبريسيد_ونكومبريسيد_يكستراكتور_بروسيس_مفتاح` | `pdbufr.readers.flat.uncompressed.UncompressedExtractor.process_key` | دالة |
| `بدبوفر_ريديرس_فلات_ونكومبريسيد_ونكومبريسيد_يكستراكتور_جينيرات_سوبسيت_نتيجة` | `pdbufr.readers.flat.uncompressed.UncompressedExtractor.generate_subset_result` | دالة |
| `بدبوفر_ريديرس_فلات_ونكومبريسيد_ونكومبريسيد_يكستراكتور_كل` | `pdbufr.readers.flat.uncompressed.UncompressedExtractorAll` | دالة |
| `بدبوفر_ريديرس_فلات_ونكومبريسيد_ونكومبريسيد_يكستراكتور_كل_بروسيس_مفتاح` | `pdbufr.readers.flat.uncompressed.UncompressedExtractorAll.process_key` | دالة |
| `بدبوفر_ريديرس_فلات_ونكومبريسيد_ونكومبريسيد_يكستراكتور_كل_جينيرات_سوبسيت_نتيجة` | `pdbufr.readers.flat.uncompressed.UncompressedExtractorAll.generate_subset_result` | دالة |
| `بدبوفر_ريديرس_فلات_ونكومبريسيد_ونكومبريسيد_يكستراكتور_كل_يكستراكت` | `pdbufr.readers.flat.uncompressed.UncompressedExtractorAll.extract` | دالة |
| `بدبوفر_ريديرس_فلات_ونكومبريسيد_ونكومبريسيد_يكستراكتور_يكستراكت` | `pdbufr.readers.flat.uncompressed.UncompressedExtractor.extract` | دالة |
| `بدبوفر_ريديرس_كوستوم_ستاتيون_ريدير` | `pdbufr.readers.custom.StationReader` | دالة |
| `بدبوفر_ريديرس_كوستوم_ستاتيون_ريدير_ماك_ماناجير` | `pdbufr.readers.custom.StationReader.make_manager` | دالة |
| `بدبوفر_ريديرس_كوستوم_كوستوم_ريدير` | `pdbufr.readers.custom.CustomReader` | دالة |
| `بدبوفر_ريديرس_كوستوم_كوستوم_ريدير_إنشاء_فيلتيرس` | `pdbufr.readers.custom.CustomReader.create_filters` | دالة |
| `بدبوفر_ريديرس_كوستوم_كوستوم_ريدير_إنشاء_ونيتس_كونفيرتير` | `pdbufr.readers.custom.CustomReader.create_units_converter` | دالة |
| `بدبوفر_ريديرس_كوستوم_كوستوم_ريدير_ادجوست_داتافرام` | `pdbufr.readers.custom.CustomReader.adjust_dataframe` | دالة |
| `بدبوفر_ريديرس_كوستوم_كوستوم_ريدير_اقرأ_ريكوردس` | `pdbufr.readers.custom.CustomReader.read_records` | دالة |
| `بدبوفر_ريديرس_كوستوم_كوستوم_ريدير_اقرأ_ميساج` | `pdbufr.readers.custom.CustomReader.read_message` | دالة |
| `بدبوفر_ريديرس_كوستوم_كوستوم_ريدير_جلب_فيلتيريد_مفاتيح` | `pdbufr.readers.custom.CustomReader.get_filtered_keys` | دالة |
| `بدبوفر_ريديرس_كوستوم_كوستوم_ريدير_صفّي_هيدير` | `pdbufr.readers.custom.CustomReader.filter_header` | دالة |
| `بدبوفر_هيغ_ليفيل_بوفر_بوفر_بوفر_كود_هل_كورد` | `pdbufr.high_level_bufr.bufr.bufr_code_is_coord` | دالة |
| `بدبوفر_هيغ_ليفيل_بوفر_بوفر_بوفر_ملف` | `pdbufr.high_level_bufr.bufr.BufrFile` | دالة |
| `بدبوفر_هيغ_ليفيل_بوفر_بوفر_بوفر_ميساج` | `pdbufr.high_level_bufr.bufr.BufrMessage` | دالة |
| `بدبوفر_هيغ_ليفيل_بوفر_بوفر_بوفر_ميساج_انسخ_بيانات` | `pdbufr.high_level_bufr.bufr.BufrMessage.copy_data` | دالة |
| `بدبوفر_هيغ_ليفيل_بوفر_بوفر_بوفر_ميساج_باك` | `pdbufr.high_level_bufr.bufr.BufrMessage.pack` | دالة |
| `بدبوفر_هيغ_ليفيل_بوفر_بوفر_بوفر_ميساج_مفاتيح` | `pdbufr.high_level_bufr.bufr.BufrMessage.keys` | دالة |
| `بدبوفر_هيغ_ليفيل_بوفر_بوفر_بوفر_ميساج_هل_كورد` | `pdbufr.high_level_bufr.bufr.BufrMessage.is_coord` | دالة |
| `بدبوفر_هيغ_ليفيل_بوفر_بوفر_بوفر_ميساج_ونباك` | `pdbufr.high_level_bufr.bufr.BufrMessage.unpack` | دالة |
| `بدبوفر_هيغ_ليفيل_بوفر_كوديسفيل_كوديس_ملف` | `pdbufr.high_level_bufr.codesfile.CodesFile` | دالة |
| `بدبوفر_هيغ_ليفيل_بوفر_كوديسفيل_كوديس_ملف_أغلق` | `pdbufr.high_level_bufr.codesfile.CodesFile.close` | دالة |
| `بدبوفر_هيغ_ليفيل_بوفر_كوديسفيل_كوديس_ملف_التالي` | `pdbufr.high_level_bufr.codesfile.CodesFile.next` | دالة |
| `بدبوفر_هيغ_ليفيل_بوفر_كوديسميساج_ريس_كيرور` | `pdbufr.high_level_bufr.codesmessage.raise_keyerror` | دالة |
| `بدبوفر_هيغ_ليفيل_بوفر_كوديسميساج_كوديس_ميساج` | `pdbufr.high_level_bufr.codesmessage.CodesMessage` | دالة |
| `بدبوفر_هيغ_ليفيل_بوفر_كوديسميساج_كوديس_ميساج_أغلق` | `pdbufr.high_level_bufr.codesmessage.CodesMessage.close` | دالة |
| `بدبوفر_هيغ_ليفيل_بوفر_كوديسميساج_كوديس_ميساج_اكتب` | `pdbufr.high_level_bufr.codesmessage.CodesMessage.write` | دالة |
| `بدبوفر_هيغ_ليفيل_بوفر_كوديسميساج_كوديس_ميساج_جلب` | `pdbufr.high_level_bufr.codesmessage.CodesMessage.get` | دالة |
| `بدبوفر_هيغ_ليفيل_بوفر_كوديسميساج_كوديس_ميساج_حجم` | `pdbufr.high_level_bufr.codesmessage.CodesMessage.size` | دالة |
| `بدبوفر_هيغ_ليفيل_بوفر_كوديسميساج_كوديس_ميساج_عناصر` | `pdbufr.high_level_bufr.codesmessage.CodesMessage.items` | دالة |
| `بدبوفر_هيغ_ليفيل_بوفر_كوديسميساج_كوديس_ميساج_فرّغ` | `pdbufr.high_level_bufr.codesmessage.CodesMessage.dump` | دالة |
| `بدبوفر_هيغ_ليفيل_بوفر_كوديسميساج_كوديس_ميساج_مفاتيح` | `pdbufr.high_level_bufr.codesmessage.CodesMessage.keys` | دالة |
| `بدبوفر_بوفر_اقرأ_TYPE_تشيكينج` | `pdbufr.bufr_read.TYPE_CHECKING` | ثابت |
| `بدبوفر_ريديرس_تروبيكال_سيكلون_BUFR_هيدير_سينتر` | `pdbufr.readers.tropical_cyclone.BUFR_HEADER_CENTRE` | ثابت |
| `بدبوفر_ريديرس_تروبيكال_سيكلون_DATA_SUB_كاتيجوري` | `pdbufr.readers.tropical_cyclone.DATA_SUB_CATEGORY` | ثابت |
| `بدبوفر_ريديرس_تروبيكال_سيكلون_DATA_كاتيجوري` | `pdbufr.readers.tropical_cyclone.DATA_CATEGORY` | ثابت |
| `بدبوفر_ريديرس_تروبيكال_سيكلون_راديوس_KEY` | `pdbufr.readers.tropical_cyclone.RADIUS_KEY` | ثابت |
| `بدبوفر_ريديرس_تروبيكال_سيكلون_سيجنيفيكانك_MAX_WIND` | `pdbufr.readers.tropical_cyclone.SIGNIFICANCE_MAX_WIND` | ثابت |
| `بدبوفر_ريديرس_تروبيكال_سيكلون_سيجنيفيكانك_وبسيرفيد` | `pdbufr.readers.tropical_cyclone.SIGNIFICANCE_OBSERVED` | ثابت |
| `بدبوفر_ريديرس_جيوبوت_G` | `pdbufr.readers.geopot.G` | ثابت |
| `بدبوفر_ريديرس_جيوبوت_Z` | `pdbufr.readers.geopot.Z` | ثابت |
| `بدبوفر_ريديرس_جيوبوت_ZH` | `pdbufr.readers.geopot.ZH` | ثابت |
| `بدبوفر_ريديرس_فلات_هيدير_بوفر_هيدير_LAST_هيدير_KEY` | `pdbufr.readers.flat.header.BufrHeader.LAST_HEADER_KEY` | ثابت |
| `بدبوفر_ريديرس_فلات_هيدير_بوفر_هيدير_LOCAL_سيكتيون_FLAG` | `pdbufr.readers.flat.header.BufrHeader.LOCAL_SECTION_FLAG` | ثابت |
| `بدبوفر_ريديرس_فلات_هيدير_ميسينج_LONG` | `pdbufr.readers.flat.header.MISSING_LONG` | ثابت |
| `بدبوفر_ريديرس_فلات_هيدير_ميسينج_داوبل` | `pdbufr.readers.flat.header.MISSING_DOUBLE` | ثابت |
