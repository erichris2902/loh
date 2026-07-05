from content.models import (
    CardDefinition,
    CardTrait,
    CardSkill,
    ClassDefinition,
    FactionDefinition,
    TraitDefinition,
    SkillDefinition,
    CardType,
    CardRarity,
    DamageType,
)
from .base_importer import BaseImporter

FACTION_ALIAS = {
    "dog": "DOG",
    "dogs": "DOG",
    "perro": "DOG",
    "perros": "DOG",
    "cat": "CAT",
    "cats": "CAT",
    "gato": "CAT",
    "gatos": "CAT",
    "axolotl": "AXOLOTL",
    "axolotls": "AXOLOTL",
    "ajolote": "AXOLOTL",
    "ajolotes": "AXOLOTL",
    "bird": "BIRD",
    "birds": "BIRD",
    "pajaro": "BIRD",
    "pájaro": "BIRD",
    "fox": "FOX",
    "foxes": "FOX",
    "zorro": "FOX",
    "zorros": "FOX",
}

SKILL_MAP = {
    "shield": "SK-0001",
    "cure": "SK-0002",
    "vigilance": "SK-0003",
    "life": "SK-0004",
    "kings command": "SK-0005",
    "heroic": "SK-0006",
    "charge": "SK-0007",
    "dash": "SK-0008",
    "sunder armor": "SK-0009",
    "combat master": "SK-0010",
    "counterattack": "SK-0011",
    "first strike": "SK-0012",
    "wall": "SK-0013",
    "negates flight": "SK-0014",
    "whirlwhind": "SK-0015",
    "whirlwind": "SK-0015",
    "retaliate": "SK-0016",
    "hurricane": "SK-0017",
    "flight": "SK-0018",
}

def split_multi(self, raw):
    raw = self.clean(raw)

    if not raw:
        return []

    separator = "|" if "|" in raw else ","

    return [
        self.clean(part)
        for part in raw.split(separator)
        if self.clean(part)
    ]

class CardImporter(BaseImporter):
    file_name = "cards.csv"

    def run(self):
        rows = self.read_rows()
        seen_ids = set()

        for row in rows:
            card_id = self.clean(row.get("card_id"))

            if not card_id:
                self.result.skipped += 1
                continue

            seen_ids.add(card_id)

            required_class = self.get_class(row.get("required_class_id"))
            faction = self.get_faction(row.get("faction_id"))

            card, created = CardDefinition.objects.update_or_create(
                card_id=card_id,
                defaults={
                    "display_name": self.clean(row.get("display_name")),
                    "description": self.clean(row.get("description")),
                    "card_type": self.choice_value(row.get("card_type"), CardType.UNIT),
                    "rarity": self.choice_value(row.get("rarity"), CardRarity.COMMON),
                    "required_class": required_class,
                    "faction": faction,
                    "cooldown": self.int_value(row.get("cooldown"), 0),
                    "damage_type": self.choice_value(row.get("damage_type"), DamageType.PHYSICAL),
                    "attack": self.int_value(row.get("attack"), 1),
                    "health": self.int_value(row.get("health"), 1),
                    "movement_speed": self.int_value(row.get("movement_speed"), 1),
                    "attack_range": self.int_value(row.get("attack_range"), 1),
                    "artwork_key": self.clean(row.get("artwork_key")),
                    "icon_key": self.clean(row.get("icon_key")),
                    "is_active": self.bool_value(row.get("is_active"), True),
                },
            )

            if created:
                self.result.created += 1
            else:
                self.result.updated += 1

            self.import_traits(card, row.get("traits"))
            self.import_skills(card, row.get("skills"))

        CardDefinition.objects.exclude(card_id__in=seen_ids).update(is_active=False)

        return self.result

    def choice_value(self, value, default):
        value = self.clean(value).upper()

        if not value:
            return default

        return value

    def get_class(self, class_id):
        class_id = self.clean(class_id)

        if not class_id:
            return None

        obj = ClassDefinition.objects.filter(class_id=class_id).first()

        if obj is None:
            self.result.add_warning(f"Class not found: {class_id}")

        return obj

    def get_faction(self, faction_id):
        faction_id = self.normalize_faction_id(faction_id)

        if not faction_id:
            return None

        obj = FactionDefinition.objects.filter(faction_id=faction_id).first()

        if obj is None:
            self.result.add_warning(f"Faction not found: {faction_id}")

        return obj

    def import_traits(self, card, raw_traits):
        CardTrait.objects.filter(card=card).delete()

        for trait_id in self.split_multi(raw_traits):
            trait = TraitDefinition.objects.filter(trait_id=trait_id).first()

            if trait is None:
                self.result.add_warning(f"Trait not found for {card.card_id}: {trait_id}")
                continue

            CardTrait.objects.get_or_create(
                card=card,
                trait=trait,
            )

    def import_skills(self, card, raw_skills):
        CardSkill.objects.filter(card=card).delete()

        for raw_code in self.split_multi(raw_skills):
            parsed = self.parse_skill_code(raw_code)

            if parsed is None:
                self.result.add_warning(f"Invalid skill code for {card.card_id}: {raw_code}")
                continue

            skill_id = parsed["skill_id"]
            value = parsed["value"]
            target_faction_id = parsed["target_faction_id"]

            skill = SkillDefinition.objects.filter(skill_id=skill_id).first()

            if value is not None:
                skill = SkillDefinition.objects.filter(skill_id=skill_id+"-"+str(value)).first()

            if skill is None:
                self.result.add_warning(f"Skill not found for {card.card_id}: {skill_id}")
                continue

            target_faction = None

            if target_faction_id:
                target_faction = FactionDefinition.objects.filter(
                    faction_id=target_faction_id
                ).first()

                if target_faction is None:
                    self.result.add_warning(
                        f"Target faction not found for {card.card_id}: {target_faction_id}"
                    )

            CardSkill.objects.create(
                card=card,
                skill=skill,
                value=value,
                target_faction=target_faction,
                raw_code=raw_code,
            )

    def split_multi(self, raw):
        raw = self.clean(raw)

        if not raw:
            return []

        separator = "|" if "|" in raw else ","

        return [
            self.clean(part)
            for part in raw.split(separator)
            if self.clean(part)
        ]

    def parse_skill_code(self, raw_code):
        raw_code = self.clean(raw_code)

        if not raw_code:
            return None

        # Soporta formato técnico:
        # SK-0001
        # SK-0001-2
        # SK-0004-3-DOG
        if raw_code.upper().startswith("SK-"):
            parts = raw_code.split("-")

            if len(parts) < 2:
                return None

            skill_id = f"{parts[0]}-{parts[1]}"
            value = None
            target_faction_id = None

            if len(parts) >= 3:
                try:
                    value = int(parts[2])
                except ValueError:
                    target_faction_id = self.normalize_faction_id(parts[2])

            if len(parts) >= 4:
                target_faction_id = self.normalize_faction_id(parts[3])

            return {
                "skill_id": skill_id,
                "value": value,
                "target_faction_id": target_faction_id,
            }

        # Soporta formato humano:
        # Shield 1
        # Cure 2
        # Vigilance
        # Life 3: Dogs
        # Sunder armor
        # first strike
        original = raw_code
        value = None
        target_faction_id = None

        if ":" in raw_code:
            left, right = raw_code.split(":", 1)
            raw_code = self.clean(left)
            target_faction_id = self.normalize_faction_id(right)

        words = raw_code.lower().split()

        value_words = [word for word in words if word.isdigit()]
        if value_words:
            value = int(value_words[0])

        skill_name = " ".join(
            word for word in words
            if not word.isdigit()
        )

        skill_id = SKILL_MAP.get(skill_name)

        if not skill_id:
            self.result.add_warning(f"Skill alias not found: {original}")
            return None

        return {
            "skill_id": skill_id,
            "value": value,
            "target_faction_id": target_faction_id,
        }

    def normalize_faction_id(self, value):
        value = self.clean(value)

        if not value:
            return None

        key = value.lower()
        return FACTION_ALIAS.get(key, value.upper())