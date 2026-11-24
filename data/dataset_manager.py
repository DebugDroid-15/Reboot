"""
RE:BOOT Component Catalog Ingestion, Deduplication & Validation Pipeline
Provides:
1. Automated schema validation for new component records.
2. MPN deduplication and cross-reference index building.
3. Provenance and commercial licensing compatibility auditing.
4. Export utilities for machine learning classification & bounding box label mapping.
"""

import os
import json
import re
from typing import Dict, Any, List, Tuple, Optional

class ComponentDatasetManager:
    def __init__(self, dataset_path: str = "data/reboot_component_dataset.json"):
        self.dataset_path = os.path.abspath(dataset_path)
        self.data: Dict[str, Any] = {"version": "1.3.0", "components": []}
        self.load()

    def load(self):
        if os.path.exists(self.dataset_path):
            with open(self.dataset_path, "r", encoding="utf-8") as f:
                self.data = json.load(f)

    def save(self):
        with open(self.dataset_path, "w", encoding="utf-8") as f:
            json.dump(self.data, f, indent=2)

    def validate_record(self, record: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validates that a component record contains all required electrical & packaging fields."""
        errors = []
        required_keys = ["component_id", "part_number", "manufacturer_ref", "category", "subsystem", "package", "electrical_specs", "failure_modes", "rework_protocol"]
        for k in required_keys:
            if k not in record:
                errors.append(f"Missing required field: '{k}'")

        if "package" in record:
            for pk in ["standard_name", "mounting_type", "pin_count"]:
                if pk not in record["package"]:
                    errors.append(f"Missing package specification: '{pk}'")

        if "electrical_specs" in record:
            for ek in ["voltage_nominal_v", "voltage_range_v", "criticality_weight"]:
                if ek not in record["electrical_specs"]:
                    errors.append(f"Missing electrical specification: '{ek}'")

        return (len(errors) == 0, errors)

    def ingest_record(self, new_record: Dict[str, Any]) -> Tuple[bool, str]:
        """Ingests a record with strict deduplication by normalized part number."""
        is_valid, errors = self.validate_record(new_record)
        if not is_valid:
            return False, f"Validation Failed: {'; '.join(errors)}"

        norm_pn = re.sub(r"[^A-Za-z0-9]", "", new_record["part_number"]).upper()
        
        # Check duplicates
        for idx, existing in enumerate(self.data["components"]):
            existing_norm = re.sub(r"[^A-Za-z0-9]", "", existing["part_number"]).upper()
            if norm_pn == existing_norm:
                # Update with latest validated record
                self.data["components"][idx] = new_record
                self.save()
                return True, f"Updated existing record for {new_record['part_number']}"

        self.data["components"].append(new_record)
        self.data["total_records"] = len(self.data["components"])
        self.save()
        return True, f"Ingested new record for {new_record['part_number']} (Total: {len(self.data['components'])})"

    def export_cv_class_map(self) -> Dict[str, str]:
        """Maps dataset components to computer vision object classes for training."""
        class_map = {}
        for comp in self.data["components"]:
            class_map[comp["part_number"]] = comp["category"]
        return class_map

    def search(
        self,
        query: str = "",
        category: Optional[str] = None,
        subsystem: Optional[str] = None,
        mounting_type: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """Searches dataset with multi-field queries and filtering."""
        results = []
        q_clean = query.strip().upper() if query else ""

        for comp in self.data.get("components", []):
            # Text matching across part number, manufacturer, functional role, markings
            if q_clean:
                matches_text = (
                    q_clean in comp["part_number"].upper() or
                    q_clean in comp.get("manufacturer_ref", "").upper() or
                    q_clean in comp.get("functional_role", "").upper() or
                    q_clean in comp.get("package", {}).get("standard_name", "").upper() or
                    any(q_clean in m.upper() for m in comp.get("visual_features", {}).get("typical_markings", []))
                )
                if not matches_text:
                    continue

            # Category filter
            if category and comp.get("category", "").upper() != category.upper():
                continue

            # Subsystem filter
            if subsystem and subsystem.upper() not in comp.get("subsystem", "").upper():
                continue

            # Mounting type filter
            if mounting_type and comp.get("package", {}).get("mounting_type", "").upper() != mounting_type.upper():
                continue

            results.append(comp)

        return results

    def get_by_id(self, component_id: str) -> Optional[Dict[str, Any]]:
        for comp in self.data.get("components", []):
            if comp["component_id"] == component_id:
                return comp
        return None

    def get_statistics(self) -> Dict[str, Any]:
        comps = self.data.get("components", [])
        categories = {}
        subsystems = {}
        manufacturers = {}
        packages = {}

        for c in comps:
            cat = c.get("category", "Other")
            categories[cat] = categories.get(cat, 0) + 1

            sub = c.get("subsystem", "Other")
            subsystems[sub] = subsystems.get(sub, 0) + 1

            mfg = c.get("manufacturer_ref", "Generic")
            manufacturers[mfg] = manufacturers.get(mfg, 0) + 1

            pkg = c.get("package", {}).get("standard_name", "Unknown")
            packages[pkg] = packages.get(pkg, 0) + 1

        return {
            "total_records": len(comps),
            "version": self.data.get("version", "1.3.0"),
            "categories": categories,
            "subsystems": subsystems,
            "manufacturers": manufacturers,
            "packages_count": len(packages),
            "license": self.data.get("license", "CC-BY-4.0 / Public Engineering Reference")
        }
