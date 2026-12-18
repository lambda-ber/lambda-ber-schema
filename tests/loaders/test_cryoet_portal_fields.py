"""The CryoET Data Portal field map, and the schema's mappings to the portal."""

import pytest
from linkml_runtime import SchemaView

from lambda_ber_schema.loaders.cryoet_portal_fields import field_map, records_not_loaded, schema_name

SCHEMA = "src/lambda_ber_schema/schema/lambda_ber_schema.yaml"


@pytest.fixture(scope="module")
def schema_view() -> SchemaView:
    return SchemaView(SCHEMA)


def test_every_api_field_has_a_disposition(portal_fields):
    mapped = {record: sorted(rules) for record, rules in field_map().items()}
    assert {**mapped, **{r: None for r in records_not_loaded()}} == {
        record: None if record in records_not_loaded() else fields
        for record, fields in portal_fields["records"].items()
    }


def test_the_field_map_is_read_only():
    with pytest.raises(TypeError):
        field_map()["Run"]["extra"] = None


def test_field_map_targets_are_real_slots(schema_view):
    for record, rules in field_map().items():
        for name, rule in rules.items():
            if rule.disposition == "property":
                slots = schema_view.class_slots(rule.targets[0])
                assert "additional_properties" in slots, (record, name)
            elif rule.disposition == "to":
                for target in rule.targets:
                    cls, slot = target.split(".")
                    assert slot in schema_view.class_slots(cls), (record, name, target)


# ---- mappings ------------------------------------------------------------------------------------


def portal_mappings(view: SchemaView):
    """Every mapping to the portal: (our element, its kind, the portal name)."""
    def of(element, label):
        for kind in ("exact_mappings", "close_mappings", "narrow_mappings", "broad_mappings", "related_mappings"):
            for target in getattr(element, kind) or []:
                if str(target).startswith("cdp:"):
                    yield label, kind, str(target)[4:]
    for name, cls in view.all_classes().items():
        yield from of(cls, name)
        for slot_name, slot in cls.attributes.items():
            yield from of(slot, f"{name}.{slot_name}")
    for name, enum in view.all_enums().items():
        for value, definition in enum.permissible_values.items():
            yield from of(definition, f"{name}={value}")


def test_mappings_name_things_in_the_portal_schema(schema_view, portal_fields):
    classes, enums = portal_fields["schema_classes"], portal_fields["schema_enums"]
    mappings = list(portal_mappings(schema_view))
    assert len(mappings) > 150
    for label, _, target in mappings:
        owner, _, member = target.replace("%20", " ").partition(".")
        assert owner in classes or owner in enums, (label, target)
        if member:
            assert member in (classes.get(owner) or enums.get(owner)), (label, target)


def test_mappings_and_field_map_agree(schema_view):
    """What the schema says a slot corresponds to is what the loader puts there."""
    carried = {
        (f"{record}.{schema_name(name)}", target)
        for record, rules in field_map().items()
        for name, rule in rules.items() if rule.disposition == "to"
        for target in rule.targets
    }
    # voxel_size and the tilt image slots are declared on parent classes of the ones the loader fills.
    parents = {"Image3D": ["Tomogram"], "Image2D": ["Micrograph", "Movie"]}
    for label, _, target in portal_mappings(schema_view):
        if "." not in label or "=" in label:
            continue
        cls, slot = label.split(".")
        assert any((target, f"{c}.{slot}") in carried for c in parents.get(cls, [cls])), (label, target)


@pytest.mark.integration
def test_live_api_has_no_field_the_map_lacks(portal_fields):
    from lambda_ber_schema.loaders import CryoETPortalLoader

    types = CryoETPortalLoader().query("{ __schema { types { name fields { name type { kind ofType { kind } } } } } }")
    for item in types["__schema"]["types"]:
        if item["name"] in portal_fields["records"]:
            kinds = {f["name"]: f["type"]["ofType"]["kind"] if f["type"]["kind"] == "NON_NULL" else f["type"]["kind"]
                     for f in item["fields"] if f["name"] != "_id"}
            values = {name for name, kind in kinds.items() if kind in ("SCALAR", "ENUM", "LIST")}
            assert values == set(portal_fields["records"][item["name"]]), item["name"]
