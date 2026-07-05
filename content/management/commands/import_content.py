from django.core.management.base import BaseCommand
from django.conf import settings

from content.services.importers.card_importer import CardImporter
from content.services.importers.class_importer import ClassImporter
from content.services.importers.faction_importer import FactionImporter
from content.services.importers.trait_importer import TraitImporter
from content.services.importers.skill_importer import SkillImporter


class Command(BaseCommand):
    help = "Import game content from CSV files."

    def add_arguments(self, parser):
        parser.add_argument(
            "--path",
            type=str,
            default="content_data",
            help="Path to content CSV folder.",
        )

    def handle(self, *args, **options):
        base_path = options["path"]

        importers = [
            ClassImporter(base_path),
            FactionImporter(base_path),
            TraitImporter(base_path),
            SkillImporter(base_path),
            CardImporter(base_path),
        ]

        self.stdout.write("")
        self.stdout.write("==================================")
        self.stdout.write("IMPORT CONTENT")
        self.stdout.write("==================================")

        for importer in importers:
            result = importer.run()

            self.stdout.write("")
            self.stdout.write(result.name)
            self.stdout.write(f"  + Created: {result.created}")
            self.stdout.write(f"  ~ Updated: {result.updated}")
            self.stdout.write(f"  - Skipped: {result.skipped}")

            for warning in result.warnings:
                self.stdout.write(self.style.WARNING(f"  WARNING: {warning}"))

        self.stdout.write("")
        self.stdout.write(self.style.SUCCESS("Import finished."))