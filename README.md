Last updated: 2026-12-02

# مكتبة jsonpath_ng للغة APL

استعلام JSONPath. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jsonpath_ng`.

## التثبيت

```
عمار مكتبة تحميل jsonpath_ng
```

أو من داخل مشروعك:

```apl
استورد jsonpath_ng
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jsonpath_ng`، فلازم تكون متسطبة:

```
pip install jsonpath-ng
```

## الكلمات اللي بتضيفها

**176 عنصراً عربياً** (الدوال: 176، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيسون_باث_بارسير_بارس` | `jsonpath_ng.parser.parse` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير` | `jsonpath_ng.parser.JsonPathParser` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_ب_جسونباث_بارينس` | `jsonpath_ng.parser.JsonPathParser.p_jsonpath_parens` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_ب_جسونباث_بينوب` | `jsonpath_ng.parser.JsonPathParser.p_jsonpath_binop` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_ب_جسونباث_تشيلد_سليسيبراكيتس` | `jsonpath_ng.parser.JsonPathParser.p_jsonpath_child_slicebrackets` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_ب_جسونباث_تشيلد_فيلدبراكيتس` | `jsonpath_ng.parser.JsonPathParser.p_jsonpath_child_fieldbrackets` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_ب_جسونباث_تشيلد_يدكسبراكيتس` | `jsonpath_ng.parser.JsonPathParser.p_jsonpath_child_idxbrackets` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_ب_جسونباث_روت` | `jsonpath_ng.parser.JsonPathParser.p_jsonpath_root` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_ب_جسونباث_شريحة` | `jsonpath_ng.parser.JsonPathParser.p_jsonpath_slice` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_ب_جسونباث_فيلدبراكيتس` | `jsonpath_ng.parser.JsonPathParser.p_jsonpath_fieldbrackets` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_ب_جسونباث_فيلدس` | `jsonpath_ng.parser.JsonPathParser.p_jsonpath_fields` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_ب_جسونباث_ناميد_وبيراتور` | `jsonpath_ng.parser.JsonPathParser.p_jsonpath_named_operator` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_ب_جسونباث_يدكس` | `jsonpath_ng.parser.JsonPathParser.p_jsonpath_idx` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_ب_خطأ` | `jsonpath_ng.parser.JsonPathParser.p_error` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_ب_شريحة` | `jsonpath_ng.parser.JsonPathParser.p_slice` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_ب_شريحة_أي` | `jsonpath_ng.parser.JsonPathParser.p_slice_any` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_ب_فيلدس_فاصلة` | `jsonpath_ng.parser.JsonPathParser.p_fields_comma` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_ب_فيلدس_ور_أي` | `jsonpath_ng.parser.JsonPathParser.p_fields_or_any` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_ب_فيلدس_يد` | `jsonpath_ng.parser.JsonPathParser.p_fields_id` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_ب_ميب_صحيح` | `jsonpath_ng.parser.JsonPathParser.p_maybe_int` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_ب_يدكس` | `jsonpath_ng.parser.JsonPathParser.p_idx` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_ب_يدكس_فاصلة` | `jsonpath_ng.parser.JsonPathParser.p_idx_comma` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_ب_يمبتي` | `jsonpath_ng.parser.JsonPathParser.p_empty` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_بارس` | `jsonpath_ng.parser.JsonPathParser.parse` | دالة |
| `جيسون_باث_بارسير_جسون_مسار_بارسير_بارس_توكين_تدفق` | `jsonpath_ng.parser.JsonPathParser.parse_token_stream` | دالة |
| `جيسون_باث_بارسير_مكرر_إلى_توكين_تدفق` | `jsonpath_ng.parser.IteratorToTokenStream` | دالة |
| `جيسون_باث_بارسير_مكرر_إلى_توكين_تدفق_توكين` | `jsonpath_ng.parser.IteratorToTokenStream.token` | دالة |
| `جيسون_باث_بين_جسونباث_مين` | `jsonpath_ng.bin.jsonpath.main` | دالة |
| `جيسون_باث_جسونباث_JSON_مسار` | `jsonpath_ng.jsonpath.JSONPath` | دالة |
| `جيسون_باث_جسونباث_JSON_مسار_تشيلد` | `jsonpath_ng.jsonpath.JSONPath.child` | دالة |
| `جيسون_باث_جسونباث_JSON_مسار_جد` | `jsonpath_ng.jsonpath.JSONPath.find` | دالة |
| `جيسون_باث_جسونباث_JSON_مسار_جد_ور_إنشاء` | `jsonpath_ng.jsonpath.JSONPath.find_or_create` | دالة |
| `جيسون_باث_جسونباث_JSON_مسار_حدّث` | `jsonpath_ng.jsonpath.JSONPath.update` | دالة |
| `جيسون_باث_جسونباث_JSON_مسار_حدّث_ور_إنشاء` | `jsonpath_ng.jsonpath.JSONPath.update_or_create` | دالة |
| `جيسون_باث_جسونباث_JSON_مسار_صفّي` | `jsonpath_ng.jsonpath.JSONPath.filter` | دالة |
| `جيسون_باث_جسونباث_JSON_مسار_ماك_داتوم` | `jsonpath_ng.jsonpath.JSONPath.make_datum` | دالة |
| `جيسون_باث_جسونباث_اوتو_يد_فور_داتوم` | `jsonpath_ng.jsonpath.AutoIdForDatum` | دالة |
| `جيسون_باث_جسونباث_اوتو_يد_فور_داتوم_ين_كونتيكست` | `jsonpath_ng.jsonpath.AutoIdForDatum.in_context` | دالة |
| `جيسون_باث_جسونباث_بارينت` | `jsonpath_ng.jsonpath.Parent` | دالة |
| `جيسون_باث_جسونباث_بارينت_جد` | `jsonpath_ng.jsonpath.Parent.find` | دالة |
| `جيسون_باث_جسونباث_تشيلد` | `jsonpath_ng.jsonpath.Child` | دالة |
| `جيسون_باث_جسونباث_تشيلد_جد` | `jsonpath_ng.jsonpath.Child.find` | دالة |
| `جيسون_باث_جسونباث_تشيلد_جد_ور_إنشاء` | `jsonpath_ng.jsonpath.Child.find_or_create` | دالة |
| `جيسون_باث_جسونباث_تشيلد_حدّث` | `jsonpath_ng.jsonpath.Child.update` | دالة |
| `جيسون_باث_جسونباث_تشيلد_حدّث_ور_إنشاء` | `jsonpath_ng.jsonpath.Child.update_or_create` | دالة |
| `جيسون_باث_جسونباث_تشيلد_صفّي` | `jsonpath_ng.jsonpath.Child.filter` | دالة |
| `جيسون_باث_جسونباث_ثيس` | `jsonpath_ng.jsonpath.This` | دالة |
| `جيسون_باث_جسونباث_ثيس_جد` | `jsonpath_ng.jsonpath.This.find` | دالة |
| `جيسون_باث_جسونباث_ثيس_حدّث` | `jsonpath_ng.jsonpath.This.update` | دالة |
| `جيسون_باث_جسونباث_ثيس_صفّي` | `jsonpath_ng.jsonpath.This.filter` | دالة |
| `جيسون_باث_جسونباث_داتوم_ين_كونتيكست` | `jsonpath_ng.jsonpath.DatumInContext` | دالة |
| `جيسون_باث_جسونباث_داتوم_ين_كونتيكست_وراب` | `jsonpath_ng.jsonpath.DatumInContext.wrap` | دالة |
| `جيسون_باث_جسونباث_داتوم_ين_كونتيكست_ين_كونتيكست` | `jsonpath_ng.jsonpath.DatumInContext.in_context` | دالة |
| `جيسون_باث_جسونباث_ديسيندانتس` | `jsonpath_ng.jsonpath.Descendants` | دالة |
| `جيسون_باث_جسونباث_ديسيندانتس_جد` | `jsonpath_ng.jsonpath.Descendants.find` | دالة |
| `جيسون_باث_جسونباث_ديسيندانتس_حدّث` | `jsonpath_ng.jsonpath.Descendants.update` | دالة |
| `جيسون_باث_جسونباث_ديسيندانتس_صفّي` | `jsonpath_ng.jsonpath.Descendants.filter` | دالة |
| `جيسون_باث_جسونباث_ديسيندانتس_يس_سينجولار` | `jsonpath_ng.jsonpath.Descendants.is_singular` | دالة |
| `جيسون_باث_جسونباث_روت` | `jsonpath_ng.jsonpath.Root` | دالة |
| `جيسون_باث_جسونباث_روت_جد` | `jsonpath_ng.jsonpath.Root.find` | دالة |
| `جيسون_باث_جسونباث_روت_حدّث` | `jsonpath_ng.jsonpath.Root.update` | دالة |
| `جيسون_باث_جسونباث_روت_صفّي` | `jsonpath_ng.jsonpath.Root.filter` | دالة |
| `جيسون_باث_جسونباث_شريحة` | `jsonpath_ng.jsonpath.Slice` | دالة |
| `جيسون_باث_جسونباث_شريحة_جد` | `jsonpath_ng.jsonpath.Slice.find` | دالة |
| `جيسون_باث_جسونباث_شريحة_حدّث` | `jsonpath_ng.jsonpath.Slice.update` | دالة |
| `جيسون_باث_جسونباث_شريحة_صفّي` | `jsonpath_ng.jsonpath.Slice.filter` | دالة |
| `جيسون_باث_جسونباث_فهرس` | `jsonpath_ng.jsonpath.Index` | دالة |
| `جيسون_باث_جسونباث_فهرس_جد` | `jsonpath_ng.jsonpath.Index.find` | دالة |
| `جيسون_باث_جسونباث_فهرس_جد_ور_إنشاء` | `jsonpath_ng.jsonpath.Index.find_or_create` | دالة |
| `جيسون_باث_جسونباث_فهرس_حدّث` | `jsonpath_ng.jsonpath.Index.update` | دالة |
| `جيسون_باث_جسونباث_فهرس_حدّث_ور_إنشاء` | `jsonpath_ng.jsonpath.Index.update_or_create` | دالة |
| `جيسون_باث_جسونباث_فهرس_صفّي` | `jsonpath_ng.jsonpath.Index.filter` | دالة |
| `جيسون_باث_جسونباث_فيلدس` | `jsonpath_ng.jsonpath.Fields` | دالة |
| `جيسون_باث_جسونباث_فيلدس_جد` | `jsonpath_ng.jsonpath.Fields.find` | دالة |
| `جيسون_باث_جسونباث_فيلدس_جد_ور_إنشاء` | `jsonpath_ng.jsonpath.Fields.find_or_create` | دالة |
| `جيسون_باث_جسونباث_فيلدس_جلب_فيلد_داتوم` | `jsonpath_ng.jsonpath.Fields.get_field_datum` | دالة |
| `جيسون_باث_جسونباث_فيلدس_حدّث` | `jsonpath_ng.jsonpath.Fields.update` | دالة |
| `جيسون_باث_جسونباث_فيلدس_حدّث_ور_إنشاء` | `jsonpath_ng.jsonpath.Fields.update_or_create` | دالة |
| `جيسون_باث_جسونباث_فيلدس_ريفيد_فيلدس` | `jsonpath_ng.jsonpath.Fields.reified_fields` | دالة |
| `جيسون_باث_جسونباث_فيلدس_صفّي` | `jsonpath_ng.jsonpath.Fields.filter` | دالة |
| `جيسون_باث_جسونباث_وهير` | `jsonpath_ng.jsonpath.Where` | دالة |
| `جيسون_باث_جسونباث_وهير_جد` | `jsonpath_ng.jsonpath.Where.find` | دالة |
| `جيسون_باث_جسونباث_وهير_حدّث` | `jsonpath_ng.jsonpath.Where.update` | دالة |
| `جيسون_باث_جسونباث_وهير_صفّي` | `jsonpath_ng.jsonpath.Where.filter` | دالة |
| `جيسون_باث_جسونباث_وهير_نوت` | `jsonpath_ng.jsonpath.WhereNot` | دالة |
| `جيسون_باث_جسونباث_وهير_نوت_جد` | `jsonpath_ng.jsonpath.WhereNot.find` | دالة |
| `جيسون_باث_جسونباث_ويلدكارد` | `jsonpath_ng.jsonpath.Wildcard` | دالة |
| `جيسون_باث_جسونباث_ويلدكارد_جد` | `jsonpath_ng.jsonpath.Wildcard.find` | دالة |
| `جيسون_باث_جسونباث_ويلدكارد_حدّث` | `jsonpath_ng.jsonpath.Wildcard.update` | دالة |
| `جيسون_باث_جسونباث_ويلدكارد_حدّث_ور_إنشاء` | `jsonpath_ng.jsonpath.Wildcard.update_or_create` | دالة |
| `جيسون_باث_جسونباث_ويلدكارد_صفّي` | `jsonpath_ng.jsonpath.Wildcard.filter` | دالة |
| `جيسون_باث_ليكسير_جسون_مسار_ليكسير` | `jsonpath_ng.lexer.JsonPathLexer` | دالة |
| `جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_ID` | `jsonpath_ng.lexer.JsonPathLexer.t_ID` | دالة |
| `جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_باكوت` | `jsonpath_ng.lexer.JsonPathLexer.t_backquote` | دالة |
| `جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_باكوت_خطأ` | `jsonpath_ng.lexer.JsonPathLexer.t_backquote_error` | دالة |
| `جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_باكوت_كونتينت` | `jsonpath_ng.lexer.JsonPathLexer.t_backquote_content` | دالة |
| `جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_باكوت_نهاية` | `jsonpath_ng.lexer.JsonPathLexer.t_backquote_end` | دالة |
| `جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_باكوت_يسكاب` | `jsonpath_ng.lexer.JsonPathLexer.t_backquote_escape` | دالة |
| `جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_خطأ` | `jsonpath_ng.lexer.JsonPathLexer.t_error` | دالة |
| `جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_داوبليكوت` | `jsonpath_ng.lexer.JsonPathLexer.t_doublequote` | دالة |
| `جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_داوبليكوت_خطأ` | `jsonpath_ng.lexer.JsonPathLexer.t_doublequote_error` | دالة |
| `جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_داوبليكوت_كونتينت` | `jsonpath_ng.lexer.JsonPathLexer.t_doublequote_content` | دالة |
| `جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_داوبليكوت_نهاية` | `jsonpath_ng.lexer.JsonPathLexer.t_doublequote_end` | دالة |
| `جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_داوبليكوت_يسكاب` | `jsonpath_ng.lexer.JsonPathLexer.t_doublequote_escape` | دالة |
| `جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_رقم` | `jsonpath_ng.lexer.JsonPathLexer.t_NUMBER` | دالة |
| `جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_سينجليكوت` | `jsonpath_ng.lexer.JsonPathLexer.t_singlequote` | دالة |
| `جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_سينجليكوت_خطأ` | `jsonpath_ng.lexer.JsonPathLexer.t_singlequote_error` | دالة |
| `جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_سينجليكوت_كونتينت` | `jsonpath_ng.lexer.JsonPathLexer.t_singlequote_content` | دالة |
| `جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_سينجليكوت_نهاية` | `jsonpath_ng.lexer.JsonPathLexer.t_singlequote_end` | دالة |
| `جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_سينجليكوت_يسكاب` | `jsonpath_ng.lexer.JsonPathLexer.t_singlequote_escape` | دالة |
| `جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_نيولين` | `jsonpath_ng.lexer.JsonPathLexer.t_newline` | دالة |
| `جيسون_باث_ليكسير_جسون_مسار_ليكسير_توكينيز` | `jsonpath_ng.lexer.JsonPathLexer.tokenize` | دالة |
| `جيسون_باث_يكست_اريثميتيك_وبيراتيون` | `jsonpath_ng.ext.arithmetic.Operation` | دالة |
| `جيسون_باث_يكست_اريثميتيك_وبيراتيون_جد` | `jsonpath_ng.ext.arithmetic.Operation.find` | دالة |
| `جيسون_باث_يكست_بارسير_بارس` | `jsonpath_ng.ext.parser.parse` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_اند_يكسبريسيونس_امبيرساند` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_and_expressions_ampersand` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_اند_يكسبريسيونس_اند` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_and_expressions_and` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_اند_يكسبريسيونس_وبيراند` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_and_expressions_operand` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_جسونباث_ثيس` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_jsonpath_this` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_جسونباث_ديسيندانت_صفّي` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_jsonpath_descendant_filter` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_جسونباث_رتّب` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_jsonpath_sort` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_جسونباث_صفّي` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_jsonpath_filter` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_جسونباث_ناميد_وبيراتور` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_jsonpath_named_operator` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_جسونباث_وبيراتور_جسونباث` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_jsonpath_operator_jsonpath` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_رتّب` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_sort` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_سورتس_رتّب` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_sorts_sort` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_سورتس_فاصلة` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_sorts_comma` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_سينجولار_اسم` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_singular_name` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_سينجولار_كويري_اسم` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_singular_query_name` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_سينجولار_كويري_براكيتيد_اسم` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_singular_query_bracketed_name` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_سينجولار_كويري_فهرس` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_singular_query_index` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_سينجولار_كويري_يدينتيفير` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_singular_query_identifier` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_صفّي` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_filter` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_فيلدس_منطقي` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_fields_bool` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_فيلدس_نول` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_fields_null` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_وبيراتور` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_operator` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_وبيراند_بارينس` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_operand_parens` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_وبيراند_يكسبريسيون` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_operand_expression` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_يكسبريسيون` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_expression` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_يكسبريسيون_نوت` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_expression_not` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_يكسبريسيونس_اند_يكسبريسيونس` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_expressions_and_expressions` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_يكسبريسيونس_ور` | `jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_expressions_or` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_ليكسير` | `jsonpath_ng.ext.parser.ExtendedJsonPathLexer` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_ليكسير_ت_BOOL` | `jsonpath_ng.ext.parser.ExtendedJsonPathLexer.t_BOOL` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_ليكسير_ت_FLOAT` | `jsonpath_ng.ext.parser.ExtendedJsonPathLexer.t_FLOAT` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_ليكسير_ت_ID` | `jsonpath_ng.ext.parser.ExtendedJsonPathLexer.t_ID` | دالة |
| `جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_ليكسير_ت_SORT_ديريكتيون` | `jsonpath_ng.ext.parser.ExtendedJsonPathLexer.t_SORT_DIRECTION` | دالة |
| `جيسون_باث_يكست_صفّي_اند` | `jsonpath_ng.ext.filter.And` | دالة |
| `جيسون_باث_يكست_صفّي_اند_جد` | `jsonpath_ng.ext.filter.And.find` | دالة |
| `جيسون_باث_يكست_صفّي_صفّي` | `jsonpath_ng.ext.filter.Filter` | دالة |
| `جيسون_باث_يكست_صفّي_صفّي_جد` | `jsonpath_ng.ext.filter.Filter.find` | دالة |
| `جيسون_باث_يكست_صفّي_صفّي_حدّث` | `jsonpath_ng.ext.filter.Filter.update` | دالة |
| `جيسون_باث_يكست_صفّي_صفّي_صفّي` | `jsonpath_ng.ext.filter.Filter.filter` | دالة |
| `جيسون_باث_يكست_صفّي_ور` | `jsonpath_ng.ext.filter.Or` | دالة |
| `جيسون_باث_يكست_صفّي_ور_جد` | `jsonpath_ng.ext.filter.Or.find` | دالة |
| `جيسون_باث_يكست_صفّي_يكسبريسيون` | `jsonpath_ng.ext.filter.Expression` | دالة |
| `جيسون_باث_يكست_صفّي_يكسبريسيون_جد` | `jsonpath_ng.ext.filter.Expression.find` | دالة |
| `جيسون_باث_يكست_نص_ديفينتيون_ينفاليد` | `jsonpath_ng.ext.string.DefintionInvalid` | دالة |
| `جيسون_باث_يكست_نص_سوب` | `jsonpath_ng.ext.string.Sub` | دالة |
| `جيسون_باث_يكست_نص_سوب_جد` | `jsonpath_ng.ext.string.Sub.find` | دالة |
| `جيسون_باث_يكست_نص_قسّم` | `jsonpath_ng.ext.string.Split` | دالة |
| `جيسون_باث_يكست_نص_قسّم_جد` | `jsonpath_ng.ext.string.Split.find` | دالة |
| `جيسون_باث_يكست_نص_نص` | `jsonpath_ng.ext.string.Str` | دالة |
| `جيسون_باث_يكست_نص_نص_جد` | `jsonpath_ng.ext.string.Str.find` | دالة |
| `جيسون_باث_يكست_يتيرابل_طول` | `jsonpath_ng.ext.iterable.Len` | دالة |
| `جيسون_باث_يكست_يتيرابل_طول_جد` | `jsonpath_ng.ext.iterable.Len.find` | دالة |
| `جيسون_باث_يكست_يتيرابل_مرتب_ثيس` | `jsonpath_ng.ext.iterable.SortedThis` | دالة |
| `جيسون_باث_يكست_يتيرابل_مرتب_ثيس_جد` | `jsonpath_ng.ext.iterable.SortedThis.find` | دالة |
| `جيسون_باث_يكست_يتيرابل_مسار` | `jsonpath_ng.ext.iterable.Path` | دالة |
| `جيسون_باث_يكست_يتيرابل_مسار_جد` | `jsonpath_ng.ext.iterable.Path.find` | دالة |
| `جيسون_باث_يكست_يتيرابل_مفاتيح` | `jsonpath_ng.ext.iterable.Keys` | دالة |
| `جيسون_باث_يكست_يتيرابل_مفاتيح_جد` | `jsonpath_ng.ext.iterable.Keys.find` | دالة |
| `جيسون_باث_يكسيبتيونس_JSON_مسار_خطأ` | `jsonpath_ng.exceptions.JSONPathError` | دالة |
| `جيسون_باث_يكسيبتيونس_جسون_مسار_بارسير_خطأ` | `jsonpath_ng.exceptions.JsonPathParserError` | دالة |
| `جيسون_باث_يكسيبتيونس_جسون_مسار_ليكسير_خطأ` | `jsonpath_ng.exceptions.JsonPathLexerError` | دالة |
