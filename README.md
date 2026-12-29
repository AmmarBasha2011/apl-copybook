Last updated: 2026-12-16

# مكتبة copybook للغة APL

مكتبة copybook للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `copybook`.

## التثبيت

```
عمار مكتبة تحميل copybook
```

أو من داخل مشروعك:

```apl
استورد copybook
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `copybook`، فلازم تكون متسطبة:

```
pip install copybook
```

## الكلمات اللي بتضيفها

**13 عنصراً عربياً** (الدوال: 12، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوبيبوك_فيلد_جمّع_فيلد_جمّع` | `copybook.field_group.FieldGroup` | دالة |
| `كوبيبوك_فيلد_جمّع_فيلد_جمّع_جلب_إجمالي_طول` | `copybook.field_group.FieldGroup.get_total_length` | دالة |
| `كوبيبوك_فيلد_جمّع_فيلد_جمّع_جلب_تشيلد_حسب_اسم` | `copybook.field_group.FieldGroup.get_child_by_name` | دالة |
| `كوبيبوك_فيلد_جمّع_فيلد_جمّع_سطّح` | `copybook.field_group.FieldGroup.flatten` | دالة |
| `كوبيبوك_فيلد_جمّع_فيلد_جمّع_كالكولات_بوسيتيونس` | `copybook.field_group.FieldGroup.calculate_positions` | دالة |
| `كوبيبوك_فيلد_فيلد` | `copybook.field.Field` | دالة |
| `كوبيبوك_فيلد_فيلد_بارس` | `copybook.field.Field.parse` | دالة |
| `كوبيبوك_فيلد_فيلد_جلب_إجمالي_طول` | `copybook.field.Field.get_total_length` | دالة |
| `كوبيبوك_كوبيبوك_بارس_ملف` | `copybook.copybook.parse_file` | دالة |
| `كوبيبوك_كوبيبوك_بارس_نص` | `copybook.copybook.parse_string` | دالة |
| `كوبيبوك_مجرد_فيلد_مجرد_فيلد` | `copybook.abstract_field.AbstractField` | دالة |
| `كوبيبوك_مجرد_فيلد_مجرد_فيلد_جلب_إجمالي_طول` | `copybook.abstract_field.AbstractField.get_total_length` | دالة |
| `كوبيبوك_بارسير_EOF_CHR` | `copybook.parser.EOF_CHR` | ثابت |
