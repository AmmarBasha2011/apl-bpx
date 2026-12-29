Last updated: 2026-12-13

# مكتبة bpx للغة APL

مكتبة bpx للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bpx`.

## التثبيت

```
عمار مكتبة تحميل bpx
```

أو من داخل مشروعك:

```apl
استورد bpx
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bpx`، فلازم تكون متسطبة:

```
pip install bpx
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 41، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بكس_أساس_يكسترا_موديل_يكسترا_أساس_موديل` | `bpx.base_extra_model.ExtraBaseModel` | دالة |
| `بكس_بارسيرس_بارس_بكس_ملف` | `bpx.parsers.parse_bpx_file` | دالة |
| `بكس_بارسيرس_بارس_بكس_نص` | `bpx.parsers.parse_bpx_str` | دالة |
| `بكس_بارسيرس_بارس_بكس_وبج` | `bpx.parsers.parse_bpx_obj` | دالة |
| `بكس_ستشيما_BPX` | `bpx.schema.BPX` | دالة |
| `بكس_ستشيما_باراميتيريساتيون` | `bpx.schema.Parameterisation` | دالة |
| `بكس_ستشيما_باراميتيريساتيون_SPM` | `bpx.schema.ParameterisationSPM` | دالة |
| `بكس_ستشيما_باراميتيريساتيون_بارتيال` | `bpx.schema.ParameterisationPartial` | دالة |
| `بكس_ستشيما_بارتيكل` | `bpx.schema.Particle` | دالة |
| `بكس_ستشيما_ثيرمال_حالة` | `bpx.schema.ThermalState` | دالة |
| `بكس_ستشيما_حالة` | `bpx.schema.State` | دالة |
| `بكس_ستشيما_ديجراداتيون` | `bpx.schema.Degradation` | دالة |
| `بكس_ستشيما_سيل` | `bpx.schema.Cell` | دالة |
| `بكس_ستشيما_كونتاكت` | `bpx.schema.Contact` | دالة |
| `بكس_ستشيما_كونتاكت_أساس` | `bpx.schema.ContactBase` | دالة |
| `بكس_ستشيما_هيدير` | `bpx.schema.Header` | دالة |
| `بكس_ستشيما_وتيلس_BPX_ستشيما_خطأ` | `bpx.schema_utils.BPXSchemaError` | دالة |
| `بكس_ستشيما_وتيلس_جلب_ماتيريالس_ين_يليكترود` | `bpx.schema_utils.get_materials_in_electrode` | دالة |
| `بكس_ستشيما_وتيلس_فاليدات_سيكتيون_اجينست_يليكتروديس` | `bpx.schema_utils.validate_section_against_electrodes` | دالة |
| `بكس_ستشيما_وسير_ديفينيد` | `bpx.schema.UserDefined` | دالة |
| `بكس_ستشيما_وسير_ديفينيد_فاليدات` | `bpx.schema.UserDefined.validate` | دالة |
| `بكس_ستشيما_يكسبيريمينت` | `bpx.schema.Experiment` | دالة |
| `بكس_ستشيما_يليكترود` | `bpx.schema.Electrode` | دالة |
| `بكس_ستشيما_يليكترود_بلينديد` | `bpx.schema.ElectrodeBlended` | دالة |
| `بكس_ستشيما_يليكترود_بلينديد_SPM` | `bpx.schema.ElectrodeBlendedSPM` | دالة |
| `بكس_ستشيما_يليكترود_سينجل` | `bpx.schema.ElectrodeSingle` | دالة |
| `بكس_ستشيما_يليكترود_سينجل_SPM` | `bpx.schema.ElectrodeSingleSPM` | دالة |
| `بكس_ستشيما_يليكتروليت` | `bpx.schema.Electrolyte` | دالة |
| `بكس_ستشيما_ينيتيال_كونديتيونس` | `bpx.schema.InitialConditions` | دالة |
| `بكس_فاليداتورس_تشيك_ستو_ليميتس` | `bpx.validators.check_sto_limits` | دالة |
| `بكس_فونكتيون_فونكتيون` | `bpx.function.Function` | دالة |
| `بكس_فونكتيون_فونكتيون_إلى_بيثون_فونكتيون` | `bpx.function.Function.to_python_function` | دالة |
| `بكس_فونكتيون_فونكتيون_فاليدات` | `bpx.function.Function.validate` | دالة |
| `بكس_وتيليتيس_جلب_يليكترود_ستويتشيوميتريس` | `bpx.utilities.get_electrode_stoichiometries` | دالة |
| `بكس_وتيليتيس_جلب_يليكترود_كونسينتراتيونس` | `bpx.utilities.get_electrode_concentrations` | دالة |
| `بكس_يكسبريسيون_بارسير_يكسبريسيون_بارسير` | `bpx.expression_parser.ExpressionParser` | دالة |
| `بكس_يكسبريسيون_بارسير_يكسبريسيون_بارسير_بارس_نص` | `bpx.expression_parser.ExpressionParser.parse_string` | دالة |
| `بكس_يكسبريسيون_بارسير_يكسبريسيون_بارسير_بوش_أول` | `bpx.expression_parser.ExpressionParser.push_first` | دالة |
| `بكس_يكسبريسيون_بارسير_يكسبريسيون_بارسير_بوش_وناري_ناقص` | `bpx.expression_parser.ExpressionParser.push_unary_minus` | دالة |
| `بكس_ينتيربولاتيد_تابل_ينتيربولاتيد_تابل` | `bpx.interpolated_table.InterpolatedTable` | دالة |
| `بكس_ينتيربولاتيد_تابل_ينتيربولاتيد_تابل_سام_طول` | `bpx.interpolated_table.InterpolatedTable.same_length` | دالة |
| `بكس_فونكتيون_TYPE_تشيكينج` | `bpx.function.TYPE_CHECKING` | ثابت |
