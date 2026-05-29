# -*- coding: utf-8 -*-
"""
سكريبت مزامنة: يقرأ data.py ويُولّد static/data.js تلقائياً.

طريقة الاستخدام:
    python sync_data_to_js.py

ميزة: تعدّلين data.py فقط، ثم تشغّلين هذا السكريبت لتحديث data.js.
لا حاجة لتعديل ملفين يدوياً!
"""

import json
import os
from data import MUSEUM_INFO, FLOORS, ITEMS


def to_js_object(name, value, drop_keys=None):
    """تحويل قيمة بايثون إلى تعريف JavaScript const."""
    drop_keys = drop_keys or []
    if isinstance(value, list):
        cleaned = [
            {k: v for k, v in item.items() if k not in drop_keys}
            for item in value
        ]
    elif isinstance(value, dict):
        cleaned = {k: v for k, v in value.items() if k not in drop_keys}
    else:
        cleaned = value
    js_value = json.dumps(cleaned, ensure_ascii=False, indent=2)
    return f"const {name} = {js_value};\n"


def main():
    output_path = os.path.join("static", "data.js")

    header = (
        "// ═══════════════════════════════════════════════════════════════\n"
        "//  بيانات متحف السرايا الحمراء — Auto-generated من data.py\n"
        "//  ⚠️  لا تعدّل هذا الملف يدوياً! عدّل data.py ثم شغّل:\n"
        "//      python sync_data_to_js.py\n"
        "// ═══════════════════════════════════════════════════════════════\n\n"
    )

    parts = [header]
    parts.append(to_js_object("MUSEUM_INFO", MUSEUM_INFO))
    parts.append("\n")
    parts.append(to_js_object("FLOORS", FLOORS))
    parts.append("\n")
    # نُسقط الـ keywords من data.js لأنها للاستخدام الداخلي في السيرفر فقط
    parts.append(to_js_object("ITEMS", ITEMS, drop_keys=["keywords"]))

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("".join(parts))

    print(f"✅ تم تحديث {output_path}")
    print(f"   • {len(ITEMS)} عنصر")
    print(f"   • {len(FLOORS)} طوابق")


if __name__ == "__main__":
    main()
