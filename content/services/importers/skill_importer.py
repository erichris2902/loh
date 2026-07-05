from content.models import SkillDefinition
from .base_importer import BaseImporter


class SkillImporter(BaseImporter):
    file_name = "skills.csv"

    def run(self):
        rows = self.read_rows()

        seen_ids = set()

        for row in rows:
            skill_id = self.clean(row.get("skill_id"))

            if not skill_id:
                self.result.skipped += 1
                continue

            seen_ids.add(skill_id)

            obj, created = SkillDefinition.objects.update_or_create(
                skill_id=skill_id,
                defaults={
                    "name": self.clean(row.get("name")),
                    "description": self.clean(row.get("description")),
                    "script_name": self.clean(row.get("script_name")),
                    "icon_key": self.clean(row.get("icon_key")),
                    "is_active": self.bool_value(row.get("is_active"), True),
                },
            )

            if created:
                self.result.created += 1
            else:
                self.result.updated += 1

        SkillDefinition.objects.exclude(skill_id__in=seen_ids).update(is_active=False)

        return self.result