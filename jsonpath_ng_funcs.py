"""مولّد تلقائياً — مكتبة jsonpath_ng لـ APL.

استعلام JSONPath.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonpath_ng، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONPATH_NG_FUNCS = {
    "جيسون_باث_بارسير_بارس": "jsonpath_ng.parser.parse",
    "جيسون_باث_بارسير_جسون_مسار_بارسير": "jsonpath_ng.parser.JsonPathParser",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_ب_جسونباث_بارينس": "jsonpath_ng.parser.JsonPathParser.p_jsonpath_parens",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_ب_جسونباث_بينوب": "jsonpath_ng.parser.JsonPathParser.p_jsonpath_binop",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_ب_جسونباث_تشيلد_سليسيبراكيتس": "jsonpath_ng.parser.JsonPathParser.p_jsonpath_child_slicebrackets",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_ب_جسونباث_تشيلد_فيلدبراكيتس": "jsonpath_ng.parser.JsonPathParser.p_jsonpath_child_fieldbrackets",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_ب_جسونباث_تشيلد_يدكسبراكيتس": "jsonpath_ng.parser.JsonPathParser.p_jsonpath_child_idxbrackets",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_ب_جسونباث_روت": "jsonpath_ng.parser.JsonPathParser.p_jsonpath_root",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_ب_جسونباث_شريحة": "jsonpath_ng.parser.JsonPathParser.p_jsonpath_slice",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_ب_جسونباث_فيلدبراكيتس": "jsonpath_ng.parser.JsonPathParser.p_jsonpath_fieldbrackets",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_ب_جسونباث_فيلدس": "jsonpath_ng.parser.JsonPathParser.p_jsonpath_fields",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_ب_جسونباث_ناميد_وبيراتور": "jsonpath_ng.parser.JsonPathParser.p_jsonpath_named_operator",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_ب_جسونباث_يدكس": "jsonpath_ng.parser.JsonPathParser.p_jsonpath_idx",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_ب_خطأ": "jsonpath_ng.parser.JsonPathParser.p_error",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_ب_شريحة": "jsonpath_ng.parser.JsonPathParser.p_slice",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_ب_شريحة_أي": "jsonpath_ng.parser.JsonPathParser.p_slice_any",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_ب_فيلدس_فاصلة": "jsonpath_ng.parser.JsonPathParser.p_fields_comma",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_ب_فيلدس_ور_أي": "jsonpath_ng.parser.JsonPathParser.p_fields_or_any",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_ب_فيلدس_يد": "jsonpath_ng.parser.JsonPathParser.p_fields_id",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_ب_ميب_صحيح": "jsonpath_ng.parser.JsonPathParser.p_maybe_int",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_ب_يدكس": "jsonpath_ng.parser.JsonPathParser.p_idx",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_ب_يدكس_فاصلة": "jsonpath_ng.parser.JsonPathParser.p_idx_comma",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_ب_يمبتي": "jsonpath_ng.parser.JsonPathParser.p_empty",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_بارس": "jsonpath_ng.parser.JsonPathParser.parse",
    "جيسون_باث_بارسير_جسون_مسار_بارسير_بارس_توكين_تدفق": "jsonpath_ng.parser.JsonPathParser.parse_token_stream",
    "جيسون_باث_بارسير_مكرر_إلى_توكين_تدفق": "jsonpath_ng.parser.IteratorToTokenStream",
    "جيسون_باث_بارسير_مكرر_إلى_توكين_تدفق_توكين": "jsonpath_ng.parser.IteratorToTokenStream.token",
    "جيسون_باث_بين_جسونباث_مين": "jsonpath_ng.bin.jsonpath.main",
    "جيسون_باث_جسونباث_JSON_مسار": "jsonpath_ng.jsonpath.JSONPath",
    "جيسون_باث_جسونباث_JSON_مسار_تشيلد": "jsonpath_ng.jsonpath.JSONPath.child",
    "جيسون_باث_جسونباث_JSON_مسار_جد": "jsonpath_ng.jsonpath.JSONPath.find",
    "جيسون_باث_جسونباث_JSON_مسار_جد_ور_إنشاء": "jsonpath_ng.jsonpath.JSONPath.find_or_create",
    "جيسون_باث_جسونباث_JSON_مسار_حدّث": "jsonpath_ng.jsonpath.JSONPath.update",
    "جيسون_باث_جسونباث_JSON_مسار_حدّث_ور_إنشاء": "jsonpath_ng.jsonpath.JSONPath.update_or_create",
    "جيسون_باث_جسونباث_JSON_مسار_صفّي": "jsonpath_ng.jsonpath.JSONPath.filter",
    "جيسون_باث_جسونباث_JSON_مسار_ماك_داتوم": "jsonpath_ng.jsonpath.JSONPath.make_datum",
    "جيسون_باث_جسونباث_اوتو_يد_فور_داتوم": "jsonpath_ng.jsonpath.AutoIdForDatum",
    "جيسون_باث_جسونباث_اوتو_يد_فور_داتوم_ين_كونتيكست": "jsonpath_ng.jsonpath.AutoIdForDatum.in_context",
    "جيسون_باث_جسونباث_بارينت": "jsonpath_ng.jsonpath.Parent",
    "جيسون_باث_جسونباث_بارينت_جد": "jsonpath_ng.jsonpath.Parent.find",
    "جيسون_باث_جسونباث_تشيلد": "jsonpath_ng.jsonpath.Child",
    "جيسون_باث_جسونباث_تشيلد_جد": "jsonpath_ng.jsonpath.Child.find",
    "جيسون_باث_جسونباث_تشيلد_جد_ور_إنشاء": "jsonpath_ng.jsonpath.Child.find_or_create",
    "جيسون_باث_جسونباث_تشيلد_حدّث": "jsonpath_ng.jsonpath.Child.update",
    "جيسون_باث_جسونباث_تشيلد_حدّث_ور_إنشاء": "jsonpath_ng.jsonpath.Child.update_or_create",
    "جيسون_باث_جسونباث_تشيلد_صفّي": "jsonpath_ng.jsonpath.Child.filter",
    "جيسون_باث_جسونباث_ثيس": "jsonpath_ng.jsonpath.This",
    "جيسون_باث_جسونباث_ثيس_جد": "jsonpath_ng.jsonpath.This.find",
    "جيسون_باث_جسونباث_ثيس_حدّث": "jsonpath_ng.jsonpath.This.update",
    "جيسون_باث_جسونباث_ثيس_صفّي": "jsonpath_ng.jsonpath.This.filter",
    "جيسون_باث_جسونباث_داتوم_ين_كونتيكست": "jsonpath_ng.jsonpath.DatumInContext",
    "جيسون_باث_جسونباث_داتوم_ين_كونتيكست_وراب": "jsonpath_ng.jsonpath.DatumInContext.wrap",
    "جيسون_باث_جسونباث_داتوم_ين_كونتيكست_ين_كونتيكست": "jsonpath_ng.jsonpath.DatumInContext.in_context",
    "جيسون_باث_جسونباث_ديسيندانتس": "jsonpath_ng.jsonpath.Descendants",
    "جيسون_باث_جسونباث_ديسيندانتس_جد": "jsonpath_ng.jsonpath.Descendants.find",
    "جيسون_باث_جسونباث_ديسيندانتس_حدّث": "jsonpath_ng.jsonpath.Descendants.update",
    "جيسون_باث_جسونباث_ديسيندانتس_صفّي": "jsonpath_ng.jsonpath.Descendants.filter",
    "جيسون_باث_جسونباث_ديسيندانتس_يس_سينجولار": "jsonpath_ng.jsonpath.Descendants.is_singular",
    "جيسون_باث_جسونباث_روت": "jsonpath_ng.jsonpath.Root",
    "جيسون_باث_جسونباث_روت_جد": "jsonpath_ng.jsonpath.Root.find",
    "جيسون_باث_جسونباث_روت_حدّث": "jsonpath_ng.jsonpath.Root.update",
    "جيسون_باث_جسونباث_روت_صفّي": "jsonpath_ng.jsonpath.Root.filter",
    "جيسون_باث_جسونباث_شريحة": "jsonpath_ng.jsonpath.Slice",
    "جيسون_باث_جسونباث_شريحة_جد": "jsonpath_ng.jsonpath.Slice.find",
    "جيسون_باث_جسونباث_شريحة_حدّث": "jsonpath_ng.jsonpath.Slice.update",
    "جيسون_باث_جسونباث_شريحة_صفّي": "jsonpath_ng.jsonpath.Slice.filter",
    "جيسون_باث_جسونباث_فهرس": "jsonpath_ng.jsonpath.Index",
    "جيسون_باث_جسونباث_فهرس_جد": "jsonpath_ng.jsonpath.Index.find",
    "جيسون_باث_جسونباث_فهرس_جد_ور_إنشاء": "jsonpath_ng.jsonpath.Index.find_or_create",
    "جيسون_باث_جسونباث_فهرس_حدّث": "jsonpath_ng.jsonpath.Index.update",
    "جيسون_باث_جسونباث_فهرس_حدّث_ور_إنشاء": "jsonpath_ng.jsonpath.Index.update_or_create",
    "جيسون_باث_جسونباث_فهرس_صفّي": "jsonpath_ng.jsonpath.Index.filter",
    "جيسون_باث_جسونباث_فيلدس": "jsonpath_ng.jsonpath.Fields",
    "جيسون_باث_جسونباث_فيلدس_جد": "jsonpath_ng.jsonpath.Fields.find",
    "جيسون_باث_جسونباث_فيلدس_جد_ور_إنشاء": "jsonpath_ng.jsonpath.Fields.find_or_create",
    "جيسون_باث_جسونباث_فيلدس_جلب_فيلد_داتوم": "jsonpath_ng.jsonpath.Fields.get_field_datum",
    "جيسون_باث_جسونباث_فيلدس_حدّث": "jsonpath_ng.jsonpath.Fields.update",
    "جيسون_باث_جسونباث_فيلدس_حدّث_ور_إنشاء": "jsonpath_ng.jsonpath.Fields.update_or_create",
    "جيسون_باث_جسونباث_فيلدس_ريفيد_فيلدس": "jsonpath_ng.jsonpath.Fields.reified_fields",
    "جيسون_باث_جسونباث_فيلدس_صفّي": "jsonpath_ng.jsonpath.Fields.filter",
    "جيسون_باث_جسونباث_وهير": "jsonpath_ng.jsonpath.Where",
    "جيسون_باث_جسونباث_وهير_جد": "jsonpath_ng.jsonpath.Where.find",
    "جيسون_باث_جسونباث_وهير_حدّث": "jsonpath_ng.jsonpath.Where.update",
    "جيسون_باث_جسونباث_وهير_صفّي": "jsonpath_ng.jsonpath.Where.filter",
    "جيسون_باث_جسونباث_وهير_نوت": "jsonpath_ng.jsonpath.WhereNot",
    "جيسون_باث_جسونباث_وهير_نوت_جد": "jsonpath_ng.jsonpath.WhereNot.find",
    "جيسون_باث_جسونباث_ويلدكارد": "jsonpath_ng.jsonpath.Wildcard",
    "جيسون_باث_جسونباث_ويلدكارد_جد": "jsonpath_ng.jsonpath.Wildcard.find",
    "جيسون_باث_جسونباث_ويلدكارد_حدّث": "jsonpath_ng.jsonpath.Wildcard.update",
    "جيسون_باث_جسونباث_ويلدكارد_حدّث_ور_إنشاء": "jsonpath_ng.jsonpath.Wildcard.update_or_create",
    "جيسون_باث_جسونباث_ويلدكارد_صفّي": "jsonpath_ng.jsonpath.Wildcard.filter",
    "جيسون_باث_ليكسير_جسون_مسار_ليكسير": "jsonpath_ng.lexer.JsonPathLexer",
    "جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_ID": "jsonpath_ng.lexer.JsonPathLexer.t_ID",
    "جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_باكوت": "jsonpath_ng.lexer.JsonPathLexer.t_backquote",
    "جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_باكوت_خطأ": "jsonpath_ng.lexer.JsonPathLexer.t_backquote_error",
    "جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_باكوت_كونتينت": "jsonpath_ng.lexer.JsonPathLexer.t_backquote_content",
    "جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_باكوت_نهاية": "jsonpath_ng.lexer.JsonPathLexer.t_backquote_end",
    "جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_باكوت_يسكاب": "jsonpath_ng.lexer.JsonPathLexer.t_backquote_escape",
    "جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_خطأ": "jsonpath_ng.lexer.JsonPathLexer.t_error",
    "جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_داوبليكوت": "jsonpath_ng.lexer.JsonPathLexer.t_doublequote",
    "جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_داوبليكوت_خطأ": "jsonpath_ng.lexer.JsonPathLexer.t_doublequote_error",
    "جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_داوبليكوت_كونتينت": "jsonpath_ng.lexer.JsonPathLexer.t_doublequote_content",
    "جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_داوبليكوت_نهاية": "jsonpath_ng.lexer.JsonPathLexer.t_doublequote_end",
    "جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_داوبليكوت_يسكاب": "jsonpath_ng.lexer.JsonPathLexer.t_doublequote_escape",
    "جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_رقم": "jsonpath_ng.lexer.JsonPathLexer.t_NUMBER",
    "جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_سينجليكوت": "jsonpath_ng.lexer.JsonPathLexer.t_singlequote",
    "جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_سينجليكوت_خطأ": "jsonpath_ng.lexer.JsonPathLexer.t_singlequote_error",
    "جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_سينجليكوت_كونتينت": "jsonpath_ng.lexer.JsonPathLexer.t_singlequote_content",
    "جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_سينجليكوت_نهاية": "jsonpath_ng.lexer.JsonPathLexer.t_singlequote_end",
    "جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_سينجليكوت_يسكاب": "jsonpath_ng.lexer.JsonPathLexer.t_singlequote_escape",
    "جيسون_باث_ليكسير_جسون_مسار_ليكسير_ت_نيولين": "jsonpath_ng.lexer.JsonPathLexer.t_newline",
    "جيسون_باث_ليكسير_جسون_مسار_ليكسير_توكينيز": "jsonpath_ng.lexer.JsonPathLexer.tokenize",
    "جيسون_باث_يكست_اريثميتيك_وبيراتيون": "jsonpath_ng.ext.arithmetic.Operation",
    "جيسون_باث_يكست_اريثميتيك_وبيراتيون_جد": "jsonpath_ng.ext.arithmetic.Operation.find",
    "جيسون_باث_يكست_بارسير_بارس": "jsonpath_ng.ext.parser.parse",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير": "jsonpath_ng.ext.parser.ExtendedJsonPathParser",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_اند_يكسبريسيونس_امبيرساند": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_and_expressions_ampersand",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_اند_يكسبريسيونس_اند": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_and_expressions_and",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_اند_يكسبريسيونس_وبيراند": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_and_expressions_operand",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_جسونباث_ثيس": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_jsonpath_this",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_جسونباث_ديسيندانت_صفّي": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_jsonpath_descendant_filter",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_جسونباث_رتّب": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_jsonpath_sort",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_جسونباث_صفّي": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_jsonpath_filter",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_جسونباث_ناميد_وبيراتور": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_jsonpath_named_operator",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_جسونباث_وبيراتور_جسونباث": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_jsonpath_operator_jsonpath",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_رتّب": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_sort",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_سورتس_رتّب": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_sorts_sort",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_سورتس_فاصلة": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_sorts_comma",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_سينجولار_اسم": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_singular_name",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_سينجولار_كويري_اسم": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_singular_query_name",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_سينجولار_كويري_براكيتيد_اسم": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_singular_query_bracketed_name",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_سينجولار_كويري_فهرس": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_singular_query_index",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_سينجولار_كويري_يدينتيفير": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_singular_query_identifier",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_صفّي": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_filter",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_فيلدس_منطقي": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_fields_bool",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_فيلدس_نول": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_fields_null",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_وبيراتور": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_operator",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_وبيراند_بارينس": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_operand_parens",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_وبيراند_يكسبريسيون": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_operand_expression",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_يكسبريسيون": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_expression",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_يكسبريسيون_نوت": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_expression_not",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_يكسبريسيونس_اند_يكسبريسيونس": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_expressions_and_expressions",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_بارسير_ب_يكسبريسيونس_ور": "jsonpath_ng.ext.parser.ExtendedJsonPathParser.p_expressions_or",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_ليكسير": "jsonpath_ng.ext.parser.ExtendedJsonPathLexer",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_ليكسير_ت_BOOL": "jsonpath_ng.ext.parser.ExtendedJsonPathLexer.t_BOOL",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_ليكسير_ت_FLOAT": "jsonpath_ng.ext.parser.ExtendedJsonPathLexer.t_FLOAT",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_ليكسير_ت_ID": "jsonpath_ng.ext.parser.ExtendedJsonPathLexer.t_ID",
    "جيسون_باث_يكست_بارسير_يكستينديد_جسون_مسار_ليكسير_ت_SORT_ديريكتيون": "jsonpath_ng.ext.parser.ExtendedJsonPathLexer.t_SORT_DIRECTION",
    "جيسون_باث_يكست_صفّي_اند": "jsonpath_ng.ext.filter.And",
    "جيسون_باث_يكست_صفّي_اند_جد": "jsonpath_ng.ext.filter.And.find",
    "جيسون_باث_يكست_صفّي_صفّي": "jsonpath_ng.ext.filter.Filter",
    "جيسون_باث_يكست_صفّي_صفّي_جد": "jsonpath_ng.ext.filter.Filter.find",
    "جيسون_باث_يكست_صفّي_صفّي_حدّث": "jsonpath_ng.ext.filter.Filter.update",
    "جيسون_باث_يكست_صفّي_صفّي_صفّي": "jsonpath_ng.ext.filter.Filter.filter",
    "جيسون_باث_يكست_صفّي_ور": "jsonpath_ng.ext.filter.Or",
    "جيسون_باث_يكست_صفّي_ور_جد": "jsonpath_ng.ext.filter.Or.find",
    "جيسون_باث_يكست_صفّي_يكسبريسيون": "jsonpath_ng.ext.filter.Expression",
    "جيسون_باث_يكست_صفّي_يكسبريسيون_جد": "jsonpath_ng.ext.filter.Expression.find",
    "جيسون_باث_يكست_نص_ديفينتيون_ينفاليد": "jsonpath_ng.ext.string.DefintionInvalid",
    "جيسون_باث_يكست_نص_سوب": "jsonpath_ng.ext.string.Sub",
    "جيسون_باث_يكست_نص_سوب_جد": "jsonpath_ng.ext.string.Sub.find",
    "جيسون_باث_يكست_نص_قسّم": "jsonpath_ng.ext.string.Split",
    "جيسون_باث_يكست_نص_قسّم_جد": "jsonpath_ng.ext.string.Split.find",
    "جيسون_باث_يكست_نص_نص": "jsonpath_ng.ext.string.Str",
    "جيسون_باث_يكست_نص_نص_جد": "jsonpath_ng.ext.string.Str.find",
    "جيسون_باث_يكست_يتيرابل_طول": "jsonpath_ng.ext.iterable.Len",
    "جيسون_باث_يكست_يتيرابل_طول_جد": "jsonpath_ng.ext.iterable.Len.find",
    "جيسون_باث_يكست_يتيرابل_مرتب_ثيس": "jsonpath_ng.ext.iterable.SortedThis",
    "جيسون_باث_يكست_يتيرابل_مرتب_ثيس_جد": "jsonpath_ng.ext.iterable.SortedThis.find",
    "جيسون_باث_يكست_يتيرابل_مسار": "jsonpath_ng.ext.iterable.Path",
    "جيسون_باث_يكست_يتيرابل_مسار_جد": "jsonpath_ng.ext.iterable.Path.find",
    "جيسون_باث_يكست_يتيرابل_مفاتيح": "jsonpath_ng.ext.iterable.Keys",
    "جيسون_باث_يكست_يتيرابل_مفاتيح_جد": "jsonpath_ng.ext.iterable.Keys.find",
    "جيسون_باث_يكسيبتيونس_JSON_مسار_خطأ": "jsonpath_ng.exceptions.JSONPathError",
    "جيسون_باث_يكسيبتيونس_جسون_مسار_بارسير_خطأ": "jsonpath_ng.exceptions.JsonPathParserError",
    "جيسون_باث_يكسيبتيونس_جسون_مسار_ليكسير_خطأ": "jsonpath_ng.exceptions.JsonPathLexerError",
}

JSONPATH_NG_CONSTS = {
}

IMPORT_MODULES = ['jsonpath_ng', 'jsonpath_ng.bin.jsonpath', 'jsonpath_ng.exceptions', 'jsonpath_ng.ext.arithmetic', 'jsonpath_ng.ext.filter', 'jsonpath_ng.ext.iterable', 'jsonpath_ng.ext.parser', 'jsonpath_ng.ext.string', 'jsonpath_ng.jsonpath', 'jsonpath_ng.lexer', 'jsonpath_ng.parser']
IMPORT_CHECK = r"(?<![\w.])(?:jsonpath_ng)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONPATH_NG_HELP = [
    "# jsonpath_ng - استعلام JSONPath",
]

_JSONPATH_NG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonpath_ng_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONPATH_NG_CONSTS:
        return JSONPATH_NG_CONSTS[word]
    if word in JSONPATH_NG_FUNCS:
        return JSONPATH_NG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONPATH_NG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONPATH_NG_TOKEN.sub(_jsonpath_ng_replace, text)
