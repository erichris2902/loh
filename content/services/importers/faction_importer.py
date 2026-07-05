from content.models import FactionDefinition
from .base_importer import BaseImporter


class FactionImporter(BaseImporter):
    file_name = "factions.csv"

    def run(self):
        rows = self.read_rows()

        seen_ids = set()

        for row in rows:
            faction_id = self.clean(row.get("faction_id"))

            if not faction_id:
                self.result.skipped += 1
                continue

            seen_ids.add(faction_id)

            obj, created = FactionDefinition.objects.update_or_create(
                faction_id=faction_id,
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

        FactionDefinition.objects.exclude(faction_id__in=seen_ids).update(is_active=False)

        return self.result