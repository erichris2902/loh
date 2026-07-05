from content.models import ClassDefinition
from .base_importer import BaseImporter


class ClassImporter(BaseImporter):
    file_name = "classes.csv"

    def run(self):
        rows = self.read_rows()
        print(rows)

        seen_ids = set()

        for row in rows:
            print(row)
            class_id = self.clean(row.get("class_id"))
            print(class_id)

            if not class_id:
                self.result.skipped += 1
                continue

            seen_ids.add(class_id)

            obj, created = ClassDefinition.objects.update_or_create(
                class_id=class_id,
                defaults={
                    "name": self.clean(row.get("name")),
                    "description": self.clean(row.get("description")),
                    "is_active": self.bool_value(row.get("is_active"), True),
                },
            )

            if created:
                self.result.created += 1
            else:
                self.result.updated += 1

        ClassDefinition.objects.exclude(class_id__in=seen_ids).update(is_active=False)

        return self.result