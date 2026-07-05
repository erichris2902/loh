from content.models import TraitDefinition
from .base_importer import BaseImporter


class TraitImporter(BaseImporter):
    file_name = "traits.csv"

    def run(self):
        rows = self.read_rows()

        seen_ids = set()

        for row in rows:
            trait_id = self.clean(row.get("trait_id"))

            if not trait_id:
                self.result.skipped += 1
                continue

            seen_ids.add(trait_id)

            obj, created = TraitDefinition.objects.update_or_create(
                trait_id=trait_id,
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

        TraitDefinition.objects.exclude(trait_id__in=seen_ids).update(is_active=False)

        return self.result